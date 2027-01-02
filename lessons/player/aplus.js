/* A+ "Calm stage with tabs": the new lesson container, menu / toolbar, guide deck and tool placements for the lesson
   player (lessons/_kit/handoff/team/APLUS.md; the approved mockup: lessons/_kit/handoff/fable/mockups/a2.html).
   Loaded by player.js only when the new layout is on (⚙ Settings → New layout (A+), or ?layout=aplus; remembered on
   this device). It builds its own header, bottom bar, side deck and camera, and drives the player's own functions
   (window.AwsajPlayer, AwsajNav, AwsajMagic): every old button still exists (hidden) and is pressed by the new ones,
   so ink, pieces, magic pens, the You Do pop-up, feedback, print, Extra Practice and the keyboard keep working.
   - Stage: the current problem (the slide, the focused box of a slide with several problems, or the sheet problem)
     is fitted into the free part of the screen: never under the deck, a stage tool, the pen palette or a floating
     tool window. Moves animate in 220 ms.
   - Bottom bar: Navigate (◀ problem ▶, Slides · Sheet) · Teach (pointer, pen + colors, highlighter, eraser,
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
     ⤢ lets go smoothly. The sheet moves freely (drag, two fingers with the pen, wheel, + −): a tap on a
     problem focuses it again; a drag past 8 px lets go exactly where the page is (no jump).
   - Looks: Light / Dark / Soft lavender and Slides (Keep white / Match the look) in More (looks.js, looks.css). The sheet stays white.
   - Two views, Slides | Sheet (Tim, 28 Nov): the Sheet is the interactive student sheet (sheet.html); the PDF is not a
     view any more: Print prints it and Lesson ▾ → Whole lesson → Open the PDF opens it. A lesson with only a sheet PDF
     shows its pages in the Sheet view (Magic answer is off there, with a note; Magic color fills pen shapes).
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
  // ONE line-icon set for the header, the bar, the deck, the rails and the menus: Lucide (vendor/lucide.js, ISC), 24 px grid,
  // stroke 2, currentColor, round caps. The keys callers use -> the Lucide icon (table: lessons/_kit/handoff/ICONS.md)
  const ICP = {
    menu: 'menu', x: 'x', check: 'check', down: 'chevron-down', up: 'chevron-up', prev: 'chevron-left', next: 'chevron-right',
    guide: 'notebook-text', support: 'hand-helping', list: 'list', sun: 'sun', moon: 'moon', auto: 'sun-moon', print: 'printer', gear: 'settings',
    slides: 'presentation', sheet: 'file-text', pdf: 'file-down', point: 'pointer', pen: 'pen-line', hl: 'highlighter', eraser: 'eraser',
    wand: 'paintbrush', spark: 'scan-eye', eye: 'eye', hide: 'eye-off', undo: 'undo-2', redo: 'redo-2', tidy: 'shrink', tools: 'toolbox', chat: 'message-square',
    plus: 'plus', notes: 'notepad-text', big: 'maximize-2', small: 'minimize-2', fs: 'maximize', book: 'book-open', two: 'columns-2',
    reset: 'rotate-ccw', layout: 'layout-dashboard', trash: 'trash-2', float: 'square-arrow-out-up-right', dockin: 'square-arrow-down-left',
    out: 'arrow-up-right', swap: 'arrow-left-right', path: 'house', ptop: 'panel-top', pbottom: 'panel-bottom', pleft: 'panel-left', pright: 'panel-right', rot: 'rotate-cw', board: 'square-pen', zin: 'zoom-in', zout: 'zoom-out', focus: 'focus', page: 'file', slide: 'maximize',
    base: 'boxes', bars: 'rows-3', line: 'move-horizontal', grid: 'grid-3x3', clock: 'clock', coin: 'coins', shape: 'shapes', dots: 'grip', ruler: 'ruler'
  };
  const ic = n => `<svg class="ap-ic" data-lu="${ICP[n] || 'toolbox'}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${window.AwsajIcons ? window.AwsajIcons.inner(ICP[n] || 'toolbox') : ''}</svg>`;
  // a tool's line icon (the catalogue has emoji; the bar keeps to the one icon set): by its key and name
  const toolIc = (k, nm) => { const t = (k + ' ' + (nm || '')).toLowerCase();
    return /times|mult/.test(t) ? 'grid' : /flat|rod|bundle|base.?ten|hundreds, tens/.test(t) ? 'base' : /frac|bar model|strip|wall/.test(t) ? 'bars' : /clock|time/.test(t) ? 'clock' : /coin|money|cash|riyal|dollar/.test(t) ? 'coin' : /ruler|measur|scale|(?:jug|pitcher)|thermo/.test(t) ? 'ruler'
      : /line|jump|rounding/.test(t) ? 'line' : /shape|geo|angle|3d|cube|solid|tangram|pattern/.test(t) ? 'shape' : /count|bead|rack|dot|dice|domino|tally/.test(t) ? 'dots'
      : /grid|square|array|frame|place|base|dien|block|chart|table|area/.test(t) ? 'grid' : 'tools'; };
  A.ic = ic;
  const LS = {
    get(k, d) { try { const v = localStorage.getItem('awsajPlayer:aplus:' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { if (v == null) localStorage.removeItem('awsajPlayer:aplus:' + k); else localStorage.setItem('awsajPlayer:aplus:' + k, JSON.stringify(v)); } catch (e) { } }
  };
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, DUR = RM ? 0 : 220;
  // HDR and BAR: the top and bottom bars' heights; the Coach layout (coach.js) changes them with A.frame()
  let HDR = 64, BAR = 92, PENW = 48; const RAIL = 76, CAMW = 80, ZONE = 150, MAX_TOOLS = 5, PENOFF = 84, THRESH = 8;
  const PINNED = ['guide', 'support', 'contents', 'tools'];
  const SLIDE_W = 1600, SLIDE_H = 900;

  /* ------------------------------------------------------------------ theme (before the rest: no flash) */
  const mq = matchMedia('(prefers-color-scheme: dark)');
  let themePref = LS.get('theme', 'auto'), dimSlides = LS.get('dim', false), themeT;
  const isDark = () => themePref === 'dark' || (themePref === 'auto' && mq.matches);
  // the look (wave 3): Light / Dark / Soft lavender, chosen in More (looks.js owns the choice; this sets it early, no flash)
  function applyTheme(anim) {
    if (anim) { root.classList.add('theming'); clearTimeout(themeT); themeT = setTimeout(() => root.classList.remove('theming'), 320); }
    const d = isDark();
    root.dataset.theme = d ? 'dark' : 'light';
    root.dataset.look = d ? 'dark' : themePref === 'lavender' ? 'lavender' : 'light';
    root.dataset.slides = dimSlides ? 'match' : 'white';
    root.removeAttribute('data-dim');
    root.dataset.tkTheme = d ? 'dark' : 'light';       // the kit tools (lessons/player/tk) follow the A+ theme
  }
  applyTheme(false);
  if (mq.addEventListener) mq.addEventListener('change', () => { if (themePref === 'auto') applyTheme(true); });
  addEventListener('awsaj:look', () => { themePref = LS.get('theme', 'light'); dimSlides = LS.get('dim', false); applyTheme(true); });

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
    // the sheet PDF (sheet.pdf): Lesson ▾ → Open the PDF; a lesson with no sheet.html shows it in the Sheet view
    const pdfUrl = L.sheet && /\.pdf$/i.test(L.sheet) ? L.sheet : '';
    const hasHtmlSheet = !!(L.sheetHtml || (L.sheet && /\.html?$/i.test(L.sheet)));
    const pdfOnly = !hasHtmlSheet && !!pdfUrl;      // no sheet.html: the Sheet view shows the PDF's pages

    /* ================================================================ chrome */
    const hdr = h('header', 'ap-ui'); hdr.id = 'aphdr';
    hdr.innerHTML = `<button class="ap-btn" id="apBack" title="Back to where you were on the website">${ic('prev')}<span class="bl">Back</span></button><div class="ttl"><b>${esc(L.title || document.title)}</b><span>${esc([L.gradeName || L.grade, L.ccss].filter(Boolean).join(' · '))}</span></div>
      <button class="ap-btn" id="apHdrAns" title="Show the answer on this slide (A)" hidden>${ic('eye')}<span class="bl">Answer</span></button>
      <button class="ap-btn" id="apHdrXp" title="Extra Practice (X)" hidden>${ic('plus')}<span class="bl">Extra</span></button>
      <button class="ap-btn" id="apHdrPrint" title="Print: the student sheet, the guide, the checklist (Shift P)">${ic('print')}<span class="bl">Print</span></button>
      <button class="ap-btn" id="apHdrFs" title="Full screen (F)">${ic('fs')}<span class="bl">Full screen</span></button>
      <button class="ap-btn" id="apLesson" aria-haspopup="menu" aria-expanded="false" title="Lesson menu: this slide, the side deck, tools, print, full screen">${ic('menu')}<span class="bl">Lesson</span>${ic('down')}</button>
      <button class="ap-btn" id="apSetB" title="Settings: screen, pen, tools, layout">${ic('gear')}<span class="bl">Settings</span></button>`;
    body.appendChild(hdr);
    // Back (Tim, 29 Nov): to the exact place on the website the teacher opened this lesson from (index.html saves it in
    // localStorage awsajReturn: the page, its grade / tab / unit are remembered by the site itself, plus the scroll)
    // Re-audit 23 Dec (S08, option A): Back names its target ("Back to the Tigers week", "Back to Grade 3", "Back to Home").
    // backTarget() says where Back goes and what it is called:
    //  - opened from another page of the site that is not Home (a strand page, Number Fluency, ...): that page (document.referrer),
    //    kept for this tab in sessionStorage awsajBackTo so the next lesson opened from the player still goes back there;
    //  - opened from the website (index.html): awsajReturn as before; its name is awsajReturn.label when the site saves one,
    //    else read from the site's view (localStorage awsaj_route: null = Home, {g} = a grade, {p} = a page);
    //  - else Home.
    const SITE_PAGES = { track: 'My Teaching', assess: 'Assessments', extra: 'Extra files', howto: 'How we teach', progress: 'Progress' };
    const STRANDS = { 'counting-place-value': 'Counting and Place Value', 'addition-subtraction': 'Addition and Subtraction', 'multiplication-division-operations': 'Multiplication and Division',
      'fractions-decimals-percentages': 'Fractions, Decimals and Percentages', measurement: 'Measurement', geometry: 'Geometry', 'statistics-data': 'Statistics and Data', 'operations-algebra': 'Operations and Algebra' };
    const gradeWord = id => { id = String(id || '').toUpperCase(); return id === 'PK' ? 'PK4' : id === 'K' ? 'Kindergarten' : /^G\d$/.test(id) ? 'Grade ' + id.slice(1) : ''; };
    const isSite = u => /^\/(?:.*\/)?(?:index\.html)?$/.test(u.pathname) && !/\/lessons\//.test(u.pathname);
    const isLessonPage = u => /\/lessons\/[^/]+\/(?:index\.html|group\.html)?$/.test(u.pathname) && !/\/lessons\/intervention\/$/.test(u.pathname);
    function pageName(u) {
      const p = u.pathname, s = (p.match(/\/lessons\/intervention\/([a-z-]+)\//) || [])[1];
      if (s) return STRANDS[s] || s.replace(/-/g, ' ');
      if (/\/lessons\/intervention\/(?:index\.html)?$/.test(p)) return 'all strands';
      if (/number-fluency\.html$/.test(p)) return 'Number Fluency';
      if (/assess/i.test(p)) return 'Assessments';
      return 'the last page';
    }
    function siteName(r) {
      if (r && r.label) return String(r.label);
      let v = null; try { v = JSON.parse(localStorage.getItem('awsaj_route') || 'null'); } catch (x) { }
      if (!v) return 'Home';
      if (v.g) return gradeWord(v.g) || 'Home';
      if (v.p === 'track') {             // My Teaching: the week of the one group this lesson belongs to, when only one fits
        const S = window.AwsajSeq, Q = S && S.seq ? S.seq() : null, x = Q && Q.items && Q.items[Q.cur] ? Q.items[Q.cur].it : null;
        const grade = (x && x.g) || String(L.grade || '').toUpperCase(), strand = Q && Q.kind === 'intervention' ? Q.strand : '';
        let gs = []; try { gs = (JSON.parse(localStorage.getItem('awsaj_my_teaching_v1') || 'null') || {}).groups || []; } catch (x) { }
        gs = gs.filter(g => g && g.name);
        // a grade-level group of this lesson's grade (or an Intervention group on this strand); else, when no grade-level group
        // teaches this grade, the one Intervention group (its lessons come from lower grades: Falcons' "Count in 5s" is K)
        let on = gs.filter(g => g.path === 'iv' ? !!strand && g.strand === strand : !!grade && g.grade === grade);
        if (!on.length) on = gs.filter(g => g.path === 'iv');
        return on.length === 1 ? 'the ' + on[0].name + ' week' : 'My Teaching';
      }
      return SITE_PAGES[v.p] || 'Home';
    }
    function backTarget() {
      const home = new URL('../../index.html', location.href).href;
      let r = null; try { r = JSON.parse(localStorage.getItem('awsajReturn') || 'null'); } catch (x) { }
      let fresh = false; try { fresh = !!(r && r.href && new URL(r.href).origin === location.origin && Date.now() - (r.t || 0) < 864e5); } catch (x) { }
      let ref = null; try { ref = document.referrer ? new URL(document.referrer) : null; if (ref && ref.origin !== location.origin) ref = null; } catch (x) { ref = null; }
      if (ref && !isSite(ref) && !isLessonPage(ref)) {
        const t = { href: ref.href, name: pageName(ref), site: false };
        try { sessionStorage.setItem('awsajBackTo', JSON.stringify(t)); } catch (x) { }
        return t;
      }
      if (ref && isSite(ref)) { try { sessionStorage.removeItem('awsajBackTo'); } catch (x) { } }
      else { let s = null; try { s = JSON.parse(sessionStorage.getItem('awsajBackTo') || 'null'); } catch (x) { }
        if (s && s.href && s.name) return s;
        // a strand page opens lessons in a new tab with no referrer, but adds pw=<strand> to the address (#slides&pw=...)
        const pw = decodeURIComponent((location.search.match(/[?&]pw=([^&#]+)/) || location.hash.match(/(?:^#|&)pw=([^&]+)/) || [])[1] || '');
        if (STRANDS[pw]) { const t = { href: new URL('../intervention/' + pw + '/', location.href).href, name: STRANDS[pw], site: false };
          try { sessionStorage.setItem('awsajBackTo', JSON.stringify(t)); } catch (x) { }
          return t; } }
      return { href: fresh ? r.href : home, name: siteName(fresh ? r : null), site: true };
    }
    function goBack() {
      const t = backTarget();
      if (t.site) try { sessionStorage.setItem('awsajBack', '1'); } catch (x) { }
      location.href = t.href;
    }
    A.goBack = goBack; A.backTarget = backTarget;
    $('#apBack').onclick = goBack;

    const bar = h('footer', 'ap-ui'); bar.id = 'apbar';
    // every bar button: a line icon and its word (the menus mockup, option A)
    const vb = (attrs, icon, word, title, cls = '') => `<button class="ap-ib ap-vb${cls}" ${attrs} aria-label="${esc(title.split(':')[0].split(' (')[0])}" title="${esc(title)}">${ic(icon)}<span class="vw">${esc(word)}</span></button>`;
    bar.innerHTML = `<div class="ap-cl" id="apNav"><i>Navigate</i>
        <button class="ap-ib" id="apPrev" aria-label="Previous problem" title="Previous problem (←)">${ic('prev')}</button>
        <div class="ap-pos" id="apPos"></div>
        <button class="ap-ib" id="apNext" aria-label="Next problem" title="Next problem (→)">${ic('next')}</button>
        <div class="ap-seg" id="apViews" role="group" aria-label="View"><button data-v="slides" title="Slides">${ic('slides')}<span class="vl">Slides</span></button><button data-v="sheet" title="Sheet: the student sheet, to write on (S)">${ic('sheet')}<span class="vl">Sheet</span></button></div>
      </div>
      <div class="ap-cl" id="apTeach"><i>Teach</i>
        ${vb('data-ink="point"', 'point', 'Pointer', 'Pointer: tap, and move the page (Esc)')}
        ${vb('data-ink="pen"', 'pen', 'Pen', 'Pen (P). Two fingers move the page')}
        ${vb('data-ink="hl"', 'hl', 'Highlight', 'Highlighter (H)')}
        ${vb('data-ink="eraser"', 'eraser', 'Eraser', 'Eraser (E)')}
        ${vb('data-ink="color"', 'wand', 'Color', 'Magic color: tap part of a picture, a number, a box or a word to color it in (M)', ' ap-mgc')}
        ${vb('data-ink="answer"', 'spark', 'Reveal', 'Magic answer: tap an answer box to reveal its answer', ' ap-mga')}
        ${vb('id="apUndo"', 'undo', 'Undo', 'Undo (Ctrl+Z)')}
        ${vb('data-tidy hidden', 'tidy', 'Tidy', 'Tidy: bring every tool back into its tab')}
      </div>
      <div class="sp"></div>
      <div class="ap-cl" id="apToolsCl"><i>Best tools</i><span id="apBest"></span>
        ${vb('id="apAll"', 'tools', 'All tools', 'All tools for this problem')}</div>
      <div class="ap-cl ap-cl1" id="apFbCl"><i>Help us</i>${vb('id="apFbB"', 'chat', 'Feedback', 'Feedback on this problem, a tool, the slide or the player (K)').replace('</button>', '<b class="ct"></b></button>')}</div>`;
    body.appendChild(bar);

    // the pen rail (Tim, 6 Dec, layout C): the pen and the Magic pen on a thin 48 px rail at the left, never over a problem;
    // each pen, tapped again, opens its own flyout (penPopRender)
    const penPop = h('div', 'ap-rail ap-ui'); penPop.id = 'apPen'; penPop.setAttribute('aria-label', 'Pen'); body.appendChild(penPop);
    const toolsPop = h('div', 'ap-pop ap-ui'); toolsPop.id = 'apTools'; body.appendChild(toolsPop);

    const deck = h('aside', 'ap-ui'); deck.id = 'apdeck'; deck.setAttribute('aria-label', 'Side deck');
    deck.innerHTML = `<div id="apEdge" title="Drag to make the deck wider or narrower" aria-label="Resize the side deck"><i></i></div>
      <div id="apTabbar"><div id="apTabs" role="tablist" aria-label="Open tabs"><div id="apPins"></div><div id="apScroll"></div></div>
        <button class="ap-ib" id="apTsz" title="Text size of this panel" aria-label="Text size of this panel" aria-haspopup="dialog" aria-expanded="false"><b>Aa</b></button>
        <button class="ap-ib" id="apCollapse" title="Fold the deck to a thin rail" aria-label="Fold the deck">${ic('next')}</button></div>
      <div id="apBody"><div id="apOut"><p class="on-t"></p><p>Tap the tab to bring it into the deck. Tap it again to send it back out.</p><button class="ap-btn" data-bring>${ic('dockin')}<span>Bring it in</span></button></div></div>`;
    body.appendChild(deck);
    const tabsEl = $('#apTabs'), pinsEl = $('#apPins'), scrollEl = $('#apScroll'), deckBody = $('#apBody');

    const stHost = h('div', 'ap-ui'); stHost.id = 'apStage';
    stHost.innerHTML = '<div class="st-edge" title="Drag to resize" aria-label="Resize"><i></i></div><div class="st-in ap-host"></div>';
    body.appendChild(stHost);
    const stIn = $('.st-in', stHost);
    const camEl = h('div', 'ap-ui'); camEl.id = 'apCam'; camEl.setAttribute('aria-label', 'Focus and move the page'); body.appendChild(camEl);
    const zonesEl = h('div', 'ap-ui', `<div class="zn" data-z="top"><span>${ic('ptop')}Band at the top</span></div><div class="zn" data-z="bottom"><span>${ic('pbottom')}Band at the bottom</span></div>
      <div class="zn" data-z="left"><span>${ic('pleft')}Split left</span></div><div class="zn" data-z="right"><span>${ic('pright')}Split right</span></div><div class="zn" data-z="tab"><span>${ic('dockin')}Into its tab</span></div><div class="zghost"></div>`);
    zonesEl.id = 'apZones'; body.appendChild(zonesEl);
    // the ONE Lesson ▾ menu (it replaces the old ≡ drawer and the deck's ▾): grouped, filled when it opens
    const lmenu = h('div', 'ap-ui'); lmenu.id = 'apLessonMenu'; lmenu.setAttribute('role', 'menu'); lmenu.setAttribute('aria-label', 'Lesson');
    body.appendChild(lmenu);
    const scrim = h('div', 'ap-ui'); scrim.id = 'apScrim'; body.appendChild(scrim);
    const setDlg = h('div', 'ap-ui'); setDlg.id = 'apSet'; body.appendChild(setDlg);

    // the student sheet: its pages go into one column that the camera moves
    const sheetCam = h('div', 'apcam'); sheetEl.appendChild(sheetCam);
    const pdfNote = h('div', 'ap-ui', 'This lesson\'s sheet is a PDF only: you can write on it, and Magic color fills shapes on the page and shapes you draw. Magic answer is off.'); pdfNote.id = 'apPdfNote'; body.appendChild(pdfNote);
    // the note sits in the gray margin beside the page (the wider side), never on the page (Tim, 10 Dec, S2)
    function placePdfNote() {
      if (!pdfNote.classList.contains('on')) return;
      const pg = document.querySelector('#sheet .spage'), sh = document.getElementById('sheet'); if (!pg || !sh) return;
      const p = pg.getBoundingClientRect(), b = sh.getBoundingClientRect(), dk = document.getElementById('apdeck');
      let r0 = b.right, l0 = b.left; if (dk && dk.offsetWidth) { const d = dk.getBoundingClientRect(); if (d.left > p.right) r0 = Math.min(r0, d.left); }
      const rail = document.getElementById('apPen'); if (rail && rail.offsetWidth) { const r = rail.getBoundingClientRect(); if (r.right < p.left) l0 = Math.max(l0, r.right); }
      // the left margin, or the right one when it is wider
      const L = p.left - l0 - 24, R = r0 - p.right - 24, right = R > L + 20;
      pdfNote.style.left = (right ? p.right + 12 : l0 + 12) + 'px';
      pdfNote.style.maxWidth = Math.max(120, right ? R : L) + 'px';
      pdfNote.style.top = Math.max(b.top + 8, p.top + 8) + 'px';
    }
    setInterval(placePdfNote, 600); window.addEventListener('resize', placePdfNote);

    /* ================================================================ state */
    const KEY = 'deck:' + LID;
    const S = { tabs: [], active: 'guide', collapsed: false, width: null, stage: null, two: null, width2: null, prev: null };
    const W = {};                  // panel id -> { id, k, el, where: 'tab'|'stage'|'float'|'overlay', tucked, used, upd }
    let view = 'slides', quiet = 0, penOff = 0, released = false, restoring = false;
    const saved = LS.get(KEY, null);
    let tzNow = 1;                 // the panel's size from Aa (0.7 to 1.5), set by the Aa pop-up below
    if (saved) Object.assign(S, { collapsed: !!saved.collapsed, width: saved.width || null, active: saved.active || 'guide', two: saved.two || null, width2: saved.width2 || null });
    let bootQuiet = 0;
    function save() {
      if (quiet || restoring) return;
      LS.set(KEY, { tabs: S.tabs.filter(t => isTool(t.id) && !/^tool:p-pc-/.test(t.id)).map(t => { const w = W[kOf(t.id)]; return w && w.el && w.el._tool ? { id: t.id, k: w.k, cfg: w.el._tool.cfg || null, where: w.where, tucked: !!w.tucked, auto: w.el.dataset.tkAuto === '1' } : null; }).filter(Boolean),
        active: S.active, collapsed: S.collapsed, width: S.width, view, two: S.two, width2: S.width2 });
    }
    const isTool = id => !!id && id.startsWith('tool:'), kOf = id => id.slice(5);
    const tab = id => S.tabs.find(t => t.id === id);
    const isOut = w => !!w && w.where !== 'tab';
    const tabOut = id => isTool(id) && isOut(W[kOf(id)]);
    // Tim, 4 Dec: every tool docks INTO the Guide panel as a tab (only the tools that sit on the problem stay overlays);
    // the catalogue's band / split now only says the tool needs a wider panel (wideOf)
    const catPlace = k => PLACES[k] === 'overlay' ? 'overlay' : 'tab';
    const wideOf = k => PLACES[k] === 'band' || PLACES[k] === 'split';
    const prefOf = k => LS.get('place:' + k, null) || (catPlace(k) === 'tab' ? 'tab' : catPlace(k) === 'overlay' ? 'overlay' : 'stage');
    const edgeOf = k => LS.get('edge:' + k, null) || ({ band: 'bottom', split: 'right' }[catPlace(k)] || 'right');
    const bandE = e => e === 'top' || e === 'bottom';
    const sizeOf = (k, e) => LS.get('size:' + k + ':' + (bandE(e) ? 'band' : 'split'), null) || (bandE(e) ? 0.34 : 0.48);
    const EDGE_NAME = { top: 'band at the top', bottom: 'band at the bottom', left: 'split on the left', right: 'split on the right' };
    const whereName = w => w.where === 'float' ? 'floating' : w.where === 'overlay' ? 'on the problem' : EDGE_NAME[edgeOf(w.k)] || 'out';

    /* ================================================================ geometry: what is free for the problem */
    // the one-top-bar layout (coach.js, 44a): a wider rail with words, the Guide narrower by as much, so the slide keeps its size (A.ly)
    const LY = { shift: 0, deckW: null, extraR: 0 };
    const defW = () => (innerWidth <= 1500 ? Math.min(520, Math.max(360, innerWidth * 0.34)) : Math.min(640, Math.max(440, innerWidth * 0.3))) - LY.shift;
    const maxW = () => Math.max(340, Math.min(innerWidth * 0.6, innerWidth - 560));
    // A+ on a kit tool grows its room with its writing (tool audit A8): its tab (the deck), band or split is z times bigger,
    // so the picture grows and still fits (tk.js fit keeps every picture inside its room)
    const zOf = w => (w && w.el && w.el._tk ? Math.max(1, w.el._tk.z || 1) : 1);
    const zTab = () => (isTool(S.active) && W[kOf(S.active)] && W[kOf(S.active)].where === 'tab' ? zOf(W[kOf(S.active)]) : 1);
    // the panel widens to half the screen only while a tool that needs more room is the tab on show (Tim, 4 Dec: base-ten
    // layout C, its buttons in a column beside the picture); the slide shrinks to match
    const needW = () => { const w = isTool(S.active) && W[kOf(S.active)]; return w && w.where === 'tab' && wideOf(w.k) ? Math.round(innerWidth * 0.5) : 0; };
    // a width the teacher dragged to wins over that (Tim, 12 Dec: drag the panel narrower and the tool gets smaller to fit)
    const openW = () => Math.round(Math.min(maxW(), Math.max(340, (S.width || Math.max(defW(), needW())) * zTab())));
    // a split beside the problem on a narrow screen would leave the problem too small to read: the deck folds to its rail
    // by itself (not remembered); a tap on a tab or ⟩ opens it again (then it stays open for that tool)
    let autoFold = false, autoKeep = null;
    const folded = () => S.collapsed || autoFold;
    const unfold = () => { if (autoFold) { autoKeep = S.stage; autoFold = false; } S.collapsed = false; };
    // two tabs at once: side by side when the screen leaves the problem 560 px beside a 720 px deck, else one above the other
    const twoSide = () => !!S.two && innerWidth - 560 >= 720;
    const twoW = () => Math.round(Math.min(innerWidth - 560, Math.max(720, S.width2 || openW() * 1.7)));
    const bodyW = () => (twoSide() ? twoW() : openW());
    const deckW = () => (folded() ? RAIL : LY.deckW != null ? LY.deckW : bodyW());
    const mainR = () => ({ x: 0, y: HDR, w: innerWidth, h: innerHeight - HDR - BAR });
    const slideCells = () => view === 'slides' && !P.popOpen() && P.probs().length > 1;
    // the pen rail only: the old camera column at the left (boxes, + −, Focus, Page, Page up / down) is gone (Tim, 6 Dec:
    // the lesson's navigation is at the top now); + −, Focus are on the pen rail, and its space is the slide's or the page's
    const camW = () => PENW;
    // Sides (Tim 11 Dec, option A): the pen rail and the Guide each go on the left or the right (Settings > Screen > Sides),
    // remembered on this device; slides and the PDF view both follow. leftW / rightW: what covers each side of the stage.
    const SD = (() => { try { const v = JSON.parse(localStorage.getItem('awsajPlayer:sides') || '{}') || {}; return { pen: v.pen === 'r' ? 'r' : 'l', deck: v.deck === 'l' ? 'l' : 'r' }; } catch (e) { return { pen: 'l', deck: 'r' }; } })();
    const leftW = () => (SD.pen === 'l' ? camW() : 0) + (SD.deck === 'l' ? deckW() : 0);
    const rightW = () => (SD.pen === 'r' ? camW() : 0) + (SD.deck === 'r' ? deckW() : 0);
    const deckX = () => SD.deck === 'r' ? innerWidth - deckW() - (SD.pen === 'r' ? camW() : 0) : (SD.pen === 'l' ? camW() : 0);
    const applySides = () => { root.classList.toggle('ap-penR', SD.pen === 'r'); root.classList.toggle('ap-deckL', SD.deck === 'l'); };
    applySides();
    const stageW = () => W[S.stage] && W[S.stage].where === 'stage' ? S.stage : null;
    function stageBox(k, e) {
      if (!k || !e) return null;
      const m = mainR(), mh = m.h - penOff, dw = deckW(), cw = camW(), sw = m.w - dw - cw, f = sizeOf(W[k] ? W[k].k : k, e);
      // a band is at least as tall as its kit tool needs to show its drawing readable, without scrolling (tool_read)
      const el = W[k] && W[k].el, pad = el && stHost.contains(el) && el.offsetHeight ? Math.max(0, stHost.offsetHeight - el.offsetHeight) : 18, want = el && el._tkWant ? (el._tkWant() || 0) + pad : 0;
      const zk = zOf(W[k]);
      if (bandE(e)) { const hh = Math.round(Math.min(mh * Math.min(0.8, 0.62 * zk), Math.max(200, mh * f * zk, want * Math.min(zk, 0.8 / 0.62)))); return { e, x: leftW(), w: sw, y: m.y + (e === 'top' ? 0 : mh - hh), h: hh }; }
      const ww = Math.round(Math.min(sw - 360, Math.max(320, sw * f * zk)));
      return { e, y: m.y, h: mh, w: ww, x: e === 'left' ? leftW() : leftW() + sw - ww };
    }
    const curBox = () => { const k = stageW(); return k ? stageBox(k, edgeOf(W[k].k)) : null; };
    // free area in screen coordinates (the problem goes here), avoiding floating tool windows
    let dockH = 0;      // the PDF view: room kept at the bottom for the English and Arabic bar (wordproblem.js)
    function freeRect(aspect) {
      const m = mainR(), b = curBox(), g = 14;
      const I = { top: b && b.e === 'top' ? b.h : 0, bottom: penOff + (b && b.e === 'bottom' ? b.h : 0) + (view === 'slides' ? 0 : dockH), left: leftW() + (b && b.e === 'left' ? b.w : 0), right: rightW() + LY.extraR + (b && b.e === 'right' ? b.w : 0) };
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
    A.area = () => { const m = mainR(), pen = camW(); return { l: 4 + (SD.pen === 'l' ? pen : 0), t: m.y + 4, r: innerWidth - 4 - (SD.pen === 'r' ? pen : 0), b: m.y + m.h - 4 }; };   // a tool window never opens under the pen rail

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
    // the teacher's own zoom and move of the slide (rail + and −, two fingers, the wheel, Space + drag; Tim, 6 Dec):
    // z about the middle of the free area (so a focused box stays in the middle, focused), then (x, y). A new slide, box
    // or pop-up starts again from the fit.
    const SU = { z: 1, x: 0, y: 0, key: '' };
    const suKey = () => N.cur() + ':' + P.pick() + ':' + P.popOpen() + ':' + released;
    function userT(T) {
      const F = T.F || freeRect(16 / 9), cx = F.x + F.w / 2, cy = F.y + F.h / 2 - HDR;
      return { s: T.s * SU.z, x: cx - (cx - T.x) * SU.z + SU.x, y: cy - (cy - T.y) * SU.z + SU.y, F };
    }
    function slideBase() { const cr = cellRect(), r = cr || { x: 0, y: 0, w: SLIDE_W, h: SLIDE_H }; return fitT(r, cr ? 2.2 : 1.6, 0, HDR); }
    // put the slide at T (screen, wrap coordinates) by the teacher's hand: kept as z, x, y over the fit
    function slideTo(T, settle) {
      const B = slideBase(), F = B.F, cx = F.x + F.w / 2, cy = F.y + F.h / 2 - HDR;
      SU.z = Math.max(0.5, Math.min(6, T.s / B.s)); SU.key = suKey();
      SU.x = T.x - (cx - (cx - B.x) * SU.z); SU.y = T.y - (cy - (cy - B.y) * SU.z);
      const U = userT(B);
      stage.classList.remove('ap-anim'); stage.style.transform = `translate(${U.x.toFixed(1)}px,${U.y.toFixed(1)}px) scale(${U.s.toFixed(4)})`; slideT = U;
      clearTimeout(SU.t); SU.t = setTimeout(() => N.fit(), settle == null ? 160 : settle);   // then the ink is drawn sharp at the new size
    }
    // the smallest size: half the fit (beside the sheet the fit itself is under 0.5, and zooming out must get back to it)
    const minS = () => Math.min(0.5, slideBase().s * 0.5);
    A.slideZoom = f => { const T = slideT; const F = T.F || slideBase().F, cx = F.x + F.w / 2, cy = F.y + F.h / 2 - HDR;
      const s = Math.max(minS(), Math.min(6, T.s * f)); animNext = true; slideTo({ s, x: cx - (cx - T.x) / T.s * s, y: cy - (cy - T.y) / T.s * s }, 0); };
    A.fit = function () {
      if (!A.ready) return null;
      const cr = cellRect();
      if (SU.key !== suKey()) { SU.z = 1; SU.x = 0; SU.y = 0; SU.key = suKey(); }
      const T = userT(slideBase());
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
        const sw = innerWidth - bodyW() - camW(), ww = Math.min(sw - 360, Math.max(320, sw * sizeOf(W[k].k, 'right') * zOf(W[k])));
        af = sw - ww < 560;
      }
      if (af !== autoFold) { autoFold = af; render(); }
      deck.style.width = deckW() + 'px';
      $('#apBody').style.width = (LY.deckW != null && !folded() ? LY.deckW : bodyW()) + 'px';
      const b = curBox();
      stHost.classList.toggle('on', !!b);
      ['top', 'bottom', 'left', 'right'].forEach(e => stHost.classList.toggle('e-' + e, !!b && b.e === e));
      stHost.classList.toggle('band', !!b && bandE(b.e)); stHost.classList.toggle('split', !!b && !bandE(b.e));
      if (b) Object.assign(stHost.style, { left: b.x + 'px', top: b.y + 'px', width: b.w + 'px', height: b.h + 'px' });
      camEl.classList.remove('on');
      animNext = anim;
      if (view === 'slides') N.fit(); else { camFor(view).fit(anim); animNext = false; }
      Object.values(W).forEach(w => { if (w.where === 'overlay') placeOverlay(w); });
      clearTimeout(layQ); layQ = setTimeout(() => { fitHosted(); camHTML(); }, DUR + 30);
    }
    A.layout = layout;
    let schedT = 0;
    const schedule = (anim = true) => { if (schedT) return; schedT = requestAnimationFrame(() => { schedT = 0; layout(anim); }); };

    /* ================================================================ the sheet camera */
    function makeCam(box, content, kind) {
      // overview: the sheet opens showing its whole page; a tap on a problem (or moving to the next one) zooms in to it
      const C = { T: { s: 1, x: 0, y: 0 }, free: false, box, content, kind, overview: true };
      const liveT = () => { const m = getComputedStyle(content).transform, v = m && m !== 'none' ? m.match(/matrix\(([^)]+)\)/) : null; if (!v) return Object.assign({}, C.T); const a = v[1].split(',').map(Number); return { s: a[0], x: a[4], y: a[5] }; };
      const place = (T, anim) => { content.classList.toggle('ap-anim', !!anim && !!DUR); content.style.transform = `translate(${T.x.toFixed(1)}px,${T.y.toFixed(1)}px) scale(${T.s.toFixed(4)})`; C.T = T; };
      const origin = () => { const r = box.getBoundingClientRect(); return { x: r.left, y: r.top }; };
      // the focused problem in content coordinates
      C.target = () => {
        const f = $('.sfocus', content);
        const cr = content.getBoundingClientRect(), s = cr.width / 794 || C.T.s || 1;
        if (f && f.getBoundingClientRect().width) { const b = f.getBoundingClientRect(); return { x: (b.left - cr.left) / s - 8, y: (b.top - cr.top) / s - 8, w: b.width / s + 16, h: b.height / s + 16 }; }
        const pg = $('.spage', content); if (pg) { const b = pg.getBoundingClientRect(); return { x: 0, y: (b.top - cr.top) / s, w: 794, h: b.height / s }; }
        return null;
      };
      C.fit = anim => {
        if (C.free) return;
        const r = C.target(); if (!r) return;
        const o = origin(), wholePg = C.overview || !!LS.get('wholePage', false);
        const rr = wholePg ? pageRect(C, r) : r; dockH = A.dock ? A.dock(wholePg) : 0;
        const T = fitT(rr, 2.4, o.x, o.y), z = C.uz || 1;
        if (z !== 1) { const cx = T.F.x + T.F.w / 2 - o.x, cy = T.F.y + T.F.h / 2 - o.y; T.x = cx - (cx - T.x) * z; T.y = cy - (cy - T.y) * z; T.s *= z; }   // the rail's + −: about the middle
        place(T, anim);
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
      const inking = () => P.tool() !== 'point' && !(P.spaceDown && P.spaceDown());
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
          C.release(); g.moved = true; g.T0 = liveT(); g.c0 = c; g.d0 = spread(); body.classList.add('ap-panning'); if (P.spaceDown && P.spaceDown()) P.spaceUse();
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
        if (document.documentElement.classList.contains('ly-both')) return;      // Both: the wheel scrolls the pages
        e.preventDefault();
        if (!C.free) C.release();
        const T = liveT(), p = loc(e);
        if (e.ctrlKey) { const s = Math.max(0.12, Math.min(4, T.s * Math.exp(-e.deltaY * 0.004))); C.to({ s, x: p.x - (p.x - T.x) / T.s * s, y: p.y - (p.y - T.y) / T.s * s }, false); }
        else C.to({ s: T.s, x: T.x - (e.shiftKey ? e.deltaY : e.deltaX), y: T.y - (e.shiftKey ? 0 : e.deltaY) }, false);
        clearTimeout(C._wt); C._wt = setTimeout(camHTML, 120);
      }, { passive: false });
      // the box never scrolls (scrollIntoView, keepSheetPlace): the camera moves the pages
      box.addEventListener('scroll', () => { if (document.documentElement.classList.contains('ly-both')) return;      // Both (coach.js): the sheet beside the slide scrolls
        if (box.scrollTop || box.scrollLeft) { box.scrollTop = 0; box.scrollLeft = 0; } });
      return C;
    }
    function pageRect(C, r) { const ps = C.pages(); const p = ps.find(x => x.offsetTop <= r.y + r.h / 2 && x.offsetTop + x.offsetHeight >= r.y + r.h / 2) || ps[0]; return p ? { x: 0, y: p.offsetTop, w: 794, h: p.offsetHeight } : r; }
    function setFree(C, on) { if (C.free !== on) { C.free = on; body.classList.toggle('ap-free', on); camHTML(); } }
    // one camera: the Sheet view (Slides | Sheet; the old PDF view is part of it, Tim 28 Nov)
    const sheetC = makeCam(sheetEl, sheetCam, 'sheet');
    const camFor = () => sheetC;
    // the sheet's pages (made by player.js in #sheet) move into the camera column
    function adoptPages() {
      if (sheetCam.parentNode !== sheetEl) sheetEl.appendChild(sheetCam);
      const kids = [...sheetEl.children].filter(c => c !== sheetCam && (c.classList.contains('spage') || c.classList.contains('sheetmsg')));
      if (kids.some(c => c.classList.contains('spage'))) $$('.sheetmsg', sheetCam).forEach(x => x.remove());   // "Loading…" is done
      kids.forEach(c => sheetCam.appendChild(c));
      // a page drawn before it moved into the camera keeps the zoom it had in the old sheet box: fit each page's frame to the page again
      if (kids.length) requestAnimationFrame(() => $$('.hpage', sheetCam).forEach(el => { const f = el.querySelector('.hframe'); if (f && f.offsetWidth) f.style.transform = `scale(${el.clientWidth / f.offsetWidth})`; }));
    }
    new MutationObserver(recs => {
      let pages = false, focus = false;
      recs.forEach(r => { [...r.addedNodes].forEach(n => { if (n.nodeType !== 1) return; if (n.parentNode === sheetEl && n !== sheetCam) pages = true; if (n.classList.contains('sfocus')) focus = true; }); });
      if (pages || sheetCam.parentNode !== sheetEl) adoptPages();
      if (focus) onSheetFocus();
    }).observe(sheetEl, { childList: true, subtree: true });
    adoptPages();
    let sheetAct = 0;
    sheetEl.addEventListener('pointerdown', () => { sheetAct = Date.now(); }, true);
    document.addEventListener('keydown', () => { sheetAct = Date.now(); }, true);
    function onSheetFocus() {
      if (view === 'slides') return;
      const C = camFor(view); setFree(C, false); C.uz = 1;
      if (Date.now() - sheetAct < 1500) C.overview = false;   // the teacher picked a problem: zoom in to it
      requestAnimationFrame(() => C.fit(true));
      setTimeout(() => { camHTML(); renderBits(); }, 30);
    }

    A.sheetWhole = () => { const C = camFor('sheet'); return !!(C.overview || LS.get('wholePage', false)); };      // the whole page shows
    A.sheetFit = () => { if (view !== 'slides') camFor(view).fit(true); };
    A.refocus = () => { sheetAct = Date.now(); onSheetFocus(); };     // a tap on the problem already focused: zoom in to it again
    function sheetGo(m) {
      if (!m) return;
      const q = N.sheetQ();
      if (q === m) { onSheetFocus(); return; }
      P.focusSheet(m);
    }

    /* ================================================================ views: Slides · Sheet */
    // two views (Tim, 28 Nov: "we don't need sheet and pdf view"): an old "pdf" (saved, or asked for) is the Sheet
    const viewOf = v => v === 'pdf' || v === 'sheet' ? 'sheet' : 'slides';
    function setView(v, o = {}) {
      v = viewOf(v);
      if (v === view && !o.force) return;
      const from = view;
      body.classList.add('ap-fade');
      setTimeout(() => {
        const cp = P.currentProblem();
        view = v;
        body.classList.toggle('ap-v-sheet', v === 'sheet'); body.classList.toggle('ap-v-slides', v === 'slides');
        released = false;
        if (v === 'slides') {
          if (N.mode() === 'sheet') {
            const q = N.sheetQ(), it = q && tocItem(x => x.key && x.key === q.q);
            // S9 (Tim, 10 Dec): the Slides switch opens the slide of the problem in focus on the PDF: the dot the teacher
            // clicked (its own slide), else the problem's own one-problem slide (You Do 1, not the You Do slide of all three)
            const pk = window.AwsajParts && window.AwsajParts.pickedSlide ? window.AwsajParts.pickedSlide(q) : -1;
            const own = pk >= 0 ? pk : ownSlide(it);
            // the problem the teacher came with is still in focus: back to the very slide they came from
            if (cameFrom && cameFrom.q === q && pk < 0) N.go(cameFrom.slide); else if (own >= 0) N.go(own); else if (it && it.slide != null) N.go(it.slide, it.pick != null ? it.pick : -1); else P.setMode('slides');
          }
        } else {
          const C = camFor(v), slide = N.cur(); setFree(C, false); C.overview = true;
          const open = () => { const m = (from === 'slides' ? sheetEntry(cp) : N.sheetQ()) || (P.sheetMap || [])[0] || null;
          // the same problem in focus on the sheet (nav.sheet waits for the pages and draws its frame)
          if (m) N.sheet(m); else if (N.mode() !== 'sheet') P.setMode('sheet');
          if (from === 'slides') cameFrom = { slide, q: m }; };
          // the first time, the Extra Practice problems join the map only once the pages are in (player.js loadHtmlSheet)
          if (from === 'slides' && !P.sheetPages().length) { P.setMode("sheet"); waitSheet(open, -90); } else open();
          waitSheet(() => { C.fit(false); camHTML(); });
        }
        renderBits(); layout(false);
        setTimeout(() => { if (v !== 'slides') camFor(v).fit(false); body.classList.remove('ap-fade'); }, 60);
        save();
      }, from === v ? 0 : 110);
    }
    let cameFrom = null;
    const waitSheet = (fn, t = 0) => { if (P.sheetPages().length || t > 60) fn(); else setTimeout(() => waitSheet(fn, t + 1), 100); };
    // S9: a problem's own slide: in its part, the slide with ONE problem whose number is the problem's number ("You Do 1": the
    // slide with badge 1 alone). -1 when the problem only sits on a slide of several (the warm-up: its slide and pick stay).
    function ownSlide(it) {
      if (!it || it.pick == null) return -1;
      const n = ((it.label || '').match(/(\d+)\D*$/) || [])[1], pt = (NAV.toc || []).find(p => p.items.includes(it));
      if (!n || !pt) return -1;
      const i = (pt.slides || []).find(k => { const bs = P.slides[k] ? P.slides[k].querySelectorAll('.badge') : []; return bs.length === 1 && bs[0].textContent.trim() === n; });
      return i == null ? -1 : i;
    }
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
      if (sm && view === 'slides') { view = 'sheet'; body.classList.add('ap-v-sheet'); body.classList.remove('ap-v-slides'); renderBits(); layout(false); waitSheet(() => { sheetC.fit(false); }); }
      else if (!sm && view !== 'slides') { view = 'slides'; body.classList.add('ap-v-slides'); body.classList.remove('ap-v-sheet'); renderBits(); layout(false); }
      syncInk();
    }).observe(body, { attributes: true, attributeFilter: ['class'] });

    /* ================================================================ the deck: tabs and panes */
    function meta(id) {
      if (id === 'guide') return { icon: '📘', name: 'Guide', full: 'Guide (teacher wording)' };
      if (id === 'support') return { icon: '🤝', name: 'Support', full: 'Support: ' + (window.AwsajNopencil && Object.keys(window.AwsajNopencil.NP || {}).length ? 'ELL, Tier 2-3, no writing, hands-on' : 'ELL, Tier 2-3, hands-on, if stuck') };      // the tip names only what the lesson has
      if (id === 'contents') return { icon: '☰', name: 'Contents', full: 'Contents (parts and problems)' };
      if (id === 'tools') return { icon: '🧰', name: 'Tools', full: 'Tools (the open tools, and the best tools for this problem)' };
      const w = W[kOf(id)], t = w && TOOLS[w.k];
      const full = w ? ((w.el.querySelector('.ph .pt') || {}).textContent || (t ? t[0] : w.k)).trim() : id;
      const lab = t ? t[0] : full, m = lab.match(/^([^\sA-Za-z0-9(]+)\s*(.*)$/);
      // a kit tool's short tab name (def.short: "Stick" for the counting stick), so two tools' tabs stay readable
      const kd = w && window.AwsajTK && window.AwsajTK.defs[w.k], sh = kd && kd.short;
      return { icon: m ? m[1] : '🧰', name: sh || (m ? m[2] : lab).replace(/\s*\(.*\)$/, '').trim() || full, full };
    }
    const iconOf = k => { const t = TOOLS[k], m = t && t[0].match(/^([^\sA-Za-z0-9(]+)/); return m ? m[1] : '🧰'; };
    const nameOf = k => { const t = TOOLS[k]; return t ? t[0].replace(/^[^\sA-Za-z0-9(]+\s*/, '').trim() : k; };
    function pane(id, make = true) {
      let p = $$('.appane', deckBody).find(x => x.dataset.id === id);
      if (!p && make) {
        p = h('div', 'appane'); p.dataset.id = id; p.setAttribute('role', 'tabpanel');
        if (isTool(id)) p.innerHTML = '<div class="appane-tool ap-host"></div>';
        else if (id !== 'guide') { p.innerHTML = `<div class="apdoc" id="${id === 'support' ? 'apSupport' : id === 'tools' ? 'apToolsHome' : 'apContents'}"><div class="doc"></div></div>`; }
        deckBody.insertBefore(p, $('#apOut'));
      }
      return p;
    }
    const addEl = h('button', 'ap-add', `${ic('plus')}<span>Add</span>`); addEl.type = 'button'; addEl.title = 'Open another tool'; addEl.setAttribute('aria-label', 'Open another tool');
    const tabEl = id => $$('.ap-tab', tabsEl).find(e => e.dataset.id === id && !e.classList.contains('closing'));
    function makeTab(id) {
      const m = meta(id), pin = PINNED.includes(id);
      const el = h('div', 'ap-tab' + (pin ? ' pinned' : ''), `<span class="ti" aria-hidden="true">${ic(id === 'guide' ? 'guide' : id === 'support' ? 'support' : id === 'contents' ? 'list' : id === 'tools' ? 'tools' : toolIc(W[kOf(id)] ? W[kOf(id)].k : id, m.name))}</span><span class="tn">${esc(m.name)}</span><span class="tst" title="Tap to send it back out">${ic('out')}</span>` +
        (isTool(id) ? `<button class="tpl" data-pl="1" type="button">${ic('big')}</button>` : '') + (pin ? '' : `<button class="tx" type="button" aria-label="Close ${esc(m.name)}" title="Close">${ic('x')}</button>`));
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
        // Guide, Support and Tools say what they are: no box opens over the buttons around them
        if (PINNED.includes(t.id)) { el.removeAttribute('title'); el.setAttribute('aria-label', m.full); } else el.title = out ? `${m.full}: ${whereName(w)}. Tap to bring it into the tab` : w && w.tucked ? `${m.full}: tap to send it back out` : m.full;
        const pl = $('.tpl', el);
        if (pl) { const st = !!w && (w.where === 'stage' || isWide(w)); pl.hidden = !on || (w && (w.where === 'float' || w.where === 'overlay'));
          pl.innerHTML = ic(st ? 'small' : 'big'); pl.title = placeTitle(w, st); pl.setAttribute('aria-label', pl.title); }
      });
      // Guide | Support | Tools (Tim, 22 Dec): the open tools sit on a second row, shown while Tools is chosen
      const nTools = S.tabs.filter(t => isTool(t.id)).length, tt = tabEl('tools'), inTools = S.active === 'tools' || isTool(S.active);
      scrollEl.appendChild(addEl);
      deck.classList.toggle('tb-row', inTools && nTools > 0); deck.classList.toggle('tb-one', nTools === 1);
      if (tt) { let b = $('.tbadge', tt); if (!b) { b = h('span', 'tbadge'); b.setAttribute('aria-hidden', 'true'); tt.appendChild(b); }
        b.textContent = nTools || ''; b.hidden = !nTools; tt.classList.toggle('here', inTools);
        tt.setAttribute('aria-selected', inTools ? 'true' : 'false'); tt.setAttribute('aria-label', 'Tools' + (nTools ? `: ${nTools} open` : '')); }
      addEl.classList.toggle('on', S.active === 'tools');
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
      requestAnimationFrame(overflow); toolWide();
    }
    /* ---------------- the large tool window (Tim, 25 Dec, look B). A tool opens in the panel beside the slide; the large window
       is only an option: its ⤢ button gives the tool the whole room between the pens and the edge, with the problem in one line
       on top. The same button, "Back to the slide", or another tab gives the slide its room again. First the six tools that had the smallest pictures. */
    const NOT_WIDE = new Set(['objects', 'grid']);   // their picture is not larger there; a ruler, protractor or angle maker lies on the problem
    let twOn = false, twQ = null, twId = null;
    function canWide(w) { return !!w && w.where === 'tab' && !NOT_WIDE.has(w.k) && catPlace(w.k) !== 'overlay' && !S.two && !window.AWSAJ_TOOL_NARROW && innerWidth > 900; }
    function isWide(w) { return canWide(w) && twId === w.id; }
    // on an MW4K sheet the Steps tab goes large too (Ana, 28 Dec): it holds the tool most teachers use there. twId is 'guide' then
    const TW_BACK = L.mwSheet ? 'Back to the sheet' : 'Back to the slide';
    const stepsCan = () => !!L.mwSheet && !S.two && !window.AWSAJ_TOOL_NARROW && innerWidth > 900, stepsWide = () => twId === 'guide' && S.active === 'guide' && stepsCan();
    A.steps = { can: stepsCan, wide: stepsWide, set: on => wide(on ? 'guide' : null), back: TW_BACK };
    A.toolLarge = () => twOn;
    // the Steps window goes away when the tool goes large: it would cover the left half of the tool
    function wide(id) { if (id && window.AwsajSteps && window.AwsajSteps.close) window.AwsajSteps.close(); twId = id; render(); schedule(); }
    function placeTitle(w, st) { return canWide(w) ? (st ? TW_BACK : 'Larger window') : st ? 'Back into its tab' : `Bigger: ${catPlace(w.k) === 'overlay' ? 'on the problem' : EDGE_NAME[edgeOf(w.k)]}`; }
    function toolWide() {
      const w = isTool(S.active) ? W[kOf(S.active)] : null, on = (isWide(w) || stepsWide()) && !folded();
      if (!on) twId = null;
      root.classList.toggle('ap-toolon', isTool(S.active) && !folded());     // Both view gives the panel more room (coach.js bothSizes)
      if (on !== twOn) { twOn = on; root.classList.toggle('ap-tw', on); if (!on) twQ = null; setTimeout(fitHosted, 30); }
      if (on) toolLine();
    }
    function toolLine() {
      if (S.active === 'guide') { const e = $('#apTwLine'); if (e) e.hidden = true; twQ = null; return; }      // Steps shows its problem itself
      let el = $('#apTwLine'); if (!el) { el = h('div', ''); el.id = 'apTwLine'; el.innerHTML = '<b class="tw-n"></b><span class="tw-t"></span><button type="button" class="tw-x">' + TW_BACK + '</button>'; $('.tw-x', el).onclick = () => wide(null); deckBody.appendChild(el); }
      el.hidden = false;
      if (L.mwSheet) { const d = window.AwsajSheetNav && window.AwsajSheetNav.line(), k = d ? d.n + ':' + d.html : ''; if (k === twQ) return; twQ = k; $('.tw-n', el).textContent = d ? d.n : ''; $('.tw-t', el).innerHTML = d ? d.html : ''; twFit(el); return; }
      let q = ''; try { q = String((P.currentProblem() || {}).key || '').replace(/^prereq-/, 'pre-'); } catch (e) { }
      const A2 = window.AwsajSteps, key = q + ':' + N.cur(); if (key === twQ) return; twQ = key;
      $('.tw-n', el).textContent = ''; $('.tw-t', el).textContent = '';
      if (A2 && A2.line && q) A2.line(q).then(d => { if (twQ !== key || !d) return; $('.tw-n', el).textContent = d.n; $('.tw-t', el).innerHTML = d.html; twFit(el); });
    }
    // the whole problem in the line: a long one gets smaller words, then a second line
    function twFit(el) { const t = $('.tw-t', el); el.classList.remove('tw-2'); t.style.fontSize = ''; for (let f = 24; f > 18 && t.scrollWidth > t.clientWidth + 1; f -= 1) t.style.fontSize = f + 'px'; if (t.scrollWidth > t.clientWidth + 1) el.classList.add('tw-2'); const v = el.offsetHeight + 'px'; if (root.style.getPropertyValue('--twh') !== v) { root.style.setProperty('--twh', v); setTimeout(fitHosted, 30); } }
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
      else schedule();                         // a wide tool's tab widens the deck; another tab gives the width back (tools-frame)
      render(); save();
      if (id === 'support') renderSupport(); if (id === 'contents') renderContents(); if (id === 'tools') renderToolsHome();
      if (isTool(id)) setTimeout(fitHosted, 30);
      setTimeout(() => { const el = tabEl(id); if (el && el.parentNode === scrollEl) el.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'smooth' }); }, 30);
    }
    function tapTab(id) {
      // Tools: back to the tool used last; with none in the panel, the page of tools to pick from
      if (id === 'tools') {
        if (isTool(S.active) && !folded()) { activate('tools'); return; }     // tapped again: pick another tool
        const last = S.tabs.filter(t => isTool(t.id) && !tabOut(t.id)).map(t => W[kOf(t.id)]).filter(Boolean).sort((a, b) => (b.used || 0) - (a.used || 0))[0];
        activate(last && S.active !== 'tools' ? 'tool:' + last.id : 'tools'); return;
      }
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
    const PCOL = { 'Warm-up': '#A4500E', 'Where we are': '#1F4E8C', Check: '#5B3F86', Learn: '#17706A', 'I Do': '#1F5FA8', 'We Do': '#2B6E2F', 'You Do': '#7A5A0B', Exit: '#A93226', XP: '#7E3480', MP: '#14325C', HW: '#1E6B2E' };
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
      if (late.length && !items.some(x => x.dataset.si === 'np')) { const d = h('div', 'gsi gsi-np', '<div class="gsih">✋ No writing access</div>'); d.dataset.si = 'np';
        late.forEach(n => d.appendChild(n.cloneNode(true))); items.unshift(d); }
      if (!body) { const sup = [...host.querySelectorAll('details.gsupport')][0];
        if (sup) { const d = h('div', 'gsi gsi-cv', '<div class="gsih">🧩 Concrete/visual access</div>'); d.dataset.si = 'cv'; d.appendChild(sup.cloneNode(true)); items.push(d); } }
      return items;
    }
    function supCount(host) { const n = host && +host.dataset.sups; return n || (host ? $$('.gss-c', host).length : 0) || (supItems(host).length); }
    function supBadge(host) {
      if (window.AwsajGuide3) return;               // guide3.js fills the Support tab and its badge (Tim, 14 Dec)
      const t = tabEl('support'); if (!t) return;
      const n = host ? supCount(host) : 0;
      let b = $('.tbadge', t); if (!b) { b = h('span', 'tbadge'); b.setAttribute('aria-hidden', 'true'); t.appendChild(b); }
      b.textContent = n || ''; b.hidden = !n; t.classList.toggle('has-sup', !!n);
      t.setAttribute('aria-label', 'Additional supports' + (n ? `: ${n} for this problem` : ''));
    }
    function renderSupport(force) {
      if (window.AwsajGuide3) { if (force) window.AwsajGuide3.sched(); return; }   // guide3.js owns the Support tab (Tim, 14 Dec)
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
            gt.innerHTML = '<span class="gtl">Tools:</span>'; list.forEach(c0 => { const sw = window.AwsajPlayer && window.AwsajPlayer.toolSwap, cfg = sw ? sw(c0) : c0, t = TOOLS[cfg.k], b = h('button', 'gtb'); b.type = 'button'; b.textContent = cfg.label || (t ? t[0] : cfg.k);
              if (t) b.onclick = () => openTool(cfg); else { b.disabled = true; b.title = 'Coming soon'; } gt.appendChild(b); }); });
        }
        box.appendChild(c);
      });
      swap(p.querySelector('.apdoc'));
    }
    // a chip of the guide's supports strip (or the ✋ chip on the best-tools row): this tab, at that support
    A.supports = (k, host) => {
      const qs = $$('#guideBody .gthis .gq');
      if (host && host.matches('.gq') && !host.classList.contains('gpick') && view === 'slides' && qs.includes(host)) N.go(N.cur(), qs.indexOf(host));
      activate('support'); renderSupport(true);
      const doc = $('#apSupport .doc'), sk = k === 'concrete' || k === 'visual' ? 'cv' : k;
      const go = () => { const t = doc && sk ? (doc.querySelector(`.g3sec-${sk}`) || (NAV.supportTarget ? NAV.supportTarget(doc, k) : null)) : null;
        if (t) { t.scrollIntoView({ block: 'start', behavior: 'smooth' }); t.classList.add('gsi-flash'); setTimeout(() => t.classList.remove('gsi-flash'), 1200); } };
      setTimeout(go, 60);
    };
    // the tab's name: "Additional supports", "Supports" when the deck is narrow
    function supName() { const t = tabEl('support'), tn = t && $('.tn', t); if (!tn) return;
      tn.textContent = 'Support'; }
    if (window.ResizeObserver) new ResizeObserver(() => supName()).observe(deck);
    /* ---------------- Contents: every part and problem; a tap goes there in the current view */
    function renderContents() {
      const p = pane('contents', false), doc = p && $('.doc', p); if (!doc) return;
      const v = view === 'slides' ? 'the slides' : 'the sheet';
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
      const st = w.where === 'stage' || w.where === 'overlay' || isWide(w);
      pl.innerHTML = ic(st ? 'small' : 'big'); pl.title = placeTitle(w, st); pl.setAttribute('aria-label', pl.title);
      pl.hidden = w.where === 'float';
      fl.innerHTML = ic(w.where === 'float' ? 'dockin' : 'float'); fl.title = w.where === 'float' ? 'Put it back in its tab' : 'Float this tool (or drag its title bar to an edge)'; fl.setAttribute('aria-label', fl.title);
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
      return { x: Math.max(8, innerWidth - rightW() - w - 24), y: m.y + m.h - hh - 16 - penOff };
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
      const f = $('.sfocus', sheetCam);
      if (f && f.getBoundingClientRect().width) { const r = f.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; }
      const C = camFor(view), t = C.target(), o = sheetEl.getBoundingClientRect(), cr = C.content.getBoundingClientRect(), z = cr.width / 794 || 1;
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
      const el = w.el;
      // the panel's size (Aa, Tim 12 Dec: like zoom, smaller or bigger): a kit tool in a tab takes it as its own size
      { const tz = Math.max(0.7, Math.min(1.45, tzNow)); if (el._tk && el.isConnected && w.where === 'tab' && el._tk.setZoom && Math.abs((el._tk.z || 1) - tz) > 0.01) el._tk.setZoom(tz); }
      // a band takes the height its kit tool asks for (tool_read): lay out again when the band is off by more than a little
      if (el._tk && el.isConnected && w.where === 'stage' && stageW() === w.id && bandE(edgeOf(w.k))) { const b = curBox(), r = stHost.getBoundingClientRect(); if (b && Math.abs(b.h - r.height) > 3) layout(false); }
      if (!el.isConnected || !el._setZ || (w.where !== 'tab' && w.where !== 'stage')) return;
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
      if (fresh) { capTools(id); if (!restoring && !quiet && performance.now() >= bootQuiet && !/^p-pc-/.test(id)) countUse(k); }
      // opened again with a problem's numbers while it was tucked in its tab: back out to its place
      // a tool restored after a reload mounts a moment later (its panel is adopted after restore ends): it keeps its tab
      // without taking the active one, so the tab that was open comes back (tools-frame: every tool opens as a tab)
      const boot = performance.now() < bootQuiet;
      if (!fresh && !restoring && !boot && !quiet && w.where === 'tab' && w.tucked) { sendOut(id); schedule(); save(); return; }
      if (!quiet && !restoring && !boot) {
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
    function togglePlace(id) { const w = W[id]; if (!w) return; if (canWide(w)) { wide(isWide(w) ? null : id); return; } if (w.where === 'stage' || w.where === 'overlay') toTab(id); else toStage(id); }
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
      hd = h('b', 'ap-rot', ic('rot')); hd.title = 'Turn: drag round. Double tap: straight again'; hd.setAttribute('aria-label', 'Turn the tool'); hd.setAttribute('role', 'button');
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
      const m = mainR(), dx = deckX(), l = leftW(), rr = innerWidth - rightW();
      if (y < m.y || y > m.y + m.h) return null;
      if (x >= dx && x < dx + deckW()) return 'tab';
      const d = { top: y - m.y, bottom: m.y + m.h - penOff - y, left: x - l, right: rr - x };
      const best = Object.entries(d).filter(([, v]) => v >= -40 && v < ZONE).sort((a, b) => a[1] - b[1])[0];
      return best ? best[0] : null;
    }
    function showZones(on, hot, w) {
      zonesEl.classList.toggle('on', !!on);
      if (!on) return;
      const m = mainR(), dw = deckW(), l = leftW(), sw = m.w - dw - camW(), hh = m.h - penOff;
      const Z = { top: [l, 0, sw, ZONE], bottom: [l, hh - ZONE, sw, ZONE], left: [l, 0, ZONE, hh], right: [l + sw - ZONE, 0, ZONE, hh], tab: [deckX(), 0, dw, m.h] };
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
        v = Math.max(0.15, Math.min(0.75, v / zOf(w)));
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
      if (b === addEl) { activate('tools'); return; }
      const id = b.closest('.ap-tab').dataset.id, w = isTool(id) ? W[kOf(id)] : null; if (!w) return;
      if (b.classList.contains('tx')) { const was = S.active === id; w.el.remove(); reconcile(); if (was && S.active === 'guide') tapTab('tools'); }   // the last tool closed: pick another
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
    // text size of the panel (Tim, 6 Dec, mockup B): one "Aa" button opens a small slider, 100 to 160%, remembered on this
    // device (awsajPlayer:aplus:textSize). The Guide, Support and Contents tabs grow; a tool in a tab keeps its own size.
    (function () {
      const btn = $('#apTsz'), pop = h('div', 'ap-ui'); pop.id = 'apTszPop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Text size of this panel'); pop.hidden = true;
      // Tim, 12 Dec: like the browser's zoom, smaller or bigger, and the whole panel (text, buttons, tools) together
      pop.innerHTML = '<div class="hd">Size of this panel</div><div class="row tz-row"><button type="button" class="tz-b" data-d="-1" aria-label="Smaller">−</button><b></b><button type="button" class="tz-b" data-d="1" aria-label="Bigger">+</button></div>' +
        '<input type="range" min="60" max="180" step="5" aria-label="Size of this panel, percent"><div class="ticks"><span>60%</span><span>100%</span><span>180%</span></div><small>Text, buttons and tools grow or shrink together.</small>';
      body.appendChild(pop);
      const rng = $('input', pop), out = $('b', pop);
      // Tim 14 Dec: the old 80% is the new 100% (the start size); the label is that new scale, the panel's real size is
      // label x 0.8. Saved as textSize2; an old saved size moves over (old 80% -> 100%).
      const BASE = 0.8;
      const apply = v => { v = Math.max(60, Math.min(180, Math.round(+v / 5) * 5 || 100)); deck.style.setProperty('--ap-tz', (v / 100 * BASE).toFixed(3)); rng.value = v; out.textContent = v + '%';
        btn.classList.toggle('on', v !== 100); tzNow = v / 100 * BASE; Object.values(W).forEach(w => { try { fitTool(w); } catch (e) { /* */ } }); return v; };
      pop.addEventListener('click', e => { const b = e.target.closest('.tz-b'); if (b) LS.set('textSize2', apply(+rng.value + 10 * +b.dataset.d)); });
      { const o = LS.get('textSize', null); apply(LS.get('textSize2', o != null && +o !== 100 ? Math.round(+o / BASE / 5) * 5 : 100)); }
      const place = () => { const r = btn.getBoundingClientRect(); pop.style.top = (r.bottom + 6) + 'px'; pop.style.left = Math.max(8, Math.min(innerWidth - 276, r.right - 268)) + 'px'; };
      const show = on => { pop.hidden = !on; btn.setAttribute('aria-expanded', on ? 'true' : 'false'); if (on) place(); };
      btn.onclick = e => { e.stopPropagation(); show(pop.hidden); };
      rng.addEventListener('input', () => { LS.set('textSize2', apply(rng.value)); });
      document.addEventListener('pointerdown', e => { if (!pop.hidden && !pop.contains(e.target) && !btn.contains(e.target)) show(false); }, true);
      document.addEventListener('keydown', e => { if (e.key === 'Escape' && !pop.hidden) show(false); });
      A.textSize = v => v == null ? +rng.value : LS.set('textSize2', apply(v));
    })();
    $('#apCollapse').onclick = () => { if (folded()) unfold(); else S.collapsed = true; lessonMenu(false); render(); schedule(); save(); };
    (function () {
      const edge = $('#apEdge'); let d = null, raf = 0; const dsg = () => (SD.deck === 'l' ? -1 : 1);
      edge.addEventListener('pointerdown', e => { d = { sx: e.clientX, w0: deckW() }; if (folded()) { unfold(); S.width = RAIL + 300; d.w0 = RAIL; } edge.setPointerCapture(e.pointerId); deck.classList.add('resizing'); e.stopPropagation(); });
      edge.addEventListener('pointermove', e => { if (!d) return;
        if (twoSide()) S.width2 = Math.round(Math.max(720, Math.min(innerWidth - 560, d.w0 - dsg() * (e.clientX - d.sx))));
        else S.width = Math.round(Math.max(280, Math.min(maxW(), d.w0 - dsg() * (e.clientX - d.sx))) / zTab()); cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { render(); layout(false); }); });
      const up = () => { if (!d) return; d = null; deck.classList.remove('resizing'); if (S.width < 330) { S.collapsed = true; S.width = null; } render(); layout(false); save(); setTimeout(fitHosted, 30); };
      edge.addEventListener('pointerup', up); edge.addEventListener('pointercancel', up);
    })();
    // Lesson ▾: This slide · Side deck (every open tab, Contents once) · Tools · Whole lesson; Settings and Feedback at the foot
    function lessonMenu(show) {
      const m = lmenu;
      if (show) {
        const row = (cmd, icon, label, key, extra = '') => `<button class="ap-mm" role="menuitem" data-cmd="${esc(cmd)}"${extra}>${ic(icon)}<span>${label}</span>${key ? `<kbd>${esc(key)}</kbd>` : ''}</button>`;
        const tabRow = t => { const mm = meta(t.id), w = isTool(t.id) ? W[kOf(t.id)] : null, st = w ? (isOut(w) ? whereName(w) : w.tucked ? 'in its tab, back out with a tap' : '') : ({ guide: 'teacher wording', support: meta('support').full.replace('Support: ', ''), contents: 'parts and problems' })[t.id] || '';
          const icon = t.id === 'guide' ? 'guide' : t.id === 'support' ? 'support' : t.id === 'contents' ? 'list' : t.id === 'tools' ? 'tools' : toolIc(w ? w.k : t.id, mm.full);
          const on = t.id === S.active && !folded();
          return `<button class="ap-mm${on ? ' sel' : ''}" role="menuitemradio" aria-checked="${on}" data-cmd="go:${esc(t.id)}">${ic(icon)}<span>${esc(PINNED.includes(t.id) ? mm.name : mm.full)}${st ? `<small>${esc(st)}</small>` : ''}</span>${on ? ic('check') : t.id === 'contents' ? '<kbd>C</kbd>' : t.id === 'guide' ? '<kbd>G</kbd>' : ''}</button>`; };
        const slides = view === 'slides', ans = $('#stage section.on .answer');
        let back = 'Back to where you were on the website';
        try { if (localStorage.getItem('awsaj_pathway') === 'intervention') back = 'Back to the Intervention pathway'; } catch (e) { }
        m.innerHTML = `<div class="lm-c"><h6>This slide</h6>` +
          row('answer', ans && !ans.hidden ? 'hide' : 'eye', ans && !ans.hidden ? 'Hide the answer' : 'Answer on this slide', 'A', slides && ans ? '' : ' disabled') +
          ($('#xpBtn') && !$('#xpBtn').hidden ? row('extra', 'plus', 'Extra Practice', 'X') : '') +
          row('big', 'big', 'You Do problem big', 'Enter') +
          `<h6>Side deck</h6>` + S.tabs.map(tabRow).join('') + `</div><div class="lm-c"><h6>Tools</h6>` +
          row('tools', 'tools', 'Open a tool…') +
          `<button class="ap-mm" role="menuitemcheckbox" aria-checked="${!!S.two}" data-cmd="two">${ic('two')}<span>Two tabs side by side</span><i class="ap-tg${S.two ? ' on' : ''}" aria-hidden="true"></i></button>` +
          (Object.values(W).some(isOut) ? row('tidy', 'tidy', 'Tidy: bring every tool in') : '') +
          (isTool(S.active) && W[kOf(S.active)] && !isOut(W[kOf(S.active)]) ? row('pop', 'float', `Float “${esc(meta(S.active).name)}”`) : '') +
          (Object.keys(W).length ? row('closetools', 'x', 'Close all tools') : '') +
          `<h6>Whole lesson</h6>` + row('print', 'print', 'Print checklist', 'Shift P') + row('whole', 'book', 'Whole guide') +
          row('short', 'clock', 'Group lesson set-up<small>who does what, papers and print for 2 or 3 groups</small>') +
          (pdfUrl ? row('pdf', 'pdf', 'Open the PDF<small>the student sheet PDF, in a new tab</small>') : '') + row('fs', 'fs', 'Full screen', 'F') +
          row('pd', 'slides', (() => { try { return window.top !== window && !!window.top.AwsajPD; } catch (x) { return false; } })() ? 'Show the PD slides<small>this lesson keeps its place</small>' : 'PD mode<small>the PD slides and this lesson; each keeps its place</small>') +
          row('home', 'path', esc(back)) + `</div>` +
          `<div class="lm-f"><button class="ap-btn" data-cmd="settings">${ic('gear')}<span>Settings</span></button><button class="ap-btn" data-cmd="feedback">${ic('chat')}<span>Feedback</span></button></div>`;
      }
      m.classList.toggle('on', !!show);
      $('#apLesson').setAttribute('aria-expanded', show ? 'true' : 'false');
      $('#apLesson').classList.toggle('on', !!show);
    }
    A.lessonMenu = lessonMenu;
    A.renderPos = () => renderPos();          // short.js: the position line says "Short · slide 4 / 9"
    $('#apLesson').onclick = e => { e.stopPropagation(); lessonMenu(!lmenu.classList.contains('on')); };
    // Print and Full screen in the header itself (Tim, 29 Nov: "it should be on all lesson viewer menus"), not only in the Lesson menu
    $('#apHdrPrint').onclick = () => { const N2 = window.AwsajNav || {}; if (N2.openPrint) N2.openPrint(); else window.print(); };
    $('#apHdrFs').onclick = () => (window.AwsajFullscreen ? window.AwsajFullscreen() : $('#fs').click());
    document.addEventListener('fullscreenchange', () => { const b = $('#apHdrFs .bl'); if (b) b.textContent = document.fullscreenElement ? 'Exit full screen' : 'Full screen'; });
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
      if (c === 'answer') { $('#ansBtn').click(); renderPos(); }
      if (c === 'extra') { P.extraPractice(); setTimeout(renderBits, 60); }
      if (c === 'big') { if (view !== 'slides') setView('slides'); setTimeout(() => $('#pkBig').click(), 150); }
      if (c === 'pd') { let T = null; try { T = window.top !== window && window.top.AwsajPD; } catch (x) { } if (T) T.show('deck'); else location.href = new URL('../../pd-mode.html?show=site&u=' + encodeURIComponent(location.pathname + location.search + location.hash), location.href).href; }
      if (c === 'short') { if (window.AwsajShort) window.AwsajShort.open(); }   // the set-up of the Group lesson (short.js); the Group button and group.html open the lesson itself
      if (c === 'pdf') { if (pdfUrl) window.open(pdfUrl, '_blank', 'noopener'); }
      if (c === 'fs') $('#fs').click();
      if (c === 'home') goBack();
      if (c === 'settings') settings(true);
      if (c === 'feedback') $('#fbBtn').click();
    });
    document.addEventListener('click', e => { if (!e.target.closest('#apLessonMenu,#apLesson,#sbMore,#sbMoreBtn')) lessonMenu(false); });

    /* ================================================================ opening tools */
    function openTool(cfg, o = {}) {
      const k = typeof cfg === 'string' ? cfg : cfg && cfg.k; const t = TOOLS[k]; if (!t) return;
      const TKx = window.AwsajTK, blank = TKx && TKx.loadProblem && !TKx.loadProblem();
      // a sister tool's button (tk.js doSwap, cfg._as) keeps its number even with "open tools blank" on
      const c = cfg && typeof cfg === 'object' && (!blank || cfg._as) ? cfg : null;
      // already open with no set-up: show it (the player would close it)
      const open = Object.values(W).find(w => w.k === k && w.el.isConnected);
      if (open && !c) {
        if (!o.auto && open.el.dataset.tkAuto) { delete open.el.dataset.tkAuto; save(); }    // the teacher clicked it: it is theirs now, kept at the next problem
        if (isOut(open)) { open.el.classList.remove('ap-pulse'); void open.el.offsetWidth; open.el.classList.add('ap-pulse'); }
        else if (open.tucked) sendOut(open.id);           // it came in from its place: back out there
        else activate('tool:' + open.id);
        return;
      }
      try { t[1](c || undefined); } catch (e) { console.error(e); }
    }
    A.openTool = openTool;
    // #slide=7&slides&tool=numberline (the search box, home/search.js): the tool opens with that problem's own set-up
    const linkTool = (/[#&]tool=([a-z0-9_-]+)/i.exec(location.hash) || [])[1];
    if (linkTool && TOOLS[linkTool]) { let n = 0; if (window.AwsajToolsLoad) window.AwsajToolsLoad(); const t = setInterval(() => { const TK = window.AwsajTK; if (!(A.ready && (TK && TK.setupFor)) && ++n < (window.AwsajToolsLoad ? 240 : 40)) return; clearInterval(t);
      let c = null; try { c = TK.wants(linkTool) && TK.setupFor(linkTool); } catch (e) { } openTool(c || linkTool);
      try { history.replaceState(history.state, '', location.href.replace(/&tool=[a-z0-9_-]+/i, '')); } catch (e) { } }, 250); }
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
    A.bestList = () => bestList();       // the problem's best tools, in order (tk.js: a new problem switches the open tool, Next tool)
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
    const NOT_ALL = new Set(['bar', 'money', 'bargraph', 'pictogram', 'pv1', 'pv10', 'pv100', 'grid', 'dots', 'rod', 'flat']);
    const allKeys = () => Object.keys(TOOLS).filter(k => !NOT_ALL.has(k));
    function showTools(show) {
      if (show) {
        const own = P.currentProblem() ? [] : (A.sheetBest || []).filter(c => TOOLS[c.k]), best = own.length ? own : bestList(), host = hostNote();
        const sup = host ? [...host.querySelectorAll('details.gsupport .gstool')].map(el => { try { return P.bestParse(el).list[0]; } catch (e) { return null; } }).filter(Boolean) : [];
        const mine = (L.tools || []).filter(k => TOOLS[k]);
        // a tool this problem has a set-up for opens with it (tk.js setupFor: best tools, support card, the old .gtools row)
        const TK = window.AwsajTK, su = k => { try { return (TK && TK.setupFor && TK.wants(k) && (!TK.loadProblem || TK.loadProblem()) && TK.setupFor(k)) || { k }; } catch (e) { return { k }; } };
        const btn = c => toolBtn(Object.keys(c).length > 1 ? c : su(c.k), 0, `<span class="pl">${PLACE_LBL[catPlace(c.k)] || ''}</span>`);
        // a support tool already in Best is not listed twice (tool audit C12)
        const bestK = new Set(best.slice(0, 3).map(c => c.k)); sup.splice(0, sup.length, ...sup.filter(c => !bestK.has(c.k)));
        const used = new Set(best.concat(sup).map(c => c.k));
        // All tools lists each tool once (tool audit C11, B9, B10): second names of one tool, the place value pieces and the old
        // whole-slide grid / dot paper / rod / flat stay out of the list; lessons' Best tools and support cards still open them
        toolsPop.innerHTML = `<h6>★ Best for ${own.length ? esc(A.sheetWhat) : esc(curLabel())}</h6>${best.length ? best.slice(0, 3).map((c, i) => toolBtn(c, i + 1, `<span class="pl">${PLACE_LBL[catPlace(c.k)] || ''}</span>`)).join('') : '<p class="ap-none">No best tools for this problem yet.</p>'}` +
          (sup.length ? `<h6>Support card</h6>${sup.map(btn).join('')}` : '') +
          (mine.filter(k => !used.has(k)).length ? `<h6>This lesson</h6>${mine.filter(k => !used.has(k)).map(k => btn({ k })).join('')}` : '') +
          `<h6>All tools</h6>${allKeys().filter(k => !used.has(k) && !mine.includes(k)).map(k => btn({ k })).join('')}`;
        toolsPop.scrollTop = 0;
      }
      toolsPop.classList.toggle('on', !!show);
    }
    /* ---------------- Tools with nothing chosen (Tim, 22 Dec): the problem's best tools, the same ones as the Guide's row;
       with no problem picked, the tools used most on this device and the whole tool menu under them */
    const COMMON = ['numberline', 'pvchart', 'barmodel', 'array', 'tenframe'];   // the tools the lessons' best tools name most (22 Dec count)
    function countUse(k) { const u = LS.get('toolUse', {}) || {}; u[k] = (u[k] || 0) + 1; LS.set('toolUse', u); }
    function topUsed() {
      const u = LS.get('toolUse', {}) || {};
      return Object.keys(u).filter(k => TOOLS[k]).sort((a, b) => u[b] - u[a]).concat(COMMON.filter(k => TOOLS[k])).filter((k, i, a) => a.indexOf(k) === i).slice(0, 5);
    }
    const guideBtns = () => $$('#guideBody .gbest-top .gbb:not(.gbecho):not(.planned)');
    let homeKey = '';
    function renderToolsHome() {
      const p = pane('tools', false), doc = p && $('.doc', p); if (!doc) return;
      const cp = P.currentProblem(), gb = cp ? guideBtns() : [], sb = cp ? [] : (A.sheetBest || []).filter(c => TOOLS[c.k]), bl = sb.length ? sb : cp && !gb.length ? bestList().filter(c => TOOLS[c.k]) : [];
      const name = b => ($('.gbt', b) || b).textContent.replace(/^[^A-Za-z]+/, '').trim();
      const n = S.tabs.filter(t => isTool(t.id)).length, best = gb.length || bl.length;
      const isOpen = (k, nm) => Object.values(W).some(w => w.el.isConnected && (w.k === k || (nm && meta('tool:' + w.id).name === nm)));       // an open tool has its tab above: not offered again
      const row = (attr, i, nm) => `<button class="th-b" type="button" ${attr}><i>${i + 1}</i><span>${esc(nm)}</span></button>`;
      const rows = gb.length ? gb.map((b, at) => ({ b, at })).filter(x => !isOpen(x.b.dataset.k, name(x.b))).map((x, i) => row(`data-gb="${x.at}"`, i, name(x.b))) : bl.length ? bl.filter(c => !isOpen(c.k, nameOf(c.k))).map((c, i) => row(`data-th='${esc(JSON.stringify(c))}'`, i, c.label || nameOf(c.k)))
        : topUsed().filter(k => !isOpen(k, nameOf(k))).map((k, i) => row(`data-th='${esc(JSON.stringify({ k }))}'`, i, nameOf(k)));
      const html = `<h3>${n ? 'Open another tool' : 'No tool is open'}</h3><p>${sb.length ? '★ Best tools for ' + esc(A.sheetWhat) : best ? `Best tools for this problem${curLabel() ? ' · ' + esc(curLabel()) : ''}` : 'Most used tools'}</p>${rows.join('')}` +
        (best ? `<button class="th-b th-all" type="button" data-thall>${ic('tools')}<span>All tools</span></button>` : `<p class="th-h">All tools</p><div class="th-menu">${allKeys().map(k => `<button class="th-m" type="button" data-th='${esc(JSON.stringify({ k }))}'>${ic(toolIc(k, nameOf(k)))}<span>${esc(nameOf(k))}</span></button>`).join('')}</div>`);
      if (html === homeKey) return; homeKey = html; doc.innerHTML = html;
    }
    A.toolName = nameOf; A.setSheetBest = (list, what) => { A.sheetBest = list; A.sheetWhat = what || 'this sheet'; homeKey = ''; renderToolsHome(); };   // an MW4K sheet's own tools (lessons/sheet/sheet.js)
    let homeT = 0;
    if ($('#guideBody')) new MutationObserver(() => { if (S.active !== 'tools') return; clearTimeout(homeT); homeT = setTimeout(renderToolsHome, 60); }).observe($('#guideBody'), { childList: true, subtree: true });
    deckBody.addEventListener('click', e => {
      const b = e.target.closest('#apToolsHome button'); if (!b) return;
      if ('thall' in b.dataset) { e.stopPropagation(); showTools(true); return; }
      if (b.dataset.gb != null) { const g = guideBtns()[+b.dataset.gb]; if (g) g.click(); return; }
      let cfg = null; try { cfg = JSON.parse(b.dataset.th); } catch (x) { }
      if (cfg) openTool(Object.keys(cfg).length > 1 ? cfg : cfg.k);
    });
    $('#apAll').onclick = e => { e.stopPropagation(); showTools(!toolsPop.classList.contains('on')); };
    document.addEventListener('click', e => { if (!e.target.closest('#apTools, #apAll, [data-mm=tools], [data-sb=tools]')) showTools(false); });

    // Navigate: ◀ ▶ step through the problems (a slide's boxes too), in the sheet's order
    $('#apPrev').onclick = () => { released = false; P.step(-1); };
    $('#apNext').onclick = () => { released = false; P.step(1); };
    $('#apViews').addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (b) setView(b.dataset.v); });
    function renderPos() {
      const cp = P.currentProblem(), CU = window.AwsajCatch, cu = view === 'slides' && CU && CU.on && CU.pos ? CU.pos() : null, lab = cu ? cu[0] : curLabel();   // catchup.js
      let sub = '';
      if (cu) sub = cu[1];
      else if (view === 'slides') sub = window.AwsajShort && window.AwsajShort.on() ? 'Group · ' + window.AwsajShort.pos() : `Slide ${N.cur() + 1} of ${P.slides.length}`;
      else { const q = N.sheetQ(); const n = P.sheetPages().length; sub = q ? `Page ${q.p + 1}${n ? ' of ' + n : ''}` : 'Sheet'; }
      $('#apPos').innerHTML = `<span>${esc(lab)}</span><small>${esc(sub)}</small>`;
      $('#apPos').title = cp && cp.text ? cp.text : lab;
      $$('#apViews button').forEach(b => { b.classList.toggle('on', b.dataset.v === view); if (b.dataset.v === 'sheet') b.disabled = !hasHtmlSheet && !L.sheet; });
      if (A.railRender) A.railRender();          // the rail's Slides | Sheet show the view too
      // a lesson with only a sheet PDF: its pages are pictures, so Magic answer is off on the Sheet (a note says so);
      // Magic color stays on there for the shapes drawn with the pen (S13, Tim 10 Dec)
      const noMagic = pdfOnly && view === 'sheet';
      $$('#apTeach .ap-mga').forEach(b => { b.disabled = noMagic; b.dataset.t0 = b.dataset.t0 || b.title; b.title = noMagic ? 'Magic answer is off: this lesson\'s sheet is a PDF only' : b.dataset.t0; });
      if (noMagic && MG && MG.mode() === 'answer') { MG.off(); syncInk(); }
      pdfNote.classList.toggle('on', noMagic); placePdfNote();
      // Show answer: any slide, pop-up or sheet (PDF view) page with an answer (player.js answer, magic.js)
      const AN = P.answer, ansHas = AN ? AN.has() : !!$('#stage section.on .answer'), ansOn = ansHas && (AN ? AN.shown() : !$('#stage section.on .answer').hidden);
      $('#apHdrAns').hidden = !ansHas;
      if (ansHas) { const hh = ic(ansOn ? 'hide' : 'eye') + `<span class="bl">${ansOn ? 'Hide' : 'Answer'}</span>`; if ($('#apHdrAns').innerHTML !== hh) $('#apHdrAns').innerHTML = hh; }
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
      $('#undo').click();
    };
    function clearHere() {
      $('#clear').click();
    }
    function syncInk() {
      const m = curInk();
      $$('#apTeach [data-ink]').forEach(b => b.classList.toggle('on', b.dataset.ink === m));
      penPopRender();
    }
    // the pen rail (Tim, 6 Dec, layout C): one thin column at the left: Pointer, Pen, Magic pen, Zoom + −, Focus, Undo, Redo,
    // and Full screen at its foot.
    // The Pen and the Magic pen each carry their colour dot; tapped again, a pen turns off. The tab beside a pen that is on opens ITS flyout: the colours, then the
    // same two sliders (Size, Transparency: same order, labels, style and range), then Eraser and Clear (both act at once;
    // Undo brings them back)
    let flyOpen = null, own = 'pen';              // the open flyout ('pen' | 'magic'), and the pen the eraser belongs to
    const RKOF = { pen: 'pen', hl: 'hl', magic: 'color' };     // each flyout's own button on the rail
    const TR = [0, 90];                           // Transparency: one range for both pens
    /* Arrange (Tim, 23 Dec: "you should be able to reorder the pen bar", "it saves in that browser"): press and hold a button
       on the rail, or More > Arrange the pen bar; then drag a button up or down (or the arrow keys on it). Full screen
       stays at the foot. A button that comes later (a new pin) goes in after its usual neighbor. */
    let arr = false, drag = null, hold = null, railIds = [];
    const railSaved = () => { const v = LS.get('railOrder', []); return Array.isArray(v) ? v.filter(x => typeof x === 'string') : []; };
    function railSort(ids) {
      const out = railSaved().filter((x, i, a) => ids.includes(x) && a.indexOf(x) === i);
      if (!out.length) return ids.slice();
      ids.forEach((id, i) => { if (!out.includes(id)) { let k = i - 1; while (k >= 0 && !out.includes(ids[k])) k--; out.splice(k < 0 ? 0 : out.indexOf(ids[k]) + 1, 0, id); } });
      return out;
    }
    function railSave(now) {
      const old = railSaved(), q = now.slice();                  // a button that is not here now (its pin is off) keeps its place
      LS.set('railOrder', old.map(x => now.includes(x) ? q.shift() : x).concat(q));
    }
    const railBtns = () => [...penPop.querySelectorAll(':scope > [data-ri]')];
    function arrange(on) { arr = !!on; flyOpen = null; dropHold(); penPopRender(); }
    A.arrange = arrange; A.resetRail = () => { LS.set('railOrder', []); penPopRender(); };
    function dropHold() { if (hold) clearTimeout(hold.t); hold = null; }
    penPop.addEventListener('pointerdown', e => {
      const b = e.target.closest('[data-ri]'); if (!b || (e.button && e.button !== 0)) return;
      if (!arr) { dropHold(); hold = { x: e.clientX, y: e.clientY, t: setTimeout(() => { hold = null; arrange(true); }, 650) }; return; }
      e.preventDefault(); b.focus({ preventScroll: true });
      drag = { b, id: e.pointerId, y: e.clientY, top: b.offsetTop }; b.classList.add('drag');
    });
    addEventListener('pointermove', e => {
      if (hold && Math.hypot(e.clientX - hold.x, e.clientY - hold.y) > 12) dropHold();
      if (!drag || e.pointerId !== drag.id) return;
      const b = drag.b, want = drag.top + e.clientY - drag.y;     // where the finger wants the button's top to be
      for (let n = 0; n < 40; n++) {
        const l = railBtns(), i = l.indexOf(b), up = l[i - 1], dn = l[i + 1];
        if (up && want < up.offsetTop + up.offsetHeight / 2 - 4) up.before(b);
        else if (dn && want + b.offsetHeight > dn.offsetTop + dn.offsetHeight / 2 + 4) dn.after(b);
        else break;
      }
      b.style.transform = `translateY(${want - b.offsetTop}px)`;
    });
    const dragEnd = e => {
      dropHold(); if (!drag || e.pointerId !== drag.id) return;
      drag.b.classList.remove('drag'); drag.b.style.transform = ''; drag = null;
      const now = railBtns().map(b => b.dataset.ri); if (now.join() !== railSort(railIds).join()) railSave(now);
      penPop._html = ''; penPopRender();
    };
    addEventListener('pointerup', dragEnd, true); addEventListener('pointercancel', dragEnd, true);
    penPop.addEventListener('contextmenu', e => { if (e.target.closest('[data-ri]')) e.preventDefault(); });      // a long press on a touch board
    // before every other handler of the rail: while arranging, a button only moves; the click that ends the long press does nothing
    penPop.addEventListener('click', e => {
      const a = e.target.closest('[data-arr]');
      if (a) { e.stopPropagation(); if (a.dataset.arr === 'reset') A.resetRail(); else arrange(false); return; }
      if (arr) { e.stopPropagation(); e.preventDefault(); }
    }, true);
    addEventListener('keydown', e => {
      if (!arr) return;
      if (e.key === 'Escape') { e.stopImmediatePropagation(); arrange(false); return; }
      const b = document.activeElement && document.activeElement.closest && document.activeElement.closest('#apPen [data-ri]');
      if (!b || (e.key !== 'ArrowUp' && e.key !== 'ArrowDown')) return;
      e.preventDefault(); e.stopImmediatePropagation();
      const l = railBtns().map(x => x.dataset.ri), i = l.indexOf(b.dataset.ri), k = i + (e.key === 'ArrowUp' ? -1 : 1); if (k < 0 || k >= l.length) return;
      l.splice(k, 0, l.splice(i, 1)[0]); railSave(l); penPopRender();
      const f = railBtns()[k]; if (f) f.focus({ preventScroll: true });
    }, true);
    penPop.addEventListener('scroll', () => placeTab(), { passive: true });
    // the options tab stands beside its pen, outside the rail (the rail scrolls, so the tab is placed on the screen)
    function placeTab() {
      const t = penPop.querySelector('.ap-opt'), b = t && penPop.querySelector(`[data-rk=${RKOF[t.dataset.opt]}]`); if (!b) return;
      const r = b.getBoundingClientRect(), p = penPop.getBoundingClientRect();
      t.style.top = r.top + 'px'; t.style.height = r.height + 'px'; t.style.visibility = r.top < p.top - 4 || r.bottom > p.bottom + 4 ? 'hidden' : '';
    }
    addEventListener('resize', () => placeTab());
    function penPopRender() {
      if (drag) return;                             // a button is being dragged: it is drawn again when it is let go
      const m = curInk(), mg = m === 'color', R = Object.assign({}, P.penRange || { w: [2, 40], t: TR });
      if (mg) own = 'magic'; else if (m === 'pen' || m === 'hl') own = m;
      if (flyOpen === 'magic' && !MG) flyOpen = null;
      // each rail button carries its word (data-w) and the rail its group names: shown by the one-top-bar layout (coach.css, 44a)
      const RW = { point: 'Pointer', pen: 'Pen', wand: 'Magic', hl: 'Highlight', board: 'Board', zin: 'In', zout: 'Out', undo: 'Undo', redo: 'Redo' };
      const rb = (i, t, on, at = '', inner = '') => `<button class="ap-ib ap-rb${on ? ' on' : ''}" type="button" ${at} data-w="${RW[i] || ''}" title="${t}" aria-label="${t}">${inner || ic(i)}</button>`;
      const rg = w => `<i class="ap-rg" aria-hidden="true">${w}</i>`;
      const sl = (k, lab, lo, hi, st) => `<label class="ap-sl"><span>${lab}</span><input type="range" data-sl="${k}" min="${lo}" max="${hi}" step="${st}" aria-label="${lab}"><output data-slo="${k}"></output></label>`;
      const HP = P.hl, penOn = m === 'pen' || (m === 'hl' && !HP) || (m === 'eraser' && own === 'pen'), hlOn = !!HP && (m === 'hl' || (m === 'eraser' && own === 'hl')), mgOn = mg || (m === 'eraser' && own === 'magic');
      const pc = P.color(), mc = MG ? MG.color() : '#1E88E5';
      const dot = c => `<i class="mini" style="background:${esc(c)}"></i>`;
      let fly = '';
      if (flyOpen) {
        const isMg = flyOpen === 'magic', isHl = flyOpen === 'hl';
        if (isHl) R.w = HP.range.w;
        const sws = isMg ? [...document.querySelectorAll('#mgPal [data-mgc]')].map(b => `<button class="ap-sw sm${b.dataset.mgc === mc ? ' on' : ''}" type="button" data-mgc="${esc(b.dataset.mgc)}" style="background:${esc(b.dataset.mgc)}" title="${esc(b.title)}" aria-label="${esc(b.title)}"></button>`)
          : isHl ? HP.colors.map(([c, n]) => `<button class="ap-sw sm${c === HP.color() ? ' on' : ''}" type="button" data-hlc="${c}" style="background:${c}" title="${n}" aria-label="${n}"></button>`)
          : [...document.querySelectorAll('#bar .sw')].map(b => `<button class="ap-sw sm${b.dataset.col === pc && m === 'pen' ? ' on' : ''}" type="button" data-col="${esc(b.dataset.col)}" style="background:${esc(b.dataset.col)}" title="${esc(b.title || 'Pen color')}" aria-label="${esc(b.title || 'Pen color')}"></button>`);
        fly = `<div class="ap-fh">${isMg ? 'Magic pen' : isHl ? 'Highlighter' : 'Pen'}</div><div class="ap-fsw">${sws.join('')}</div>` +
          `<span class="ap-sls">${sl(isHl ? 'hw' : 'w', 'Size', R.w[0], R.w[1], 1)}${sl(isMg ? 'mt' : isHl ? 'ht' : 't', 'Transparency', TR[0], TR[1], 5)}</span>` +
          `<div class="ap-frow"><button class="ap-ib ap-tb${m === 'eraser' ? ' on' : ''}" type="button" data-pa="eraser" title="Eraser: touch a line or a Magic mark to rub it out (E)" aria-label="Eraser">${ic('eraser')}<span>Eraser</span></button>` +
          `<button class="ap-ib ap-tb red" type="button" data-pa="clear" data-clear title="Clear all: the ink and the Magic marks here go at once (Undo brings them back)" aria-label="Clear">${ic('trash')}<span>Clear</span></button></div>` +
          (isMg ? `<span class="hint">Tap part of a picture, a number, a box or a word to color it in.</span><button class="ap-lk" type="button" data-fbm title="Feedback on the magic pen" aria-label="Feedback on the magic pen">${ic('chat')}<span>Feedback on the magic pen</span></button>` : '');
      }
      // the rail's buttons: [id, group, html]. A teacher can put them in an order of their own (Arrange, below)
      const pinB = window.AwsajBar && window.AwsajBar.railPinList ? window.AwsajBar.railPinList() : [];
      const items = [
        ['point', 'Pens', rb('point', 'Pointer: stop drawing (Esc)', m === 'point', 'data-rk="point"')],
        ['pen', 'Pens', rb('pen', 'Pen (P). Tap again to turn it off. Its colors and size are on the small tab beside it', penOn, 'data-rk="pen"', ic('pen') + dot(pc))],
        HP && ['hl', 'Pens', rb('hl', 'Highlighter (H). Tap again to turn it off. Its colors and size are on the small tab beside it', hlOn, 'data-rk="hl"', ic('hl') + dot(HP.color()))],
        MG && ['color', 'Pens', rb('wand', 'Magic pen: tap part of a picture, a number, a box or a word to color it in (M). Tap again to turn it off. Its colors are on the small tab beside it', mgOn, 'data-rk="color"', ic('wand') + dot(mc))],
        // the Board (M21, Tim 11 Dec): a blank whiteboard over the stage, same pens (board.js)
        window.AwsajBoard && ['board', 'Pens', rb('board', 'Board: a blank whiteboard to draw on (paper, pages), same pens', window.AwsajBoard.isOpen(), 'data-pa="board"')],
        ['zin', 'Zoom', rb('zin', 'Zoom in (Ctrl + wheel, two fingers)', false, 'data-pa="zin"')], ['zout', 'Zoom', rb('zout', 'Zoom out', false, 'data-pa="zout"')],
        ['focus', 'Zoom', `<button class="ap-ib ap-rb${focusedNow() ? ' on' : ''}" type="button" data-pa="focus" data-w="Focus" aria-pressed="${focusedNow()}" ${view === 'slides' && !slideCells() && !arr ? 'disabled' : ''} title="Focus: zoom to the problem; again: the whole slide or page" aria-label="Focus">${ic('focus')}</button>`],
        ['undo', 'Undo', rb('undo', 'Undo (Ctrl+Z)', false, 'data-pa="undo"')], ['redo', 'Undo', rb('redo', 'Redo (Ctrl+Y)', false, 'data-pa="redo"')],
        // buttons pinned in More (simplebar.js) sit here on the rail, so they always show (Tim 22 Dec: pins seemed to do nothing)
        ...pinB.map(x => ['pin:' + x.id, 'Pinned', x.html])
      ].filter(Boolean);
      const ids = items.map(x => x[0]), order = railSort(ids), mine = order.join() !== ids.join();
      railIds = ids;
      let grp = '';
      // the group names go with the usual order only: in an order of the teacher's own the groups are mixed
      const btns = order.map(id => { const x = items[ids.indexOf(id)], hd = mine || arr || x[1] === grp ? '' : (grp ? '<hr>' : '') + rg(x[1]); grp = x[1]; return hd + x[2].replace('<button ', `<button data-ri="${esc(id)}" `); }).join('');
      // a pen that is on carries a small tab: its options (Tim, 23 Dec: a second tap turns the pen off, it does not open them)
      const opt = arr ? '' : penOn ? 'pen' : hlOn ? 'hl' : mgOn ? 'magic' : '', on = { pen: 'Pen', hl: 'Highlighter', magic: 'Magic pen' }[opt];
      const tab = opt ? `<button class="ap-opt ap-ui" type="button" data-opt="${opt}" aria-expanded="${flyOpen === opt}" title="${on} options: colors, size, eraser, clear" aria-label="${on} options"><i style="background:${esc(opt === 'pen' ? pc : opt === 'hl' ? HP.color() : mc)}"></i><svg viewBox="0 0 8 14" aria-hidden="true"><path d="M1.5 2l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button>` : '';
      const html = btns +
        // Slides | Sheet just above Full screen (Tim, 13 Dec: "move the pdf screen buttons to the left bar above the full screen");
        // the bottom bar's own #apViews stays, hidden, so simplebar.js and the keys still press it
        `<div class="ap-rviews" role="group" aria-label="View">` +
        `<button class="ap-ib${view === 'slides' ? ' on' : ''}" type="button" data-rv="slides" aria-pressed="${view === 'slides'}" title="Slides" aria-label="Slides">${ic('slides')}<span>Slides</span></button>` +
        `<button class="ap-ib${view === 'sheet' ? ' on' : ''}" type="button" data-rv="sheet" aria-pressed="${view === 'sheet'}" ${!hasHtmlSheet && !L.sheet ? 'disabled' : ''} title="PDF: the student sheet here in the player, with the same pens (S)" aria-label="PDF">${ic('sheet')}<span>PDF</span></button></div>` +
        // Full screen at the foot of the rail (Tim, 6 Dec: "at the bottom of the left railing"): the lesson in a new tab, full screen
        `<button class="ap-ib ap-rb ap-rfs" type="button" data-pa="fs" data-w="Full screen" title="Full screen: open the lesson full screen in a new tab" aria-label="Full screen">${ic('fs')}</button>` +
        `<div class="ap-fly ap-ui${flyOpen === 'magic' ? ' mg' : ''}"${flyOpen ? '' : ' hidden'}>${fly}</div>` + tab +
        (arr ? `<div class="ap-arr ap-ui" role="group" aria-label="Arrange the buttons"><b>Arrange the buttons</b><p>Drag a button up or down. Your order is saved in this browser.</p><div><button type="button" class="ap-btn" data-arr="reset"${mine ? '' : ' disabled'}>Usual order</button><button type="button" class="ap-btn primary" data-arr="done">Done</button></div></div>` : '');
      penPop.classList.toggle('arr', arr);
      if (penPop._html !== html) { penPop.innerHTML = html; penPop._html = html; }
      penPop.querySelectorAll('[data-rk]').forEach(b => b.classList.toggle('open', !!flyOpen && b.dataset.rk === RKOF[flyOpen]));
      slSync();
      const fl = penPop.querySelector('.ap-fly'), cb = flyOpen && penPop.querySelector(`[data-rk=${RKOF[flyOpen]}]`);
      if (flyOpen && fl && cb) { const r = cb.getBoundingClientRect(); fl.style.top = Math.max(HDR + 4, Math.min(innerHeight - BAR - fl.offsetHeight - 4, r.top - 8)) + 'px'; }
      penPop.classList.add('on'); placeTab();
    }
    A.railRender = () => penPopRender();
    // Sides: put the rail and the Guide where SD says, then lay the stage out again (the slide or page fits the space between)
    function setSides() {
      try { localStorage.setItem('awsajPlayer:sides', JSON.stringify(SD)); } catch (e) { }
      applySides(); flyOpen = null; penPopRender(); render(); layout(false); setTimeout(() => { layout(false); try { fitHosted(); } catch (e) { } }, 260);
    }
    A.sides = { get: () => Object.assign({}, SD), set: (k, v) => { if (k in SD) { SD[k] = v; setSides(); } } };          // board.js: its rail button shows once it has loaded, and its on state
    // a tap outside the open flyout closes it
    addEventListener('pointerdown', e => { if ((flyOpen || arr) && !e.target.closest('#apPen')) { flyOpen = null; arr = false; penPopRender(); } }, true);
    function slSync() {
      const v = { w: P.penW ? P.penW() : 8, t: P.penT ? P.penT() : 0, mt: MG && MG.trans ? MG.trans() : 0, hw: P.hl ? P.hl.w() : 0, ht: P.hl ? P.hl.t() : 0 };
      penPop.querySelectorAll('[data-sl]').forEach(r => { const k = r.dataset.sl; if (document.activeElement !== r || +r.value !== v[k]) r.value = v[k]; });
      penPop.querySelectorAll('[data-slo]').forEach(o => { const k = o.dataset.slo; o.textContent = k === 'w' || k === 'hw' ? String(v[k]) : v[k] + '%'; });
    }
    penPop.addEventListener('input', e => {
      const r = e.target.closest && e.target.closest('[data-sl]'); if (!r) return;
      const k = r.dataset.sl;
      if (k === 'w' && P.setPenW) P.setPenW(r.value);
      if (k === 't' && P.setPenT) P.setPenT(r.value);
      if (k === 'mt' && MG && MG.setTrans) MG.setTrans(r.value);
      if (k === 'hw' && P.hl) P.hl.setW(r.value);
      if (k === 'ht' && P.hl) P.hl.setT(r.value);
      slSync();
    });
    penPop.addEventListener('click', e => {
      const c = e.target.closest('[data-col]'), mg = e.target.closest('[data-mgc]'), hc = e.target.closest('[data-hlc]');
      if (hc && P.hl) { P.hl.setColor(hc.dataset.hlc); if (MG && MG.mode()) MG.off(); if (P.tool() !== 'hl') P.setTool('hl'); }
      if (c) { if (MG && MG.mode()) MG.off(); const b = document.querySelector(`#bar .sw[data-col="${c.dataset.col}"]`); if (b) b.click(); if (P.tool() !== 'pen') P.setTool('pen'); }
      if (mg && MG) { MG.setColor(mg.dataset.mgc); if (MG.mode() !== 'color') MG.set('color'); }
      const pa = e.target.closest('[data-pa]'), k = pa && pa.dataset.pa, rk = e.target.closest('[data-rk]'), rv = e.target.closest('[data-rv]');
      if (rv && !rv.disabled) { flyOpen = null; setView(rv.dataset.rv); }
      if (k === 'clear') { clearHere(); flyOpen = null; }
      else if (k === 'undo') $('#undo').click();
      else if (k === 'redo') $('#redo').click();
      else if (k === 'eraser') {
        if (flyOpen) own = flyOpen;
        if (MG && MG.mode()) MG.off();
        if (P.tool() !== 'eraser') P.setTool('eraser');
        else if (own === 'magic' && MG) { P.setTool('point'); MG.set('color'); }
        else P.setTool(own === 'hl' ? 'hl' : 'pen');
        flyOpen = null;
      }
      else if (k === 'zin' || k === 'zout') zoomHere(k === 'zin' ? 1.25 : 0.8);
      else if (k === 'focus') toggleFocus();
      else if (k === 'board') { if (window.AwsajBoard) window.AwsajBoard.toggle(); }
      else if (k === 'fs') { if (window.AwsajFullLink) window.AwsajFullLink.open(); else { const f = $('#fs'); if (f) f.click(); } }
      if (rk) {
        const r = rk.dataset.rk, m = curInk();
        flyOpen = null;
        // a second tap on a pen that is on turns it off: back to the Pointer (Tim, 23 Dec)
        if (r === 'pen' || r === 'hl') { if (m === r) P.setTool('point'); else { if (MG && MG.mode()) MG.off(); P.setTool(r); } own = r; }
        else if (r === 'color') { if (m === 'color') { MG.off(); P.setTool('point'); } else { if (P.tool() === 'eraser') P.setTool('point'); if (MG) MG.set('color'); } own = 'magic'; }
        else { if (MG && MG.mode()) MG.off(); P.setTool(r); flyOpen = null; }
      }
      const op = e.target.closest('[data-opt]'); if (op) flyOpen = flyOpen === op.dataset.opt ? null : op.dataset.opt;
      if (c || mg || hc) flyOpen = null;                     // a colour picked: the flyout closes
      if (e.target.closest('[data-fbm]')) { flyOpen = null; const b = $('#mgFb'); if (b) b.click(); }
      syncInk();
    });
    // A.fly(owner): open a pen's flyout (tests, keys); null closes it
    A.fly = w => { flyOpen = RKOF[w] ? w : null; penPopRender(); };
    new MutationObserver(syncInk).observe(body, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('awsaj:pensize', syncInk);       // [ and ] or Settings: the Size slider follows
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
            <div class="sec"><h4>Look</h4><p class="hint">Light, Dark or Soft lavender, and the slides in Dark: in <b>More</b> at the top right. Number Fluency follows it.</p></div>
            <div class="sec ap-sides"><h4>Sides</h4>${[['pen', 'Pens'], ['deck', 'Guide']].map(([k, n]) => `<div class="ap-sd-row"><b>${n}</b><div class="ap-seg" role="group" aria-label="${n}: left or right">${[['l', 'Left', 'pleft'], ['r', 'Right', 'pright']].map(([v, t, i]) => `<button type="button" data-side="${k}" data-sv="${v}" class="${SD[k] === v ? 'on' : ''}" aria-pressed="${SD[k] === v}">${ic(i)}<span>${t}</span></button>`).join('')}</div></div>`).join('')}
              <div class="ap-sd-row"><button type="button" class="ap-btn" data-act="swapsides">${ic('swap')}<span>Swap both</span></button><span class="hint">Slides and the PDF view both follow.</span></div></div>
            <div class="sec"><h4>Sheet</h4>${sw('whole', !!LS.get('wholePage', false), 'Always show the whole page', 'Off: the sheet opens on the whole page; tap a problem to zoom in to it.')}</div>
          </div><div>
            <div class="sec"><h4>Pen on the board</h4><div class="ap-seg full" role="group" aria-label="Pen size">${['Thin', 'Medium', 'Thick'].map((n, i) => `<button data-psz="${i}" class="${P.size() === i ? 'on' : ''}"><i class="dot" style="width:${[6, 11, 17][i]}px;height:${[6, 11, 17][i]}px"></i><span>${n}</span></button>`).join('')}</div>
              <p class="hint">Palm and sleeve touches are ignored; a stylus beats a finger; two fingers move the page. <kbd>[</kbd> <kbd>]</kbd> change the size.</p></div>
            <div class="sec"><h4>Tools</h4>${tk ? sw('tk', tk.beta(), 'New tools', 'The redesigned Touch + Context tools. Open a tool again to see it.', ' <em class="ap-badge">beta</em>') : ''}
              ${tk && tk.loadProblem ? sw('loadp', tk.loadProblem(), 'Open tools with this problem\'s numbers', 'Off: a tool opens blank, ready for the class to build.') : ''}
              <button type="button" class="ap-btn wide" data-act="resetplaces">${ic('reset')}<span>Put every tool back in its usual place</span></button></div>
          </div></div>
          <div class="sh-f">${ic('layout')}<span class="hint">Layout: <b>A+ (calm stage with tabs)</b></span><button type="button" class="ap-btn quiet" data-act="classic">Use the classic player</button><button type="button" class="ap-btn primary" data-x>Done</button></div></div>`;
        applyTheme(false);
      }
      setDlg.classList.toggle('on', !!show);
    }
    setDlg.addEventListener('click', e => {
      if (e.target === setDlg || e.target.closest('[data-x]')) return settings(false);
      const z = e.target.closest('[data-psz]'); if (z) { P.setSize(+z.dataset.psz); $$('[data-psz]').forEach(b => b.classList.toggle('on', b === z)); syncInk(); }
      const s = e.target.closest('[data-set]');
      if (s) {
        const on = s.getAttribute('aria-checked') !== 'true', k = s.dataset.set;
        s.setAttribute('aria-checked', on ? 'true' : 'false'); s.classList.toggle('on', on);
        if (k === 'tk' && window.AwsajTK) { window.AwsajTK.setBeta(on); toast(on ? 'New tools on: open a tool again to see it' : 'Old tools on: open a tool again to see it'); }
        if (k === 'loadp' && window.AwsajTK) { window.AwsajTK.setLoadProblem(on); toast(on ? 'Tools open with this problem\'s numbers' : 'Tools open blank'); }
        if (k === 'whole') { LS.set('wholePage', on); if (view !== 'slides') camFor(view).focus(); }
      }
      const a = e.target.closest('[data-act]'), act = a && a.dataset.act;
      const sd = e.target.closest('[data-side]');
      if (sd || act === 'swapsides') {
        if (sd) SD[sd.dataset.side] = sd.dataset.sv; else { SD.pen = SD.pen === 'l' ? 'r' : 'l'; SD.deck = SD.deck === 'l' ? 'r' : 'l'; }
        setSides();
        $$('[data-side]', setDlg).forEach(b => { const on = SD[b.dataset.side] === b.dataset.sv; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
      }
      if (act === 'resetplaces') { try { Object.keys(localStorage).filter(x => /^awsajPlayer:aplus:(place|edge|size|float|out|ovl):/.test(x)).forEach(x => localStorage.removeItem(x)); } catch (x) { } toast('Every tool opens at its usual place again.'); a.classList.add('done'); }
      if (act === 'classic') {          // a whole-player switch: ask first, in the sheet (no browser pop-up on the board)
        $('.sh-f', setDlg).innerHTML = `${ic('layout')}<span class="hint"><b>Switch to the classic player?</b> The lesson reloads; your ink and tools stay. Switch back in the classic ⚙ Settings.</span><button type="button" class="ap-btn" data-act="keep">Cancel</button><button type="button" class="ap-btn primary" data-act="toclassic">Switch</button>`;
      }
      if (act === 'keep') settings(true);
      if (act === 'toclassic') { try { localStorage.setItem('awsajPlayer:layout', 'classic'); } catch (x) { } const u = new URL(location.href); u.searchParams.delete('layout'); if (u.href === location.href) location.reload(); else location.replace(u.href); }
    });

    /* ================================================================ camera column */
    // the old camera column is gone: what changed it (the focus, the page) now refreshes the pen rail's Focus button
    function camHTML() { try { penPopRender(); } catch (e) { } try { P.answer.sync(); if (window.AwsajBar) window.AwsajBar.sync(); } catch (e) { } }      // Show answer follows the focus
    // a slide with several boxes: a drag, a pinch or the wheel lets go of the box (the whole slide again)
    // Focus on the rail: the first press zooms to the focused problem, the second shows the whole slide or page again
    function focusedNow() { if (view === 'slides') return !!cellRect(); const C = camFor(view); return !C.free && !C.overview; }
    function toggleFocus() {
      if (view === 'slides') {
        if (cellRect()) { releaseSlide(); return; }
        if (!slideCells()) return;
        released = false; const k = Math.max(0, P.pick());
        if (P.pick() !== k) P.setPick(k); animNext = true; N.fit(); setTimeout(camHTML, DUR + 20); return;
      }
      const C = camFor(view);
      if (focusedNow()) { C.overview = true; C.uz = 1; C.fit(true); }
      else {
        C.overview = false; C.uz = 1;
        // no problem picked yet (the page opened whole): Focus picks the first problem on the page in view
        const map = P.sheetMap || [];
        if (!$('.sfocus', C.content)) { const pg = C.pageAt().pg, m = map.find(x => x.p === pg) || map[0]; if (m) { sheetAct = Date.now(); P.focusSheet(m); } }
        C.focus();
      }
      setTimeout(camHTML, DUR + 20);
    }
    function zoomHere(f) {
      if (view === 'slides') { A.slideZoom(f); return; }
      const C = camFor(view);
      if (C.free) C.zoomBy(f); else { C.uz = Math.max(0.4, Math.min(5, (C.uz || 1) * f)); C.fit(true); }
      setTimeout(camHTML, DUR + 20);
    }
    function releaseSlide() { if (released || P.pick() < 0) { released = true; return; } released = true; animNext = true; N.fit(); camHTML(); }
    (function () {
      let g = null; const pts = new Map();
      wrap.addEventListener('pointerdown', e => {
        if (view !== 'slides' || P.tool() !== 'point' || (MG && MG.mode()) || e.target.closest('.piece, .pcchip, #ydhead, button')) return;
        pts.set(e.pointerId, { x: e.clientX, y: e.clientY }); g = { x: e.clientX, y: e.clientY, done: false };
        if (pts.size > 1) g.done = true;                 // two fingers move and pinch the slide (below), keeping the focus
      });
      addEventListener('pointermove', e => {
        if (!g || g.done || !pts.has(e.pointerId)) return;
        if (Math.hypot(e.clientX - g.x, e.clientY - g.y) >= THRESH && cellRect()) { g.done = true; slideNoClick = Date.now(); releaseSlide(); }
      });
      const up = e => { pts.delete(e.pointerId); if (!pts.size) g = null; };
      addEventListener('pointerup', up); addEventListener('pointercancel', up);
      // the wheel or a trackpad moves the slide, Ctrl + wheel (a trackpad pinch) zooms about the pointer
      wrap.addEventListener('wheel', e => {
        if (view !== 'slides' || e.target.closest('.ap-ui, #ydhead')) return;
        e.preventDefault();
        const T = slideT, o = wrap.getBoundingClientRect(), p = { x: e.clientX - o.left, y: e.clientY - o.top };
        if (e.ctrlKey) { const s = Math.max(minS(), Math.min(6, T.s * Math.exp(-e.deltaY * 0.004))) ; const k = s / T.s; slideTo({ s, x: p.x - (p.x - T.x) * k, y: p.y - (p.y - T.y) * k }); }
        else slideTo({ s: T.s, x: T.x - (e.shiftKey ? e.deltaY : e.deltaX), y: T.y - (e.shiftKey ? 0 : e.deltaY) });
      }, { passive: false });
      // two fingers move and pinch the slide (one finger or the stylus still writes); Space + drag moves it with a mouse or pen
      const tp = new Map(); let mv = null;
      const at = e => { const o = wrap.getBoundingClientRect(); return { x: e.clientX - o.left, y: e.clientY - o.top }; };
      const mid2 = () => { const a = [...tp.values()]; return { x: a.reduce((s, q) => s + q.x, 0) / a.length, y: a.reduce((s, q) => s + q.y, 0) / a.length }; };
      const spr = () => { const a = [...tp.values()]; return a.length < 2 ? 1 : Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y) || 1; };
      const base = () => { mv = { T0: Object.assign({}, slideT), c0: mid2(), d0: spr() }; };
      wrap.addEventListener('pointerdown', e => {
        if (view !== 'slides' || e.target.closest('.ap-ui, #ydhead, button')) return;
        const space = P.spaceDown && P.spaceDown();
        if (e.pointerType !== 'touch' && !space) return;
        if (space) { e.preventDefault(); e.stopPropagation(); P.spaceUse(); }
        tp.set(e.pointerId, at(e));
        if (space || tp.size >= 2) base();
      }, true);
      addEventListener('pointermove', e => {
        if (!tp.has(e.pointerId)) return;
        tp.set(e.pointerId, at(e)); if (!mv) return;
        const c = mid2(), T0 = mv.T0, s = tp.size > 1 ? Math.max(minS(), Math.min(6, T0.s * spr() / mv.d0)) : T0.s;
        slideNoClick = Date.now();
        slideTo({ s, x: c.x - (mv.c0.x - T0.x) / T0.s * s, y: c.y - (mv.c0.y - T0.y) / T0.s * s });
      }, true);
      const tUp = e => { if (!tp.delete(e.pointerId)) return; if (tp.size >= 2 || (tp.size && P.spaceDown && P.spaceDown())) base(); else mv = null; };
      addEventListener('pointerup', tUp, true); addEventListener('pointercancel', tUp, true);
      wrap.addEventListener('click', e => { if (Date.now() - slideNoClick < 350) { e.stopImmediatePropagation(); e.stopPropagation(); e.preventDefault(); } }, true);
    })();
    let slideNoClick = 0;

    /* ================================================================ following the lesson */
    let bitsQ = 0;
    function renderBits() {
      cancelAnimationFrame(bitsQ);
      bitsQ = requestAnimationFrame(() => { if (twOn) toolLine(); renderPos(); renderBest(); renderSupport(); renderContents(); camHTML(); syncInk(); });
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
    // A+ / A− on a kit tool: its tab, band or split grows or shrinks with it (tool audit A8)
    // In the panel a tool has the panel's size (fitTool), so its own A+ / A− (More) moves that size: before 27 Dec the press was undone at once
    document.addEventListener('wy-zoom', e => { const w = Object.values(W).find(x => x.el === e.target), z = e.detail && e.detail.z;
      if (w && w.where === 'tab' && z && Math.abs(z - Math.max(0.7, Math.min(1.45, tzNow))) > 0.01) A.textSize(z / 0.8 * 100);      // 0.8: the panel's 100%
      render(); schedule(false); setTimeout(fitHosted, 60); });
    // a band's kit tool asks for the height it needs (tk.js fit): lay out again (once per frame)
    let wantQ = 0;
    document.addEventListener('wy-want', e => {
      const k = stageW(); if (!k || !W[k] || W[k].el !== e.target || !bandE(edgeOf(W[k].k))) return;
      cancelAnimationFrame(wantQ); wantQ = requestAnimationFrame(() => { const b = curBox(), r = stHost.getBoundingClientRect(); if (b && Math.abs(b.h - r.height) > 3) layout(false); });
    });
    // the page itself never scrolls (scrollIntoView on a problem frame could move it): the camera moves the pages
    window.addEventListener('scroll', () => { if (scrollX || scrollY) scrollTo(0, 0); });
    [document.documentElement, body, wrap].forEach(el => el.addEventListener('scroll', () => { if (el.scrollTop || el.scrollLeft) { el.scrollTop = 0; el.scrollLeft = 0; } }));

    /* ================================================================ start */
    // the Coach layout (coach.js): a taller top (the part bar row) and a bottom bar that folds away
    A.frame = (hdr, bar) => { HDR = hdr; BAR = bar; root.style.setProperty('--ap-hdr', hdr + 'px'); root.style.setProperty('--ap-bar', bar + 'px'); schedule(false); };
    A.ready = true;
    A.state = () => ({ view, tabs: S.tabs.map(t => t.id), active: S.active, collapsed: folded(), autoFold, deckW: deck.getBoundingClientRect().width, stage: S.stage,
      tools: Object.values(W).map(w => ({ id: w.id, k: w.k, where: w.where, tucked: !!w.tucked, upd: !!w.upd })), released, pick: P.pick(), slide: N.cur(),
      free: view !== 'slides' ? camFor(view).free : false, sheetQ: N.sheetQ() ? N.sheetQ().q : null, penOff, slideT: Object.assign({}, slideT) });
    // is one problem in focus (zoomed in to), not the whole slide or page? Show answer then answers that problem only (magic.js)
    A.one = sheet => (sheet ? focusedNow() : !released);
    A.view = () => view; A.setView = setView; A.free = () => (view !== 'slides' ? camFor(view).free : false); A.cam = () => camFor(view); A.releaseSlide = releaseSlide;
    A.focusBox = i => { released = false; P.setPick(i); animNext = true; N.fit(); };      // focus box i (the old camera column's box buttons)
    // the one-top-bar layout (coach.js): the rail's width, the Guide's default narrower by shift, a fixed Guide width and
    // room kept free at the right of the slide (Both view); sheetEntry: the sheet's place of the problem in focus
    A.ly = o => { if (o) { if ('penW' in o) PENW = o.penW; ['shift', 'deckW', 'extraR'].forEach(k => { if (k in o) LY[k] = o[k]; }); render(); layout(false); } return Object.assign({ penW: PENW, deckWNow: deckW(), leftW: leftW(), rightW: rightW() }, LY); };
    A.sheetEntry = () => sheetEntry(P.currentProblem());
    // the sheet view's pages, for a page that has only a sheet (lessons/sheet/): go to page i (0 first), and where it is now
    A.sheetPage = i => sheetC.page(i); A.sheetAt = () => sheetC.pageAt().pg;
    A.freeRect = () => freeRect(16 / 9); A.W = W; A.S = S; A.settings = settings; A.showTools = showTools;
    // panels already open (none, normally): adopt them
    $$('body > .panel').forEach(adopt);
    // restore this lesson's tools (with their numbers and places)
    if (saved && Array.isArray(saved.tabs) && saved.tabs.length) {
      const back = () => {
        restoring = true;
        saved.tabs.forEach(t => {
          const k = t.k; if (!TOOLS[k]) return;
          if (t.where === 'stage') LS.set('place:' + k, 'stage'); else if (t.where === 'float') LS.set('place:' + k, 'float'); else if (t.where === 'overlay') LS.set('place:' + k, 'overlay'); else LS.set('place:' + k, 'tab');
          try { TOOLS[k][1](t.cfg || undefined); } catch (e) { }
          // a tool the player opened for the problem stays the player's: the next problem replaces it (tk.js problemChanged)
          const pe = t.auto && document.getElementById(kOf(t.id)); if (pe) pe.dataset.tkAuto = '1';
          const w = Object.values(W).find(x => x.k === k); if (w && t.tucked && w.where === 'tab') w.tucked = true;
        });
        restoring = false; bootQuiet = performance.now() + 2500;
      };
      if (!window.AwsajToolWait) {
        back(); S.active = saved.active || 'guide';
        if (saved.two && tab(saved.two)) S.two = saved.two;
      } else {
        // the tools are still on their way (tk/later.js): the lesson opens on its Guide, and the tabs come back when the tools are here. Until
        // then nothing is saved over them. The class has moved to another problem: they stay closed, as at any new problem
        if (isTool(S.active)) S.active = 'guide'; if (isTool(S.two)) S.two = null;
        const was = S.active; restoring = true;
        try { window.AwsajTK.problemChanged(); } catch (e) { }      // where the class is now
        window.AwsajToolsLoad().then(() => {
          if (window.AwsajTK.moved) { restoring = false; save(); return; }
          back(); if (S.active === was || isTool(S.active)) S.active = saved.active || 'guide';
          if (saved.two && tab(saved.two)) S.two = saved.two;
          render(); layout(false); save();
        });
      }
    }
    render();
    syncInk();
    // the tools came after the lesson (tk/later.js): the Best tools buttons, and an open Tools menu, take their set-ups
    window.addEventListener('awsaj:tools', () => { try { renderBest(); if ($('#apTools').classList.contains('on')) showTools(true); } catch (e) { } });
    // start in the player's view (it remembers slides or sheet; an old saved "pdf" view is the Sheet)
    if (N.mode() === 'sheet') setView('sheet', { force: true });
    else body.classList.add('ap-v-slides');
    layout(false);
    renderBits();
    requestAnimationFrame(() => { root.classList.remove('aplus-boot'); layout(false); setTimeout(fitHosted, 120); });
  }
})();
