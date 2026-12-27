/* One corner pair per problem (Tim, 10 Dec, S2, size S): in each problem's bottom-right corner, a small speech-bubble
   Feedback button and a small "+" button (22 px on screen, thin outline, 4 px apart, 3 to 5 px in from the corner).
   The "+" opens a small group of icon buttons: Steps, Answer, Easier, Same (a new version), Harder, Practice page,
   only the ones the problem has (Feedback is the bubble, not in the group). A problem with nothing else, and a slide
   or page with no single problem (title, Learn ...), shows the bubble alone. A tap outside (or Esc) closes the group.
   (Before: one 46 px "Options" button in the problem's top-right corner, Tim 5 Dec.) The same component everywhere: lesson slides (Warm-up, Check, I Do, We Do,
   You Do, Exit, Extra Practice), the PDF view (sheet), papers (warm-up, homework, exit) in their slides view and their
   PDF view.
   Who fills it: regenbtns.js (Easier, Same, Harder, Practice page), probsteps.js (Steps), warmans.js and paper.js
   (Answer on a warm-up), and this file (Feedback on every problem that has a menu, and on every problem of the PDF view).
   Where it sits (all the placement code is here):
     slide  a one-problem slide: the slide's bottom-right corner; the slide's content keeps clear of its band (--pmh)
     page   a slide with no single problem: the same corner, the bubble alone
     cell   a box on a Warm-up, Check or Exit slide: the box's bottom-right corner; the box's content keeps clear of its
            band at the bottom (--pmh)
     row    a You Do list row: at the row's right end, at its bottom
     sheet  the PDF view: ALWAYS inside the problem's bottom-right corner on its page, part of the page: it grows and
            shrinks with the page's zoom (about 15 px when the whole page shows); smaller where the corner is full
            (cornerOf). A page with no problem (a PDF-only sheet): the bubble in the page's bottom-right corner
   On slides the pair's buttons are SIZE (22) px on screen at any zoom (--pmu: one screen px in the menu's own px), with
   a tap area a little larger (invisible); the group's buttons are 46 px. Never printed.
   More > Problem buttons hides or shows them (localStorage awsajPlayer:regenBtns, as before).
   window.AwsajProbMenu = { get(host, q, kind), add(menu, key, run, opts), has(menu, key), open(menu), close(menu),
     closeAll(), sheet(q), list(), layout(), place(), set(on), on() } */
