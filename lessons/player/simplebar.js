/* Simple toolbar (Tim, 4 Dec, Simplify item 3; mockup handoff/simplify/03-toolbar.png).
   Big labeled buttons: Back, Next, Pen, Eraser, Magic color, Magic answer, Show answer, More (Tim, 5 Dec, night: Tools moved
   to More), plus (Tim, 5 Dec) Full screen (a new tab)
   and the Slides | PDF switch, always on the bar. More opens one grouped menu (Writing, Lesson,
   Other) with every other button of the old bar. A teacher can pin any More item onto the bar (the pin on its right);
   pins are remembered on this device (localStorage awsajPlayer:barPins); "Reset toolbar" puts back the defaults.
   It works over both layouts (classic #bar and A+ #apbar): the old bar stays in the page, hidden, and each new button
   presses the old one, so every function and keyboard shortcut is unchanged.
   On by default; ?bar=full (remembered) shows the old bar again, ?bar=simple turns it back on. Automated test browsers
   (navigator.webdriver) keep the old bar unless a test asks for ?bar=simple, so the older suites test what they test.
   Other scripts add More items with window.AwsajBar.add(item) (stems.js adds "Stems"). */
(function () {
  'use strict';
  if (window.AwsajBar) return;
  const root = document.documentElement;
  const LSK = 'awsajPlayer:bar', PINK = 'awsajPlayer:barPins';
  const ON = (() => {
    try {
      const q = (location.search.match(/[?&]bar=(\w+)/) || [])[1];
      if (q) localStorage.setItem(LSK, q === 'full' ? 'full' : 'simple');
      const v = localStorage.getItem(LSK);
      return v ? v === 'simple' : !navigator.webdriver;
    } catch (e) { return !navigator.webdriver; }
  })();
  const extra = [];                                   // items other scripts add before the bar is built
  const B = window.AwsajBar = { on: ON, add: it => { extra.push(it); if (B.ready) build(); } };
  if (!ON) return;
  root.classList.add('sb');

  const $ = s => document.querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // Lucide (vendor/lucide.js); the three it lacks are here (lucide-static, ISC): pin, ellipsis, hand
  const OWN = { pin: '<path d="M12 17v5"/><path d="M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z"/>',
    ellipsis: '<circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/><circle cx="5" cy="12" r="1"/>',
    hand: '<path d="M18 11V6a2 2 0 0 0-2-2a2 2 0 0 0-2 2"/><path d="M14 10V4a2 2 0 0 0-2-2a2 2 0 0 0-2 2v2"/><path d="M10 10.5V6a2 2 0 0 0-2-2a2 2 0 0 0-2 2v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/>' };
  const icon = n => { const I = window.AwsajIcons; if (I && I.has(n)) return I.svg(n, { cls: 'lu' });
    return `<svg class="lu" data-lu="${n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${OWN[n] || ''}</svg>`; };
  const AP = () => root.classList.contains('aplus') && !!$('#apbar');
  const pick = (a, c) => () => $(AP() ? a : c) || $(c);          // the A+ button, else the classic one
  // shown in its own bar: hidden by its own state (hidden attribute or display:none on it or a group), not by our hiding
  function shown(el) {
    if (!el) return false;
    // the A+ top bar's buttons are hidden by simplebar.css: there only their own state counts (hidden, inline display)
    if (el.closest('#aphdr')) return !el.hidden && el.style.display !== 'none';
    for (let x = el; x && x !== document.body; x = x.parentElement) {
      if (x.id === 'bar' || x.id === 'apbar' || x.id === 'aphdr') return true;
      if (x.hidden || getComputedStyle(x).display === 'none') return false;
    }
    return true;
  }
  const isOn = el => !!el && (el.classList.contains('on') || el.getAttribute('aria-pressed') === 'true');
  const press = el => { if (el) el.click(); };
  const P = () => window.AwsajPlayer || {};
  const mode = () => { try { return P().nav.mode(); } catch (e) { return 'slides'; } };

  /* ---------------------------------------------------------------- the buttons */
  const inkSel = k => pick(`#apTeach [data-ink="${k}"]`, `#bar [data-tool="${k}"]`);
  const toggleInk = k => () => { const el = inkSel(k)(); if (isOn(el)) press(inkSel('point')()); else press(el); };
  // Full screen (Tim, 5 Dec): the lesson opens full screen in a NEW tab (the tab asks for one tap: browsers only go
  // full screen on a tap); always on the bar. The F key still makes this tab full screen.
  function fullTab() {
    if (window.AwsajFullLink) return window.AwsajFullLink.open();     // the shared full-screen link (fullscreen-link.js): the exact state
    const u = new URL(location.href); u.searchParams.set('fs', '1');
    try { const c = P().nav; if (c && c.mode() === 'slides') u.hash = 'slide=' + (c.cur() + 1); } catch (e) { }
    window.open(u.href, '_blank');
  }
  // Slides | PDF (Tim, 5 Dec): a two-way switch, always on the bar. PDF is the student sheet's pages inside the player
  // (the Sheet view: the same pens and toolbar), never a new tab.
  const viewBtn = v => v === 'pdf' ? pick('#apViews [data-v="sheet"]', '#modeSheet')() : pick('#apViews [data-v="slides"]', '#modeSlides')();
  function setView(v) { if ((v === 'pdf') !== (mode() === 'sheet')) press(viewBtn(v)); }
  const KEYSVG = '<svg class="lu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.8-9.8M16 7l3.5 3.5M13.5 9.5l2 2"/></svg>';
  function openKey() {
    const L = window.LESSON || {}, back = document.activeElement; if (document.getElementById('sbKey')) return;
    const ms = L.masteryHtml ? L.masteryHtml + '&key' : '', c = (() => { try { return P().slides[P().nav.cur()]; } catch (e) { return null; } })();
    const first = c && c.dataset.ms != null && ms ? ms : c && c.dataset.sec === 'XP' && L.extraHtml ? 'extra.html?key' : 'sheet.html?key';
    const o = document.createElement('div'); o.id = 'sbKey'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-label', 'Answer key');
    o.innerHTML = '<div class="sbk"><header>' + KEYSVG + '<b>Answer key</b>' + (ms ? '<button type="button" data-k="sheet.html?key">Lesson</button><button type="button" data-k="' + esc(ms) + '">Advanced Practice</button>' : '') + '<button type="button" class="x" data-x="1">Close</button></header><iframe aria-label="Answer key"></iframe></div>';
    const f = o.querySelector('iframe'), show = u => { f.src = u; o.querySelectorAll('[data-k]').forEach(b => b.setAttribute('aria-pressed', String((b.dataset.k === ms) === (u === ms)))); };
    const shut = () => { document.removeEventListener('keydown', esc1, true); o.remove(); if (back && back.isConnected) back.focus({ preventScroll: true }); };
    const esc1 = e => { e.stopPropagation(); if (e.key === 'Escape') { e.preventDefault(); shut(); } };      // the lesson's own keys rest while the key is open
    o.addEventListener('click', e => { if (e.target === o || e.target.closest('[data-x]')) return shut(); const b = e.target.closest('[data-k]'); if (b) show(b.dataset.k); });
    f.addEventListener('load', () => { try { f.contentWindow.addEventListener('keydown', e => { if (e.key === 'Escape') shut(); }); } catch (e) { } });
    document.addEventListener('keydown', esc1, true); document.body.appendChild(o); show(first); o.querySelector('.x').focus({ preventScroll: true });
  }
  const CORE = [
    { id: 'fs', label: 'Full screen', ic: 'maximize', run: fullTab, avail: () => true, title: 'Open the lesson full screen in a new tab' },
    { id: 'view', special: 'seg' },
    { id: 'back', label: 'Back', ic: 'chevron-left', el: pick('#apPrev', '#prev'), title: 'Back (←)' },
    { id: 'count' },
    { id: 'next', label: 'Next', ic: 'chevron-right', el: pick('#apNext', '#next'), title: 'Next (→)', cls: 'go' },
    { id: 'pen', label: 'Pen', ic: 'pen-line', el: inkSel('pen'), run: toggleInk('pen'), title: 'Pen (P). Tap again for the pointer' },
    { id: 'eraser', label: 'Eraser', ic: 'eraser', el: inkSel('eraser'), run: toggleInk('eraser'), title: 'Eraser (E). Tap again for the pointer' },
    // Magic color on the bar by default (Tim, 5 Dec, option A); taps open pictures and problems big until it is picked
    { id: 'mgcolor', label: 'Magic color', ic: 'paintbrush', el: pick('#apTeach [data-ink="color"]', '#mgColor'), title: 'Magic color: tap part of a picture, a number, a box or a word to color it in (M). Tap again to stop' },
    // Show answer (Tim, 5 Dec, night): on every slide, pop-up and sheet (PDF view) page whose problems have an answer
    // (player.js + magic.js decide); off only where none has one
    // Magic answer on the bar by default too (Tim, 5 Dec, night)
    { id: 'mganswer', label: 'Magic answer', ic: 'scan-eye', el: pick('#apTeach [data-ink="answer"]', '#mgAns'), title: 'Magic answer: tap an answer box to reveal its answer. Tap again to hide it' },
    // Clear on the bar (Tim, 10 Dec, S12): one tap takes every mark off this slide or PDF page: pen and highlighter ink,
    // Magic color fills and Magic answers. It presses the player's own Clear (player.js clears the ink and magic.js its
    // marks in that same click), so one Undo brings it all back. A word and an icon, no tooltip (S7).
    { id: 'clear', label: 'Clear', ic: 'trash-2', el: () => $('#clear'), avail: () => !!$('#clear'), noTip: true, cls: 'clr' },
    { id: 'answer', label: 'Show answer', ic: 'eye', el: pick('#apHdrAns', '#ansBtn'), title: 'Show the answer to the problem on screen (A)', cls: 'ans',
      avail: () => { const a = P().answer; return a ? !!a.has() : shown(pick('#apHdrAns', '#ansBtn')()); },
      // it toggles (Tim, 6 Dec): pressed while answers show, "Hide answer" then
      active: () => ansOn(), word: () => ansWord(), icw: () => ansOn() ? 'eye-off' : 'eye',
      tip: () => ansOn() ? 'Hide the answer (A)' : 'Show the answer to the problem on screen (A)' },
    // Key (Tim, 23 Dec): the answer key, in the PDF view only (the lesson rows have Mastery Practice where Answer key was).
    // It opens over the lesson: the student sheet with its answers, or the Extra Practice or Mastery key when that part is open
    // An MW4K sheet or an uploaded PDF has no sheet.html of its own, so no Key here (the sheet's own bar links its key).
    { id: 'key', label: 'Key', svg: KEYSVG, run: openKey, avail: () => mode() === 'sheet' && /^sheet\.html/.test((window.LESSON || {}).sheetHtml || ''), gone: true, title: 'Answer key: the answers in red, to look at or print', cls: 'key' }
    // Tools is not on the bottom bar (Tim, 5 Dec, night): the tools stay in More, the guide's best tools and the lesson menu
  ];
  // a lesson Warm-up slide (warmans.js): its boxes' answers
  const warm = () => { try { return window.AwsajWarmAns && window.AwsajWarmAns.ready ? window.AwsajWarmAns.state() : []; } catch (e) { return []; } };
  const ansOn = () => { const w = warm(); if (w.length) return w.some(Boolean); try { const a = P().answer; return !!(a && a.has() && a.shown()); } catch (e) { return false; } };
  const ansWord = () => ansOn() ? 'Hide answer' : 'Show answer';
  const ITEMS = [
    // Writing
    { id: 'point', g: 'Writing', label: 'Pointer', ic: 'pointer', el: inkSel('point'), title: 'Pointer (Esc)' },
    { id: 'hl', g: 'Writing', label: 'Highlight', ic: 'highlighter', el: inkSel('hl'), title: 'Highlighter (H)' },
    { id: 'colors', g: 'Writing', label: 'Color and size', ic: 'palette', special: 'colors', title: 'Pen color and pencil size ([ and ])' },
    { id: 'undo', g: 'Writing', label: 'Undo', ic: 'undo-2', el: pick('#apUndo', '#undo'), title: 'Undo (Ctrl+Z)' },
    // Clear is on the bar itself now (S12), so it is not in More
    // Lesson
    { id: 'pkup', g: 'Lesson', label: 'Last problem', ic: 'chevron-up', el: () => $('#pkUp'), title: 'Pick the last problem (↑)' },
    { id: 'pkdn', g: 'Lesson', label: 'Next problem', ic: 'chevron-down', el: () => $('#pkDn'), title: 'Pick the next problem (↓)' },
    { id: 'big', g: 'Lesson', label: 'Show problem big', ic: 'maximize-2', el: () => $('#pkBig'), title: 'Show the picked You Do problem big (Enter)' },
    { id: 'guide', g: 'Lesson', label: 'Guide', ic: 'notebook-text', el: () => $('#guideBtn'), title: 'Guide D teaching notes (G)', active: () => document.body.classList.contains('guideopen') },
    { id: 'xp', g: 'Lesson', label: 'Extra Practice', ic: 'plus', el: pick('#apHdrXp', '#xpBtn'), title: 'Extra Practice (X)' },
    { id: 'np', g: 'Lesson', label: 'No writing access', ic: 'hand', el: pick('#apNp', '#npBtn'), title: 'No writing access: answer this problem on the board (W)' },
    { id: 'lesson', g: 'Lesson', label: 'Lesson menu', ic: 'menu', el: () => AP() ? $('#apLesson') : null, title: 'Lesson menu: this slide, the side deck, tools, print' },
    { id: 'tools', g: 'Lesson', label: 'Tools', ic: 'toolbox', el: pick('#apAll', '#moreBtn'), avail: () => !!pick('#apAll', '#moreBtn')(), title: 'Math tools for this problem and the tool library' },
    // Tim, 25 Dec: the Group lesson has its own button (short.js); pressed again, the full lesson is back
    { id: 'group', g: 'Lesson', label: 'Group lesson', ic: 'users', run: () => { const S = window.AwsajShort; if (S.on()) S.setOn(false); else S.start(); }, avail: () => !!window.AwsajShort && !!(window.LESSON || {}).id && !window.LESSON.paper, active: () => !!(window.AwsajShort && window.AwsajShort.on()), title: 'Group lesson: the short lesson for 2 or 3 groups. Tap again for all slides' },
    { id: 'tidy', g: 'Lesson', label: 'Tidy tools', ic: 'shrink', el: () => AP() ? $('#apbar [data-tidy]') : null, title: 'Bring every tool back into its tab' },
    // Other
    { id: 'print', g: 'Other', label: 'Print', ic: 'printer', el: () => AP() ? $('#apHdrPrint') : $('#navPrint') || $(mode() === 'sheet' ? '#printBtn' : '#prtBtn'), title: 'Print: the student sheet, Extra Practice, cards, the teacher wording' },
    { id: 'settings', g: 'Other', label: 'Settings', ic: 'settings', el: pick('#apSetB', '#dockCfg'), title: 'Settings' },
    // layout C (Tim, 6 Dec): Magic answer leaves the A+ row for More (the pens, the eraser and Magic color are on the rail)
    { id: 'mgans', g: 'Writing', label: 'Magic answer', ic: 'scan-eye', el: () => AP() ? $('#apTeach [data-ink="answer"]') : null, title: 'Magic answer: tap an answer box to reveal its answer. Tap again to hide it' },
    { id: 'fb', g: 'Other', label: 'Feedback', ic: 'message-square', el: pick('#apFbB', '#fbBtn'), title: 'Feedback on this slide or page (K)' }
  ];
  const GROUPS = ['Writing', 'Lesson', 'Other'];
  const all = () => ITEMS.concat(extra.filter(x => x && x.id && !ITEMS.some(i => i.id === x.id)));
  const byId = id => CORE.find(i => i.id === id) || all().find(i => i.id === id);
  const avail = it => it.special ? true : it.avail ? it.avail() : shown(it.el && it.el());
  const active = it => it.active ? it.active() : isOn(it.el && it.el());
  function run(it) {
    if (it.run) return it.run();
    const el = it.el && it.el(); if (!el) return;
    const inner = el.tagName === 'A' ? el.querySelector('button') : null;
    press(inner || el);
  }

  /* ---------------------------------------------------------------- pins (this device) */
  let pins = (() => { try { const v = JSON.parse(localStorage.getItem(PINK) || '[]'); return Array.isArray(v) ? v.filter(x => typeof x === 'string') : []; } catch (e) { return []; } })();
  const savePins = () => { try { localStorage.setItem(PINK, JSON.stringify(pins)); } catch (e) { } };
  function togglePin(id) { pins = pins.includes(id) ? pins.filter(x => x !== id) : pins.concat(id); savePins(); build(); openMenu(true); }
  function resetPins() { pins = []; savePins(); if (window.AwsajAplus && window.AwsajAplus.resetRail) window.AwsajAplus.resetRail(); build(); openMenu(true); }

  /* ---------------------------------------------------------------- build */
  let bar, menu;
  let pinRail = [];
  const RAILW = { pkup: 'Back', pkdn: 'Next', colors: 'Colors', mgans: 'Answer', big: 'Big', xp: 'Extra', lesson: 'Menu', stimer: 'Timer', ican: 'I can', sayit: 'Echo', regen: 'Buttons', settings: 'Settings', fb: 'Feedback', tour: 'Tour', np: 'No writing', group: 'Group' };   // short rail words (the rail is 72 px)
  // the pinned buttons as rail buttons (word under the icon, like Pointer and Pen); aplus.js puts them under Undo / Redo
  const railPin = it => `<button type="button" class="ap-ib ap-rb sb-rp" data-sb="${it.id}" data-w="${esc(RAILW[it.id] || it.short || it.label)}" title="${esc(it.title || it.label)}" aria-label="${esc(it.label)}">${it.svg || icon(it.ic)}</button>`;
  const railPinList = () => pinRail.map(it => ({ id: it.id, html: railPin(it) }));      // one by one: a teacher can put them in another order (aplus.js Arrange)
  const btnHtml = (it, extraCls) => `<button type="button" class="sb-b${it.cls ? ' ' + it.cls : ''}${extraCls || ''}" data-sb="${it.id}" ${it.noTip ? `aria-label="${esc(it.label)}"` : `title="${esc(it.title || it.label)}"`}>${it.svg || icon(it.ic)}<span class="sb-w">${esc(it.label)}</span></button>`;
  function build() {
    if (!bar) {
      bar = document.createElement('div'); bar.id = 'sbar'; bar.setAttribute('role', 'toolbar'); bar.setAttribute('aria-label', 'Lesson toolbar');
      document.body.appendChild(bar);
      menu = document.createElement('div'); menu.id = 'sbMore'; menu.setAttribute('role', 'menu'); menu.setAttribute('aria-label', 'More buttons'); menu.hidden = true;
      document.body.appendChild(menu);
      bar.addEventListener('click', onBar); menu.addEventListener('click', onMenu);
      quickTap();
      // the A+ deck can be made narrower: refit the row (Clear drops its word first) whenever the bar's width changes
      if (window.ResizeObserver) { let rw = 0; new ResizeObserver(() => { if (bar.clientWidth !== rw) { rw = bar.clientWidth; fitBar(); } }).observe(bar); }
    }
    // layout C (Tim, 6 Dec): no bottom bar in A+: the row is one compact icon row at the foot of the right panel (the side
    // deck); Pen, Eraser and Magic color are on the pen rail at the left, Magic answer is in More
    const dk = AP() && $('#apdeck');
    // the one-top-bar layout (coach.js, 44a): the row is the bottom bar again, full width (Unit, Back / Next, Clear, Answer)
    const ly = dk && root.classList.contains('ly44') && $('#lyBot');
    const host = ly || dk;
    if (host && bar.parentElement !== host) host.appendChild(bar);
    root.classList.toggle('sb-foot', !!dk && !ly);
    const RAILED = ['pen', 'eraser', 'mgcolor', 'mganswer', 'fs', 'view'];   // Full screen sits at the foot of the pen rail (Tim, 6 Dec); Slides | PDF just above it (Tim, 13 Dec)
    let h = '<div class="sb-in">';
    const hasPdf = !!(window.LESSON || {}).sheet;
    CORE.filter(it => !(dk && RAILED.includes(it.id))).forEach(it => {
      if (it.id === 'count') h += '<span class="sb-count" id="sbCount"></span>';
      else if (it.id === 'view') h += `<span class="sb-seg" id="sbView" role="group" aria-label="Slides or PDF"><button type="button" data-v="slides" title="The slides">${icon('presentation')}<span class="sb-w">Slides</span></button>` +
        `<button type="button" data-v="pdf" title="${hasPdf ? 'The student sheet (PDF) here in the player, with the same pens (S)' : 'This lesson has no student sheet yet'}"${hasPdf ? '' : ' disabled'}>${icon('file-text')}<span class="sb-w">PDF</span></button></span><span class="sb-gap"></span>`;
      else h += btnHtml(it);
      if (it.id === 'next') h += '<span class="sb-gap"></span>';
    });
    // A+: a pinned No writing access goes up to the top bar, next to Print (its own button there)
    root.classList.toggle('sb-pin-np', pins.includes('np'));
    // the one-top-bar layout (ly44): pinned buttons go on the pen rail at the left (aplus.js asks railPins()), which always
    // shows; the bottom bar folds away behind "Buttons" in the PDF view, so pins put there looked like they did nothing (Tim 22 Dec)
    const toRail = !!(ly && window.AwsajAplus && window.AwsajAplus.railRender);
    const ONRAIL = ['point', 'hl', 'undo'];         // the rail has these itself: a pin would show the same button twice
    pinRail = toRail ? pins.map(byId).filter(it => it && !CORE.includes(it) && !(it.id === 'np' && AP()) && !ONRAIL.includes(it.id)) : [];
    if (!toRail) pins.map(byId).filter(it => it && !CORE.includes(it) && !(it.id === 'np' && AP())).forEach(it => { h += btnHtml(it, ' pinned'); });
    if (window.AwsajAplus && window.AwsajAplus.railRender) setTimeout(() => window.AwsajAplus.railRender(), 0);
    const rail = document.getElementById('apPen');
    if (rail && !rail._sbPins) { rail._sbPins = true; rail.addEventListener('click', e => { const b = e.target.closest('[data-sb]'); if (!b || !rail.contains(b)) return; e.stopPropagation(); const it = byId(b.dataset.sb); if (it && !b.disabled) { run(it); later(); } }); }
    // the one-top-bar layout: More is the top bar's own button (same id), so the row leaves it out
    if (!(ly && $('#aphdr #sbMoreBtn'))) h += `<button type="button" class="sb-b sb-more" id="sbMoreBtn" aria-haspopup="menu" aria-expanded="false" title="More buttons">${icon('ellipsis')}<span class="sb-w">More</span></button>`;
    h += '</div>';
    bar.innerHTML = h;
    let m = '';
    GROUPS.forEach(g => {
      const its = all().filter(i => (i.g || 'Other') === g); if (!its.length) return;
      m += `<div class="sb-g"><div class="sb-gh">${g}</div><div class="sb-gl">`;
      its.forEach(it => {
        m += `<div class="sb-mi" data-mi="${it.id}"><button type="button" class="sb-mb" role="menuitem" data-sb="${it.id}" title="${esc(it.title || it.label)}">${icon(it.ic)}<span class="sb-w">${esc(it.label)}</span></button>` +
          (toRail && ONRAIL.includes(it.id) ? '' : `<button type="button" class="sb-pin${pins.includes(it.id) ? ' on' : ''}" data-pin="${it.id}" aria-pressed="${pins.includes(it.id)}" title="${pins.includes(it.id) ? 'Take it off the toolbar' : 'Put it on the toolbar'}" aria-label="${pins.includes(it.id) ? 'Unpin' : 'Pin'} ${esc(it.label)}">${icon('pin')}</button>`) + '</div>';
        if (it.special === 'colors') m += '<div class="sb-colors" id="sbColors"></div>';
      });
      m += '</div></div>';
    });
    m += `<div class="sb-foot"><span>${icon('pin')} Pin a button to keep it on the toolbar.</span>${window.AwsajAplus && window.AwsajAplus.arrange ? `<button type="button" class="sb-reset" id="sbArr">${icon('grip')}<span>Arrange the pen bar</span></button>` : ''}<button type="button" class="sb-reset" id="sbReset">${icon('rotate-ccw')}<span>Reset toolbar</span></button></div>`;
    menu.innerHTML = m;
    if (window.AwsajLooks) window.AwsajLooks.menu(menu);      // the Look block at the top of More (looks.js)
    fillColors(); sync(); fitBar();
  }
  function fillColors() {
    const box = $('#sbColors'); if (!box) return;
    const sws = [...document.querySelectorAll('#bar .sw')], szs = [...document.querySelectorAll('#bar .sz')];
    box.innerHTML = sws.map((s, i) => `<button type="button" class="sb-sw${isOn(s) ? ' on' : ''}" data-sw="${i}" style="background:${esc(s.dataset.col)}" aria-label="Pen color"></button>`).join('') +
      '<span class="sb-sep"></span>' + szs.map((s, i) => `<button type="button" class="sb-sz${isOn(s) ? ' on' : ''}" data-sz="${i}" aria-label="${esc(s.title)}"><i style="width:${[6, 11, 18][i] || 10}px;height:${[6, 11, 18][i] || 10}px"></i></button>`).join('');
  }

  /* ---------------------------------------------------------------- events */
  /* Back and Next answer a light, quick or slightly moving touch (Tim 14 Dec: "needs to be more sensitive"). A board's
     browser drops the click when the finger drifts a few pixels or lifts slowly; here the press counts on pointerup
     when the finger stayed within 40 px of where it went down, and the click that may follow is skipped. */
  const QUICK = { back: 1, next: 1 };
  let tapRec = null, tapSkip = 0;
  B.tapped = () => Date.now() < tapSkip;      // the press has counted: the click after it is not a second one (probsteps.js asks)
  function quickTap() {
    bar.addEventListener('pointerdown', e => {
      const b = e.target.closest('[data-sb]'); if (!b || !QUICK[b.dataset.sb] || b.disabled || (e.button && e.button !== 0)) return;
      tapRec = { id: b.dataset.sb, x: e.clientX, y: e.clientY, pid: e.pointerId }; b.classList.add('sb-press');
    });
    const end = e => {
      const r = tapRec; if (!r || e.pointerId !== r.pid) return; tapRec = null;
      bar.querySelectorAll('.sb-press').forEach(x => x.classList.remove('sb-press'));
      if (Math.hypot(e.clientX - r.x, e.clientY - r.y) > 40 && e.type !== 'pointercancel') return;
      const it = byId(r.id); if (!it) return;
      run(it); tapSkip = Date.now() + 600; later();      // counted from AFTER the slide is drawn: on a slow board that took longer than 0.6 s and the click counted too, so one press skipped a slide (27 Dec)
    };
    document.addEventListener('pointerup', end, true); document.addEventListener('pointercancel', end, true);
  }
  function onBar(e) {
    const q = e.target.closest('[data-sb]'); if (q && QUICK[q.dataset.sb] && Date.now() < tapSkip) return;
    const v = e.target.closest('#sbView [data-v]'); if (v) { if (!v.disabled) setView(v.dataset.v); later(); return; }
    const b = e.target.closest('[data-sb], #sbMoreBtn'); if (!b) return;
    if (b.id === 'sbMoreBtn') return openMenu(menu.hidden);
    const it = byId(b.dataset.sb); if (!it || b.disabled) return;
    run(it); later();
  }
  function onMenu(e) {
    const pin = e.target.closest('[data-pin]'); if (pin) { e.stopPropagation(); return togglePin(pin.dataset.pin); }
    if (e.target.closest('#sbReset')) return resetPins();
    if (e.target.closest('#sbArr')) { openMenu(false); window.AwsajAplus.arrange(true); return; }
    const sw = e.target.closest('[data-sw]'); if (sw) { press(document.querySelectorAll('#bar .sw')[+sw.dataset.sw]); const t = P().setTool; if (t && !/pen|hl/.test(P().tool ? P().tool() : '')) press(inkSel('pen')()); fillColors(); later(); return; }
    const sz = e.target.closest('[data-sz]'); if (sz) { press(document.querySelectorAll('#bar .sz')[+sz.dataset.sz]); fillColors(); return; }
    const b = e.target.closest('[data-sb]'); if (!b || b.disabled) return;
    const it = byId(b.dataset.sb); if (!it || it.special) return;
    openMenu(false); run(it); later();
  }
  function openMenu(on) {
    if (!menu) return;
    menu.hidden = !on; const mb = $('#sbMoreBtn'); if (mb) { mb.setAttribute('aria-expanded', String(!!on)); mb.classList.toggle('on', !!on); }
    if (on) { sync(); placeMenu(); }
  }
  function placeMenu() {
    // the one-top-bar layout: More is in the top bar's Tools; the menu opens under it
    const tm = root.classList.contains('ly44') && $('#aphdr #sbMoreBtn');
    if (tm && tm.offsetWidth) { const r = tm.getBoundingClientRect(); menu.style.bottom = 'auto'; menu.style.top = (r.bottom + 8) + 'px';
      menu.style.right = Math.max(8, innerWidth - r.right) + 'px'; menu.style.maxHeight = Math.max(200, innerHeight - r.bottom - 16) + 'px'; return; }
    menu.style.top = '';
    const mb = $('#sbMoreBtn'); if (!mb) return;
    const r = mb.getBoundingClientRect(), br = bar.getBoundingClientRect();
    if (bar.parentElement && bar.parentElement.classList.contains('collapsed')) {       // layout C, the deck folded: beside the row
      menu.style.bottom = Math.max(8, innerHeight - r.bottom) + 'px'; menu.style.right = (innerWidth - br.left + 8) + 'px';
      menu.style.maxHeight = Math.max(200, r.bottom - 16) + 'px'; return;
    }
    menu.style.bottom = (innerHeight - br.top + 8) + 'px';
    menu.style.right = Math.max(8, innerWidth - r.right) + 'px';
    menu.style.maxHeight = Math.max(200, br.top - 16) + 'px';
  }
  document.addEventListener('pointerdown', e => { if (menu && !menu.hidden && !menu.contains(e.target) && !e.target.closest('#sbMoreBtn')) openMenu(false); }, true);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu && !menu.hidden) { openMenu(false); e.stopPropagation(); } }, true);
  document.addEventListener('keyup', () => later());

  /* ---------------------------------------------------------------- state: copy the old buttons' state */
  let raf = 0;
  function later() { if (raf) return; raf = requestAnimationFrame(() => { raf = 0; sync(); }); setTimeout(sync, 120); }
  function sync() {
    if (!bar) return;
    const c = $('#sbCount');
    if (c) {
      const ap = AP() && $('#apPos');
      if (ap) c.innerHTML = ap.innerHTML; else { const k = $('#count'); c.textContent = k ? k.textContent : ''; }
    }
    bar.querySelectorAll('[data-sb]').forEach(b => upd(b, byId(b.dataset.sb), true));
    bar.querySelectorAll('#sbView [data-v]').forEach(b => { const on = (b.dataset.v === 'pdf') === (mode() === 'sheet'); b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); });
    if (menu && !menu.hidden) menu.querySelectorAll('[data-sb]').forEach(b => upd(b, byId(b.dataset.sb), false));
    // the old bar's height is the room the player leaves: sit exactly over it
    const old = AP() ? $('#apbar') : $('#bar');
    if (old && old.offsetHeight) root.style.setProperty('--sb-h', old.offsetHeight + 'px');
    // layout C: the deck folded, the row stands up at the foot of its rail; the deck's tabs keep clear of it
    if (bar.parentElement && bar.parentElement.id === 'apdeck') root.style.setProperty('--sb-colh', (bar.offsetHeight + 8) + 'px');
  }
  function upd(b, it, onBar) {
    if (!it) return;
    if (it.special) return;
    const el = it.el ? it.el() : null, ok = avail(it);
    b.disabled = !ok; b.classList.toggle('off', !ok);
    // a button this layout does not have at all (A+ only: Lesson menu, Tidy) is left out of the menu
    if (!onBar) { const mi = b.closest('.sb-mi'); if (mi) mi.hidden = !it.special && !it.avail && !el; }
    if (onBar && !ok && b.classList.contains('pinned')) b.hidden = true; else b.hidden = false;
    if (it.gone) { const was = b.dataset.gone; b.hidden = !ok; b.dataset.gone = ok ? '' : '1'; if (was !== b.dataset.gone) fitBar(); }   // Key: only in the PDF view
    b.classList.toggle('on', ok && active(it));
    b.setAttribute('aria-pressed', String(ok && active(it)));
    if (it.tip) { const t = it.tip(); if (b.title !== t) { b.title = t; b.setAttribute('aria-label', t); } }
    if (it.word) { const w = b.querySelector('.sb-w'), nw = it.word(el); if (w && w.textContent !== nw) { w.textContent = nw; const s = b.querySelector('svg'); if (s && it.icw) s.outerHTML = icon(it.icw(el)); } }
    if (it.id !== 'count' && onBar && it.id === 'answer') b.hidden = false;
  }
  function fitBar() {
    if (!bar) return;
    bar.classList.remove('tight', 'tighter', 'tightest', 'tight4');
    const inn = bar.querySelector('.sb-in'); if (!inn) return;
    const cs = getComputedStyle(bar), room = () => bar.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    if (inn.scrollWidth > room()) bar.classList.add('tight');
    if (inn.scrollWidth > room()) bar.classList.add('tighter');
    if (inn.scrollWidth > room()) bar.classList.add('tightest');
    if (inn.scrollWidth > room()) bar.classList.add('tight4');   // still too wide (pins on a 1366 px classic bar): the pens show icons only
  }
  addEventListener('resize', () => { fitBar(); if (menu && !menu.hidden) placeMenu(); later(); });

  // a tab opened by Full screen (?fs=1): one tap anywhere goes full screen (browsers need a tap for it)
  function fsPrompt() {
    if (!/[?&]fs=1\b/.test(location.search) || document.fullscreenElement) return;
    const o = document.createElement('button'); o.type = 'button'; o.id = 'sbFsGo';
    o.innerHTML = `${icon('maximize')}<b>Tap to go full screen</b><small>Esc leaves full screen. Close this tab to go back.</small>`;
    const go = () => { o.remove(); const el = document.documentElement; try { (el.requestFullscreen || el.webkitRequestFullscreen).call(el); } catch (e) { } };
    o.onclick = go; document.body.appendChild(o);
  }

  /* ---------------------------------------------------------------- start once the player (and A+) is ready */
  let tries = 0;
  (function wait() {
    const p = window.AwsajPlayer, apWanted = root.classList.contains('aplus');
    const ready = p && p.nav && window.AwsajIcons && (!apWanted || (window.AwsajAplus && window.AwsajAplus.ready) || tries > 120);
    if (!ready && tries++ < 200) return setTimeout(wait, 50);
    B.ready = true; build(); fsPrompt();
    const mo = new MutationObserver(later);
    ['#bar', '#apbar', '#aphdr', '#count', '#apPos'].forEach(s => { const el = $(s); if (el) mo.observe(el, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['class', 'hidden', 'style', 'aria-pressed'] }); });
    new MutationObserver(later).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    const dk = $('#apdeck'); if (dk) new MutationObserver(later).observe(dk, { attributes: true, attributeFilter: ['class'] });
    setTimeout(fillColors, 1500);
  })();
  Object.assign(B, { railPinList });
  Object.assign(B, { el: id => { const it = byId(id); return it && it.el ? it.el() : null; }, items: () => all().map(i => i.id), pins: () => pins.slice(), open: openMenu, isOpen: () => !!(menu && !menu.hidden), rebuild: () => build(), sync: () => sync(), reset: resetPins, pin: togglePin });
})();
