/* One corner button per problem (Tim, 5 Dec, night, "One corner button per problem").
   Each problem gets ONE small square button in its corner. Touching it opens a small group of small square icon
   buttons: Steps, Answer, Easier, Same (a new version), Harder, Practice page, Feedback, only the ones the problem has.
   A tap outside (or Esc) closes the group. The same component everywhere: lesson slides (Warm-up, Check, I Do, We Do,
   You Do, Exit, Extra Practice), the PDF view (sheet), papers (warm-up, homework, exit) in their slides view and their
   PDF view.
   Who fills it: regenbtns.js (Easier, Same, Harder, Practice page), probsteps.js (Steps), warmans.js and paper.js
   (Answer on a warm-up), and this file (Feedback on every problem that has a menu, and on every problem of the PDF view).
   Where it sits (all the placement code is here):
     slide  a one-problem slide: under the title bar (and the "I can" line), at the right; the problem keeps clear of it
            (player.js btnCol)
     cell   a box on a Warm-up, Check or Exit slide: the box's top-right corner; the box's content keeps clear of it
     row    a You Do list row: at the row's right end
     sheet  the PDF view: the problem's top-right corner on its page; where that touches the problem's words, picture
            or answer boxes, beside the page at the problem's top, named for the problem ("Check C")
   Every button is at least 44 x 44 px on screen at any zoom (--pmu: one screen px in the menu's own px). Never printed.
   More > Problem buttons hides or shows them (localStorage awsajPlayer:regenBtns, as before).
   window.AwsajProbMenu = { get(host, q, kind), add(menu, key, run, opts), has(menu, key), open(menu), close(menu),
     closeAll(), sheet(q), list(), layout(), place(), set(on), on() } */