(function () {
  'use strict';
  if (window.AwsajProbMenu) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  const root = document.documentElement;
  const TOUCH = 46, SIZE = 22, GAP = 4;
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
    'play': '<polygon points="6 3 20 12 6 21 6 3" fill="currentColor"/>',
    'eye': '<path d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0"/><circle cx="12" cy="12" r="3"/>',
    'plus': '<path d="M5 12h14"/><path d="M12 5v14"/>',
    'message-square': '<path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/>'
  };
  const icon = n => { const I = window.AwsajIcons; if (I && I.has && I.has(n)) return I.svg(n, { cls: 'lu' });
    return `<svg class="lu" data-lu="${n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${OWN[n] || ''}</svg>`; };
  const ORDER = ['steps', 'answer', 'easier', 'same', 'harder', 'practice', 'feedback'];
  const BTN = {
    menu: { ic: 'plus', word: 'More', tip: 'More for this problem: Show me, new problems like it' },
    steps: { ic: 'play', word: 'Show me', tip: 'Show me: how to solve this problem, one step at a time' },
    answer: { ic: 'eye', word: 'Answer', tip: 'Show the answer to this problem' },
    easier: { ic: 'chevrons-down', word: 'Easier', tip: 'Easier: a new problem like this one, a step easier' },
    same: { ic: 'refresh-cw', word: 'Same', tip: 'Same: a new version of this problem (new numbers, same kind)' },
    harder: { ic: 'chevrons-up', word: 'Harder', tip: 'Harder: a new problem like this one, a step harder' },
    practice: { ic: 'file-plus', word: 'Practice', tip: 'Practice page: 8 problems like this one, easy to hard, with a key, to print' },
    feedback: { ic: 'message-square', word: 'Feedback', tip: 'Feedback on this problem' }
  };
  const btnHTML = (k, cls, tip, word, role) => `<button type="button" class="pm-x pm-${k}${cls ? ' ' + cls : ''}"${k === 'menu' ? ' aria-haspopup="true" aria-expanded="false"' : ` data-pm="${k}"${role === false ? '' : ' role="menuitem"'}`} title="${esc(tip || BTN[k].tip)}" aria-label="${esc(tip || BTN[k].tip)}">${icon(BTN[k].ic)}<span class="pm-w">${esc(word || BTN[k].word)}</span></button>`;
  const M = window.AwsajProbMenu = { ready: false, BTN, ORDER, icon, TOUCH, SIZE, btnHTML };
  let P = null, on = lsGet(LSK) !== 'off';
  const menus = new Set(), sheetMenus = new Map();

  /* ---------------------------------------------------------------- the component */
  function make(q, kind, host) {
    const el = document.createElement('div');
    el.className = 'pm pm-' + kind; el.dataset.q = q; el.setAttribute('role', 'group');
    // the pair: [bubble: Feedback] [+: the group]
    el.innerHTML = btnHTML('feedback', 'pm-s pm-fb', null, null, false) + btnHTML('menu', 'pm-s pm-b') + '<div class="pm-g" role="menu"></div>';
    el.classList.add('pm-fbonly');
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
      el.style.top = '';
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
  // the "+" button's name says what is in the group
  function label(el) {
    const gone = root.classList.contains('g3-showme');      // Show me is in the Guide's Must say then, and hidden here (probmenu.css)
    const ks = [...el.querySelectorAll(':scope > .pm-g > [data-pm]')].filter(x => x.dataset.pm !== 'feedback' && !(gone && x.dataset.pm === 'steps')).map(x => BTN[x.dataset.pm].word);
    const b = el.querySelector(':scope > .pm-b'), t = 'More for this problem: ' + (ks.length ? ks.join(', ') : 'nothing yet');
    b.title = t; b.setAttribute('aria-label', t);
    el.classList.toggle('pm-fbonly', ![...el.querySelectorAll(':scope > .pm-g > [data-pm]')].some(x => x.dataset.pm !== 'feedback'));          // nothing but Feedback: the bubble alone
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
    if (!el.querySelector(':scope > .pm-g > [data-pm]:not([data-pm="feedback"])')) return;
    el.classList.add('open'); el.querySelector(':scope > .pm-b').setAttribute('aria-expanded', 'true');
    placeGroup(el);
    const f = el.querySelector(':scope > .pm-g > [data-pm]:not([data-pm="feedback"])'); if (f && el._kbd) { try { f.focus({ preventScroll: true }); } catch (e) { } }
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
  // the group: above the pair, toward the inside of the screen; else to its left, else below
  // (inside what is seen: the slide, or the PDF view's pages, and the window)
  const AT = ['pm-at-u', 'pm-at-ul', 'pm-at-l', 'pm-at-d', 'pm-at-dl', 'pm-at-r'];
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

  /* ---------------------------------------------------------------- size: the pair's buttons SIZE px on screen at any scale */
  function size(el) {
    const r = el.querySelector(':scope > .pm-fb').getBoundingClientRect(); if (!r.width) return false;
    const u0 = +getComputedStyle(el).getPropertyValue('--pmu') || 1, u = Math.max(0.15, Math.min(8, u0 * SIZE / r.width));
    if (Math.abs(u - u0) / u0 < 0.03) return false;
    el.style.setProperty('--pmu', u.toFixed(4));
    if (el.classList.contains('pm-slide')) document.documentElement.style.setProperty('--pm-slide-u', u.toFixed(4));      // the Class echo strip leaves room for this corner
    return true;
  }
  const scaleOf = e => { const r = e.getBoundingClientRect(); return e.offsetWidth ? r.width / e.offsetWidth : 1; };

  /* ---------------------------------------------------------------- slides: the slide shown now */
  /* Options everywhere (Tim, 6 Dec): every problem gets its corner button with Feedback even when nothing else (Steps,
     Easier ...) fills it, and a slide with no single problem (title, Learn, vocab, I CAN, rule, answer slides) gets one
     slide-level Feedback bubble on the slide, in its bottom-right corner (pm-page). A problem's own menu, made later by regenbtns.js / probsteps.js / warmans.js / paper.js,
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
  // does the content of a slide or box (its words, pictures and answer boxes, not their outer boxes) touch the pair's rect?
  function reaches(host, r) {
    const a = host.querySelector(':scope > .fillarea') || host, R = { l: r.left - 4, t: r.top - 4, r: r.right + 4, b: r.bottom + 4 };
    const hit = q => q.width >= 1 && q.height >= 1 && q.left < R.r && q.right > R.l && q.top < R.b && q.bottom > R.t;
    const tw = document.createTreeWalker(a, NodeFilter.SHOW_TEXT);
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      const e = n.parentElement; if (!n.nodeValue.trim() || !e || e.closest('.pm, svg, template, style, script')) continue;
      const rg = document.createRange(); rg.selectNodeContents(n); if ([...rg.getClientRects()].some(hit)) return true;
    }
    return [...a.querySelectorAll('img, svg, canvas, .jbox, .sbox, td, th')].some(e => !e.closest('.pm') && !(e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg')) && hit(e.getBoundingClientRect()));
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
      if (el.style.top) el.style.top = '';
      if ((el._kind === 'slide' || el._kind === 'page' || el._kind === 'cell') && host) {
        // the slide's or the box's content keeps clear of the pair's band at its bottom (--pmh, in the host's own px)
        const k = scaleOf(host), hr = host.getBoundingClientRect(), r = el.getBoundingClientRect();
        if (!k || !r.width) return;
        // only when the content reaches the pair: the band is kept from then on (a slide or box whose content leaves the
        // corner free keeps its full height, so a wide picture under the words is not made smaller; slide_fit3 bags)
        if (host.dataset.pmband !== '1' && reaches(host, r)) host.dataset.pmband = '1';
        const h = host.dataset.pmband === '1' ? Math.round((hr.bottom - r.top) / k + 4) : 0, v = host.style.getPropertyValue('--pmh');
        if (!v || Math.abs(h - (parseFloat(v) || 0)) > 2) { host.style.setProperty('--pmh', h + 'px'); changed = true; }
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
  const touches = (a, list, m) => list.some(r => a.left < r.right + m && a.right > r.left - m && a.top < r.bottom + m && a.bottom > r.top - m);
  /* the PDF view (Tim, 10 Dec, S2): the pair is part of the page. It is ALWAYS inside the problem's bottom-right corner
     and grows and shrinks with the page: PAGE of the page's width (about 15 px when the whole page shows, tappable when
     the teacher zooms in on a problem). It keeps a gap from the problem's words, picture and answer boxes; where the
     corner is full it gets smaller (down to half), never out of the problem. (r, b): the problem's right and bottom,
     in fractions of the page; list: the problem's content on screen (null: a PDF page, whose picture is read instead) */
  const PAGE = 0.038, SHRINK = [1, 0.85, 0.7, 0.55, 0.45];
  // a PDF page (a picture): is anything drawn (darker than near-white) in this screen rect?
  function inked(pg, a) {
    const cv = pg.querySelector(':scope > canvas:not(.sink)'); if (!cv || !cv.width) return false;
    const c = cv.getBoundingClientRect(); if (!c.width) return false;
    const kx = cv.width / c.width, ky = cv.height / c.height;
    const x = Math.max(0, Math.floor((a.left - c.left) * kx)), y = Math.max(0, Math.floor((a.top - c.top) * ky));
    const w = Math.min(cv.width - x, Math.ceil((a.right - a.left) * kx)), h = Math.min(cv.height - y, Math.ceil((a.bottom - a.top) * ky));
    if (w < 1 || h < 1) return false;
    let d; try { d = cv.getContext('2d', { willReadFrequently: true }).getImageData(x, y, w, h).data; } catch (e) { return false; }
    let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 40 && d[i] + d[i + 1] + d[i + 2] < 600) n++;
    return n > 2;
  }
  function cornerOf(el, pg, r, b, list) {
    const W = pg.offsetWidth, H = pg.offsetHeight; if (!W) return;
    el.classList.add('pm-pg'); el.style.left = '';
    const put = f => { const u = PAGE * W * f / SIZE; el.style.setProperty('--pmu', u.toFixed(4));
      el.style.right = ((1 - r) * W + 4 * u).toFixed(1) + 'px'; el.style.top = (b * H - 4 * u - SIZE * u).toFixed(1) + 'px'; return u; };
    for (const f of SHRINK) {
      put(f);
      if (list && !list.length) return;
      const bs = [...el.querySelectorAll(':scope > .pm-s')].filter(x => x.offsetWidth).map(x => x.getBoundingClientRect()); if (!bs.length) return;
      const a = { left: Math.min(...bs.map(q => q.left)), right: Math.max(...bs.map(q => q.right)), top: Math.min(...bs.map(q => q.top)), bottom: Math.max(...bs.map(q => q.bottom)) };
      const m = 0.3 * (a.bottom - a.top);                          // a gap of about a third of a button
      if (list ? !touches(a, list, m) : !inked(pg, { left: a.left - m, top: a.top - m, right: a.right, bottom: a.bottom })) return;
    }
  }
  function place() {
    if (!P || !P.nav || P.nav.mode() !== 'sheet' || !P.sheetPages || !on) return;
    const pages = P.sheetPages(), map = P.sheetMap || [], seen = new Set();
    map.forEach(e => {
      if (seen.has(e.q) || !pages[e.p] || !pages[e.p].el) return;
      seen.add(e.q);
      const el = sheet(e.q); el._page = e.p;
      if (el.classList.contains('open')) return;
      const pg = pages[e.p].el;
      // placing it again would take the focus from a button in it (e.g. Steps after Close)
      const fo = el.contains(document.activeElement) ? document.activeElement : null;
      if (el.parentElement !== pg) pg.appendChild(el);
      cornerOf(el, pg, e.r, e.b, contentOf(pg, e.q));
      if (fo && document.activeElement !== fo) { try { fo.focus({ preventScroll: true }); } catch (x) { } }
    });
    // a page with no problem on it (a PDF-only sheet, an assessment's PDF, a cover page): the Feedback bubble in the
    // page's bottom-right corner
    pages.forEach((pg, i) => {
      if (!pg || !pg.el || map.some(e => e.p === i)) return;
      let el = sheetMenus.get('page-' + i);
      if (!el) { el = make('page-' + i, 'sheet', null); el._auto = 'page'; el.classList.add('pm-auto'); sheetMenus.set('page-' + i, el); feedbackOn(el); }
      el._page = i;
      if (el.classList.contains('open')) return;
      if (el.parentElement !== pg.el) pg.el.appendChild(el);
      cornerOf(el, pg.el, 1, 1, null);
    });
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
    const tick = () => { if (!on) return; if (P.nav.mode() === 'sheet') place(); else layout(); };
    const mo = new MutationObserver(() => { closeAll(); setTimeout(tick, 30); });      // a new slide, the sheet view: place again
    (P.slides || []).forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    new MutationObserver(() => setTimeout(tick, 30)).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    // the Guide's Show me comes and goes: the "+" says what is in its group now
    let sm = root.classList.contains('g3-showme');
    new MutationObserver(() => { const v = root.classList.contains('g3-showme'); if (v !== sm) { sm = v; menus.forEach(m => { if (m.isConnected) label(m); }); } }).observe(root, { attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', () => { closeAll(); setTimeout(tick, 120); });
    const sh = document.getElementById('sheet'); if (sh) sh.addEventListener('scroll', () => closeAll(), { passive: true });
    setInterval(tick, 700);
    tick();
    const addBar = () => { if (!window.AwsajBar || M._bar) return; M._bar = true;
      window.AwsajBar.add({ id: 'regen', g: 'Lesson', label: 'Problem buttons', ic: 'rotate-cw', title: 'The corner buttons on each problem (Feedback, and + for Steps, Easier, Same, Harder, Practice page): show or hide', run: () => set(!on), active: () => on, avail: () => true }); };
    if (window.AwsajBar) addBar(); else setTimeout(addBar, 1500);
    M.ready = true;
    try { window.dispatchEvent(new Event('probmenu:ready')); } catch (e) { }
  })();
})();