(function () {
  'use strict';
  if (window.AwsajProbMenu) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  const root = document.documentElement;
  const TOUCH = 46;
  const LSK = 'awsajPlayer:regenBtns';
  const lsGet = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const lsSet = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  if (DIR && !document.querySelector('link[href*="probmenu.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'probmenu.css'; document.head.appendChild(l); }

  /* ---------------------------------------------------------------- icons: Lucide (vendor/lucide.js); the ones it lacks, from lucide-static 1.83.0 (ISC) */
  const OWN = {
    'chevrons-down': '<path d="m7 6 5 5 5-5"/><path d="m7 13 5 5 5-5"/>',
    'chevrons-up': '<path d="m17 11-5-5-5 5"/><path d="m17 18-5-5-5 5"/>',
    'refresh-cw': '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
    'file-plus': '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M9 15h6"/><path d="M12 18v-6"/>',
    'layout-grid': '<rect width="7" height="7" x="3" y="3" rx="1"/><rect width="7" height="7" x="14" y="3" rx="1"/><rect width="7" height="7" x="14" y="14" rx="1"/><rect width="7" height="7" x="3" y="14" rx="1"/>',
    'list-ordered': '<path d="M10 12h11"/><path d="M10 18h11"/><path d="M10 6h11"/><path d="M4 10h2"/><path d="M4 6h1v4"/><path d="M6 18H4c0-1 2-2 2-3s-1-1.5-2-1"/>',
    'eye': '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
    'message-square': '<path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/>'
  };
  const icon = n => { const I = window.AwsajIcons; if (I && I.has && I.has(n)) return I.svg(n, { cls: 'lu' });
    return `<svg class="lu" data-lu="${n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${OWN[n] || ''}</svg>`; };
  const ORDER = ['steps', 'answer', 'easier', 'same', 'harder', 'practice', 'feedback'];
  const BTN = {
    menu: { ic: 'layout-grid', word: 'Options', tip: 'This problem: Steps, new problems like it, Feedback' },
    steps: { ic: 'list-ordered', word: 'Steps', tip: 'Steps: show how to solve this problem, one step at a time' },
    answer: { ic: 'eye', word: 'Answer', tip: 'Show the answer to this problem' },
    easier: { ic: 'chevrons-down', word: 'Easier', tip: 'Easier: a new problem like this one, a step easier' },
    same: { ic: 'refresh-cw', word: 'Same', tip: 'Same: a new version of this problem (new numbers, same kind)' },
    harder: { ic: 'chevrons-up', word: 'Harder', tip: 'Harder: a new problem like this one, a step harder' },
    practice: { ic: 'file-plus', word: 'Practice', tip: 'Practice page: 8 problems like this one, easy to hard, with a key, to print' },
    feedback: { ic: 'message-square', word: 'Feedback', tip: 'Feedback on this problem' }
  };
  const btnHTML = (k, cls, tip, word) => `<button type="button" class="pm-x pm-${k}${cls ? ' ' + cls : ''}"${k === 'menu' ? ' aria-haspopup="true" aria-expanded="false"' : ` data-pm="${k}" role="menuitem"`} title="${esc(tip || BTN[k].tip)}" aria-label="${esc(tip || BTN[k].tip)}">${icon(BTN[k].ic)}<span class="pm-w">${esc(word || BTN[k].word)}</span></button>`;
  const M = window.AwsajProbMenu = { ready: false, BTN, ORDER, icon, TOUCH, btnHTML };
  let P = null, on = lsGet(LSK) !== 'off';
  const menus = new Set(), sheetMenus = new Map();

  /* ---------------------------------------------------------------- the component */
  function make(q, kind, host) {
    const el = document.createElement('div');
    el.className = 'pm pm-' + kind; el.dataset.q = q; el.setAttribute('role', 'group');
    el.innerHTML = btnHTML('menu', 'pm-b') + '<div class="pm-g" role="menu"></div>';
    el._run = {}; el._host = host || null; el._kind = kind;
    // a tap here is never a tap on the problem (which opens it big) or on the sheet (which picks a problem)
    ['pointerdown', 'mousedown', 'touchstart', 'pointerup'].forEach(t => el.addEventListener(t, e => e.stopPropagation(), { passive: true }));
    el.addEventListener('click', e => {
      e.stopPropagation(); e.preventDefault();
      const b = e.target.closest('button'); if (!b || !el.contains(b)) return;
      if (b.classList.contains('pm-b')) { if (el.classList.contains('open')) close(el); else open(el); return; }
      const k = b.dataset.pm; if (!k || !el._run[k]) return;
      close(el, true);
      try { el._run[k](b, el); } catch (x) { console.warn('probmenu', k, x); }
    });
    el.addEventListener('keydown', e => { if (e.key === 'Escape' && el.classList.contains('open')) { e.stopPropagation(); e.preventDefault(); close(el); } });
    menus.add(el);
    return el;
  }
  // the menu of a problem (made once): host = the problem's element (a box, a row, a slide)
  function get(host, q, kind) {
    let el = [...host.children].find(x => x.classList && x.classList.contains('pm') && x.dataset.q === q);
    if (el) return el;
    // a corner button this file put there by itself (cover(): Feedback only) becomes the problem's own
    el = [...host.children].find(x => x.classList && x.classList.contains('pm') && x._auto);
    if (el) {
      el._auto = false; el.dataset.q = q; el.classList.remove('pm-auto', 'pm-' + el._kind); el.classList.add('pm-' + kind);
      host.classList.remove('pm-host-' + el._kind); host.classList.add('pm-host', 'pm-host-' + kind); el._kind = kind;
      if (kind !== 'slide') el.style.top = '';
      return el;
    }
    el = make(q, kind, host);
    host.appendChild(el);
    host.classList.add('pm-host', 'pm-host-' + kind);
    feedbackOn(el);
    return el;
  }
  // one item (again: the same key keeps its place, the new action)
  function add(el, k, run, o) {
    if (!el || !BTN[k]) return null;
    o = o || {};
    el._run[k] = run;
    const g = el.querySelector(':scope > .pm-g');
    let b = g.querySelector(`:scope > [data-pm="${k}"]`);
    if (!b) {
      const t = document.createElement('div'); t.innerHTML = btnHTML(k, 'pm-i' + (o.cls ? ' ' + o.cls : ''), o.tip, o.word); b = t.firstChild;
      const after = [...g.children].find(x => ORDER.indexOf(x.dataset.pm) > ORDER.indexOf(k));
      g.insertBefore(b, after || null);
    }
    if (o.data) Object.keys(o.data).forEach(d => { b.dataset[d] = o.data[d]; });
    el.dataset.items = [...g.children].map(x => x.dataset.pm).join(' ');
    label(el);
    return b;
  }
  const has = (el, k) => !!(el && el._run && el._run[k]);
  function remove(el, k) { if (!el) return; delete el._run[k]; const b = el.querySelector(`:scope > .pm-g > [data-pm="${k}"]`); if (b) b.remove(); el.dataset.items = [...el.querySelectorAll(':scope > .pm-g > [data-pm]')].map(x => x.dataset.pm).join(' '); label(el); }
  // the corner button's name says what is in the group
  function label(el) {
    const ks = [...el.querySelectorAll(':scope > .pm-g > [data-pm]')].map(x => BTN[x.dataset.pm].word);
    const b = el.querySelector(':scope > .pm-b'), t = 'This problem: ' + (ks.length ? ks.join(', ') : 'nothing yet');
    b.title = t; b.setAttribute('aria-label', t);
  }
  // Feedback on the problem (the player's feedback dialog, about this problem)
  function feedbackOn(el) {
    add(el, 'feedback', () => {
      const pp = P || window.AwsajPlayer; if (!pp || !pp.feedback) return;
      if (el._auto === 'page') { try { pp.feedback({ type: 'slide' }); } catch (e) { } return; }      // a slide (or page) with no single problem
      if (el._auto && el._prob) { try { pp.feedback({ type: 'problem', problem: el._prob }); } catch (e) { } return; }
      let pr = null; try { pr = pp.probOf ? pp.probOf(el.dataset.q) : null; } catch (e) { }
      const GP = (window.LESSON || {}).guideProblems || {}, g = GP[el.dataset.q] || {};
      pr = pr || { key: el.dataset.q, label: g.label || el.dataset.q, text: String(g.intro || '').replace(/<[^>]+>/g, '').slice(0, 240) };
      if (el._page != null) pr.page = el._page + 1;
      try { pp.feedback({ type: 'problem', problem: pr }); } catch (e) { }
    });
  }

  /* ---------------------------------------------------------------- open and close */
  function open(el) {
    closeAll(el);
    if (!el.querySelector(':scope > .pm-g > [data-pm]')) return;
    el.classList.add('open'); el.querySelector(':scope > .pm-b').setAttribute('aria-expanded', 'true');
    placeGroup(el);
    const f = el.querySelector(':scope > .pm-g > [data-pm]'); if (f && el._kbd) { try { f.focus({ preventScroll: true }); } catch (e) { } }
  }
  function close(el, quiet) {
    if (!el.classList.contains('open')) return;
    el.classList.remove('open'); el.querySelector(':scope > .pm-b').setAttribute('aria-expanded', 'false');
    if (!quiet && el.contains(document.activeElement)) { try { el.querySelector(':scope > .pm-b').focus({ preventScroll: true }); } catch (e) { } }
  }
  function closeAll(except) { document.querySelectorAll('.pm.open').forEach(x => { if (x !== except) close(x, true); }); }
  document.addEventListener('pointerdown', e => { if (!e.target.closest || !e.target.closest('.pm.open')) closeAll(); }, true);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && document.querySelector('.pm.open')) { closeAll(); e.stopPropagation(); } }, true);
  document.addEventListener('keydown', e => { const el = e.target.closest && e.target.closest('.pm'); if (el) el._kbd = e.key === 'Enter' || e.key === ' '; }, true);
  // the group: beside the corner button, toward the inside of the screen; a row to the left, else below, else above
  // (inside what is seen: the slide, or the PDF view's pages, and the window)
  const AT = ['pm-at-l', 'pm-at-d', 'pm-at-dl', 'pm-at-u', 'pm-at-ul', 'pm-at-r'];
  function placeGroup(el) {
    const g = el.querySelector(':scope > .pm-g');
    const box = { l: 2, t: 2, r: innerWidth - 2, b: innerHeight - 2 };
    for (let a = el.parentElement; a && a !== document.documentElement; a = a.parentElement) {     // every box that clips it
      if (getComputedStyle(a).overflow === 'visible') continue;
      const c = a.getBoundingClientRect();
      box.l = Math.max(box.l, c.left + 2); box.t = Math.max(box.t, c.top + 2); box.r = Math.min(box.r, c.right - 2); box.b = Math.min(box.b, c.bottom - 2);
    }
    const seen = r => Math.max(0, Math.min(r.right, box.r) - Math.max(r.left, box.l)) * Math.max(0, Math.min(r.bottom, box.b) - Math.max(r.top, box.t));
    let best = null, most = -1;
    for (const a of AT) {
      AT.forEach(x => el.classList.toggle(x, x === a));
      const r = g.getBoundingClientRect(), s = seen(r);
      if (s >= r.width * r.height - 1) { best = a; break; }
      if (s > most) { most = s; best = a; }
    }
    AT.forEach(x => el.classList.toggle(x, x === best));
  }

  /* ---------------------------------------------------------------- size: 46 px on screen at any scale */
  function size(el) {
    const r = el.querySelector(':scope > .pm-b').getBoundingClientRect(); if (!r.width) return false;
    const u0 = +getComputedStyle(el).getPropertyValue('--pmu') || 1, u = Math.max(0.3, Math.min(8, u0 * TOUCH / r.width));
    if (Math.abs(u - u0) / u0 < 0.03) return false;
    el.style.setProperty('--pmu', u.toFixed(4)); return true;
  }
  const scaleOf = e => { const r = e.getBoundingClientRect(); return e.offsetWidth ? r.width / e.offsetWidth : 1; };

  /* ---------------------------------------------------------------- slides: the slide shown now */
  function slideTop(sec) {
    const v = parseFloat(sec.style.getPropertyValue('--st-top'));
    if (v && root.classList.contains('stems') && sec.classList.contains('st')) return v;
    const b = sec.querySelector(':scope > .bar'); return b ? b.offsetTop + b.offsetHeight + 14 : 40;
  }
  /* Options everywhere (Tim, 6 Dec): every problem gets its corner button with Feedback even when nothing else (Steps,
     Easier ...) fills it, and a slide with no single problem (title, Learn, vocab, I CAN, rule, answer slides) gets one
     slide-level corner button with Feedback on the slide, in its bottom-right corner (pm-page: the slide's content does
     not make room for it). A problem's own menu, made later by regenbtns.js / probsteps.js / warmans.js / paper.js,
     takes this one over (get()). lessons/_kit/handoff/team/tests/options_scan.js checks it. */
  const PROBS = '.w4grid > .wcell, .cgrid > .ccell, .egrid > .ecell, .ylist > li';
  const txt = e => String(e.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 240);
  function cover(sec, i) {
    if (!sec) return false;
    const bar = (sec.querySelector(':scope > .bar') || {}).textContent || '', ans = !!sec.querySelector('.aval, .ylist.ans') || /answers/i.test(bar);
    let made = false;
    const auto = (host, q, kind, how, prob) => { if ([...host.children].some(x => x.classList && x.classList.contains('pm'))) return;
      const el = get(host, q, kind); el._auto = how; el._prob = prob || null; el.classList.add('pm-auto'); made = true; };
    const cells = ans ? [] : [...sec.querySelectorAll(PROBS)].filter(x => !x.closest('template, .ylist.ans'));
    const name = sec.dataset.sec || 'Slide';
    cells.forEach((c, k) => auto(c, `auto-${i}-${k}`, c.tagName === 'LI' ? 'row' : 'cell', 'problem', { key: `slide-${i + 1}-${k + 1}`, label: `${name} · problem ${k + 1} (slide ${i + 1})`, text: txt(c) }));
    if (!cells.length) {
      const one = !ans && (sec.querySelector(':scope > .badge.pb') || sec.classList.contains('pp-q') || sec.dataset.sec === 'Question');
      if (one) auto(sec, `auto-${i}`, 'slide', 'problem', { key: sec.dataset.q || `slide-${i + 1}`, label: `${name} (slide ${i + 1})`, text: txt(sec) });
      else if (!sec.querySelector('.pm')) auto(sec, `page-${i}`, 'page', 'page');
    }
    return made;
  }
  let refitT = 0;
  function layout() {
    if (!P || !P.nav || !on || P.nav.mode() !== 'slides') return;
    const sec = P.slides[P.nav.cur()]; if (!sec) return;
    let changed = cover(sec, P.nav.cur());
    sec.querySelectorAll('.pm:not(.pm-sheet)').forEach(el => {
      if (!el.offsetParent) return;
      if (size(el)) changed = true;
      const host = el._host || el.parentElement;
      if (el._kind === 'slide') { const t = slideTop(sec) + 'px'; if (el.style.top !== t) { el.style.top = t; changed = true; } }
      else if (el._kind === 'page' && host) {
        // the slide's content keeps clear of the bottom-right button (--pmh, in the slide's own px)
        const k = scaleOf(host), hr = host.getBoundingClientRect(), r = el.getBoundingClientRect();
        if (!k || !r.width) return;
        const h = Math.round((hr.bottom - r.top) / k + 6), h0 = parseFloat(host.style.getPropertyValue('--pmh')) || 0;
        if (Math.abs(h - h0) > 2) { host.style.setProperty('--pmh', h + 'px'); changed = true; }
      }
      else if (el._kind === 'cell' && host) {
        // the box's content keeps clear of the corner button (--pmw, in the box's own px)
        const k = scaleOf(host), hr = host.getBoundingClientRect(), r = el.getBoundingClientRect();
        if (!k || !r.width) return;
        const w = Math.round((hr.right - r.left) / k + 6), w0 = parseFloat(host.style.getPropertyValue('--pmw')) || 0;
        if (Math.abs(w - w0) > 2) { host.style.setProperty('--pmw', w + 'px'); changed = true; }
      }
    });
    if (sec.dataset.fillcol !== undefined && P.btnCol && !sec.querySelector('.wcell, .cgrid > .ccell, .egrid > .ecell')) {
      const x = P.btnCol(sec), x0 = +sec.dataset.fillcol || 0; if (Math.abs(x - x0) > 2) changed = true; }
    if (changed) { clearTimeout(refitT); refitT = setTimeout(() => { try { P.refit(); } catch (e) { } }, 60); }
  }

  /* ---------------------------------------------------------------- the PDF view (sheet) */
  // the sheet menu of a problem (made once; placed by place())
  function sheet(q) {
    let el = sheetMenus.get(q);
    if (!el) { el = make(q, 'sheet', null); sheetMenus.set(q, el); feedbackOn(el); }
    return el;
  }
  const CONTENT = 'img, svg, canvas, .box, .sbox, .jbox, .kd, td, th, .sfrac, input, .pp-box, .pp-fbox';
  function contentOf(pg, q) {
    const f = pg.querySelector('iframe.hframe'), d = f && f.contentDocument; if (!d) return null;
    const host = [...d.querySelectorAll('[data-q]')].find(x => x.dataset.q === q); if (!host) return null;
    const fr = f.getBoundingClientRect(), k = fr.width / (f.offsetWidth || fr.width), out = [];
    const add = r => { if (r.width > 1 && r.height > 1) out.push({ left: fr.left + r.left * k, right: fr.left + r.right * k, top: fr.top + r.top * k, bottom: fr.top + r.bottom * k }); };
    const tw = d.createTreeWalker(host, NodeFilter.SHOW_TEXT);
    for (let n = tw.nextNode(); n; n = tw.nextNode()) { if (!n.nodeValue.trim() || !n.parentElement || n.parentElement.closest('svg, style, script')) continue;
      if (getComputedStyle(n.parentElement).visibility === 'hidden') continue;
      const rg = d.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].forEach(add); }
    host.querySelectorAll(CONTENT).forEach(x => { if (x.tagName.toLowerCase() === 'svg' && x.parentElement.closest('svg')) return; add(x.getBoundingClientRect()); });
    return out;
  }
  const touches = (a, list) => list.some(r => a.left < r.right + 2 && a.right > r.left - 2 && a.top < r.bottom + 2 && a.bottom > r.top - 2);
  const GPl = q => String((((window.LESSON || {}).guideProblems || {})[q] || {}).label || '');
  const shortLabel = q => GPl(q).replace(/\s*★+$/, '').replace(/^Extra Practice/, 'Extra').replace(/^Warm-up/, 'Warm').replace(/^.*· /, '').replace(/^Question /, 'Q ') || 'Options';
  function nameMenu(el, out) { const w = el.querySelector(':scope > .pm-b .pm-w'), t = out ? shortLabel(el.dataset.q) : BTN.menu.word; if (w && w.textContent !== t) w.textContent = t; }
  function place() {
    if (!P || !P.nav || P.nav.mode() !== 'sheet' || !P.sheetPages || !on) return;
    const pages = P.sheetPages(), map = P.sheetMap || [], seen = new Set(), outs = [];
    map.forEach(e => {
      if (seen.has(e.q) || !pages[e.p] || !pages[e.p].el) return;
      seen.add(e.q);
      const el = sheet(e.q); el._page = e.p;
      if (el.classList.contains('open')) return;
      const pg = pages[e.p].el, top = e.t * pg.offsetHeight + 4;
      // placing it again would take the focus from a button in it (e.g. Steps after Close)
      const fo = el.contains(document.activeElement) ? document.activeElement : null;
      if (el.parentElement !== pg) pg.appendChild(el);
      nameMenu(el, false);
      el.classList.remove('pm-out'); el.style.left = ''; el.style.top = top + 'px'; el.style.right = `calc(${((1 - e.r) * 100).toFixed(3)}% + 4px)`;
      size(el);
      const list = contentOf(pg, e.q);
      if (list && touches(el.querySelector(':scope > .pm-b').getBoundingClientRect(), list)) {
        const box = document.getElementById('sheet').getBoundingClientRect(), pr = pg.getBoundingClientRect(), u = +el.style.getPropertyValue('--pmu') || 1;
        if (box.right - pr.right >= TOUCH + 16 && pr.right > box.left) {
          // beside the page: in the page's own container (the page clips what sticks out of it)
          if (el.parentElement !== pg.parentElement) pg.parentElement.appendChild(el);
          el.classList.add('pm-out'); nameMenu(el, true); el.style.right = ''; el.style.left = (pg.offsetLeft + pg.offsetWidth + 8 * u) + 'px'; el._top = pg.offsetTop + top;
          outs.push(el);
        }
      }
      if (fo && document.activeElement !== fo) { try { fo.focus({ preventScroll: true }); } catch (x) { } }
    });
    // a page with no problem on it (a PDF-only sheet, an assessment's PDF, a cover page): Feedback on the page, in its
    // top-right corner (Options everywhere, Tim 6 Dec)
    pages.forEach((pg, i) => {
      if (!pg || !pg.el || map.some(e => e.p === i)) return;
      let el = sheetMenus.get('page-' + i);
      if (!el) { el = make('page-' + i, 'sheet', null); el._auto = 'page'; el.classList.add('pm-auto'); sheetMenus.set('page-' + i, el); feedbackOn(el); }
      el._page = i;
      if (el.classList.contains('open')) return;
      if (el.parentElement !== pg.el) pg.el.appendChild(el);
      el.classList.remove('pm-out'); el.style.left = ''; el.style.top = '4px'; el.style.right = '4px';
      size(el);
    });
    // beside the page: in the order of their problems, never on top of each other
    outs.sort((a, b) => a._top - b._top); let y = -1e9;
    outs.forEach(el => { const t = Math.max(el._top, y); el.style.top = t + 'px'; y = t + el.offsetHeight + 6; });
  }

  /* ---------------------------------------------------------------- on / off (More > Problem buttons) */
  function set(v) {
    on = !!v; lsSet(LSK, on ? 'on' : 'off'); root.classList.toggle('rg-off', !on);
    if (!on) closeAll();
    if (on) { layout(); place(); }
    try { P.refit(); } catch (e) { }
    window.dispatchEvent(new Event('resize'));          // the PDF view's pages: their width with or without the gutter
    try { P.nav.toast(on ? 'Problem buttons are on.' : 'Problem buttons are off.'); } catch (e) { }
  }
  Object.assign(M, { get, add, has, remove, open, close, closeAll, sheet, size, layout, place, set, on: () => on,
    list: () => [...menus].filter(x => x.isConnected).map(x => ({ q: x.dataset.q, kind: x._kind, items: (x.dataset.items || '').split(' ').filter(Boolean) })),
    menuOf: b => b && b.closest ? b.closest('.pm') : null,
    corner: el => el && el.querySelector(':scope > .pm-b') });

  /* ---------------------------------------------------------------- start */
  root.classList.toggle('rg-off', !on);
  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav && P.slides) && tries++ < 300) return setTimeout(wait, 50);
    if (!P || !P.nav) return;
    document.body.classList.add('pm-gutter');          // the classic PDF view: room beside the pages for a button that cannot sit on its problem
    const tick = () => { if (!on) return; if (P.nav.mode() === 'sheet') place(); else layout(); };
    const mo = new MutationObserver(() => { closeAll(); setTimeout(tick, 30); });      // a new slide, the sheet view: place again
    (P.slides || []).forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    new MutationObserver(() => setTimeout(tick, 30)).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', () => { closeAll(); setTimeout(tick, 120); });
    const sh = document.getElementById('sheet'); if (sh) sh.addEventListener('scroll', () => closeAll(), { passive: true });
    setInterval(tick, 700);
    tick();
    const addBar = () => { if (!window.AwsajBar || M._bar) return; M._bar = true;
      window.AwsajBar.add({ id: 'regen', g: 'Lesson', label: 'Problem buttons', ic: 'rotate-cw', title: 'The corner button on each problem (Steps, Easier, Same, Harder, Practice page, Feedback): show or hide', run: () => set(!on), active: () => on, avail: () => true }); };
    if (window.AwsajBar) addBar(); else setTimeout(addBar, 1500);
    M.ready = true;
    try { window.dispatchEvent(new Event('probmenu:ready')); } catch (e) { }
  })();
})();
