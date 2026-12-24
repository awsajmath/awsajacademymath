/* Assessments open inside Elementary Math, in the same tab (Tim, 20 Dec, mockup 21b Option A "Stays on this page").
   Loaded by assess.js on every page that shows assessments (Home, the grade pages, Assessments, My Teaching, the strand pages).
   One click handler for the whole site: a plain click on any assessment link (a paper or key PDF under lessons/tests/, or its
   "On the board" / "Key on the board" slides, lessons/paper/?pdf=...) or an assessment Print button opens the viewer
   (lessons/tests/view.html) in this tab instead of a new tab. Middle-click, Ctrl / Cmd / Shift-click still open the link as a
   normal link (a new tab). Before it leaves, it notes the page, the scroll and the row (localStorage awsajReturn, the same note
   the lessons use, so index.html puts the row back where it was); the viewer's Back comes back here and the row is ringed in gold. */
(function () {
  'use strict';
  if (window.AwsajAssessOpen) return;
  const ME = (document.currentScript && document.currentScript.src) || [...document.scripts].map(s => s.src).find(s => /tests\/assess(-open)?\.js/.test(s)) || location.href;
  const ROOT = new URL('../../', ME).href, VIEW = new URL('view.html', ME).href;
  const RET = 'awsajViewRet';
  // a site-relative assessment PDF for a URL, or '' (skills tracker sheets are not assessments)
  function pdfOf(u) {
    if (!u || u.origin !== location.origin || u.href.indexOf(ROOT) !== 0) return '';
    const p = decodeURIComponent(u.pathname).slice(new URL(ROOT).pathname.length);
    return /^lessons\/tests\/.+\.pdf$/i.test(p) && !/\/skills-tracker\//.test(p) ? p : '';
  }
  // {paper, key, mode} for a link, or null
  function what(href) {
    let u; try { u = new URL(href, location.href); } catch (e) { return null; }
    let p = pdfOf(u), mode = 'paper';
    if (!p && /\/lessons\/paper\/(index\.html)?$/.test(u.pathname) && u.searchParams.get('pdf')) {
      try { p = pdfOf(new URL(u.searchParams.get('pdf'), ROOT)); } catch (e) { p = ''; }
      mode = 'board';
    }
    if (!p) return null;
    const isKey = /-key\.pdf$/i.test(p), paper = isKey ? p.replace(/-key\.pdf$/i, '.pdf') : p;
    return { paper, key: paper.replace(/\.pdf$/i, '-key.pdf'), mode: isKey ? (mode === 'board' ? 'keyboard' : 'key') : mode };
  }
  const ROWS = '.al-row,.ll-tr,.ll-ls,[data-mt-row],.mt-up,.mt-pop,.as-step,.as-spanel,.hm-test,[data-strand-assessment],li,tr';
  const rowOf = el => (el.closest('.ab3') || el).parentElement.closest(ROWS) || el.closest('.ab3') || el;
  const clean = t => String(t || '').replace(/\s+/g, ' ').trim();
  // the assessment's name, read from its row (the title, without the name chip and its tip, and without the Required or Suggested tag)
  function nameOf(el, row) {
    const c = row.cloneNode(true);
    c.querySelectorAll('.an-chip,.an-tip,.ab3,.as-btns,.ll-lb,button,a,svg,small,.al-rs,.al-wk,.aw-tagw,.aw-rq').forEach(x => x.remove());
    const t = c.querySelector('.al-rt,h3,h4,b,strong,.mt-an,.as-what');
    let n = clean((t || c).textContent).slice(0, 90);
    const f = el.closest('.ab3') && el.closest('.ab3').querySelector('.ab3-f[aria-pressed="true"]');
    if (f && n.indexOf(f.textContent) < 0) n += ' · ' + clean(f.textContent);
    else if (!f && el.matches('a.as-b') && !/^(open|paper|key|slides|key slides|print)$/i.test(clean(el.textContent)) && n.indexOf(clean(el.textContent)) < 0) n = n ? n + ' · ' + clean(el.textContent) : clean(el.textContent);
    return n;
  }
  // where the teacher is: "Back to <this>"
  function fromLabel(el) {
    const d = el.closest('[data-av-from]'); if (d) return d.dataset.avFrom;
    const cr = [...document.querySelectorAll('.ma-crumbs li')].map(li => clean(li.textContent)).filter(Boolean);
    if (cr.length > 1) return cr.slice(1).join(' \u00b7 ');
    const h1 = document.querySelector('.ip-hero h1, .sp-poster h1, main h1, h1');
    if (h1 && clean(h1.textContent) && !/^awsaj/i.test(clean(h1.textContent))) return clean(h1.textContent).slice(0, 60);
    return /\/index\.html$|\/$/.test(location.pathname) && location.pathname.replace(/index\.html$/, '') === new URL(ROOT).pathname ? 'Home' : 'the website';
  }
  function viewUrl(w, el, print) {
    const row = rowOf(el), q = new URLSearchParams();
    q.set('paper', w.paper); q.set('mode', w.mode);
    const n = nameOf(el, row); if (n) q.set('name', n);
    q.set('from', fromLabel(el)); q.set('back', location.href);
    if (print) q.set('print', '1');
    const A = window.AwsajAssess;
    if (A && A.slidesHref) { if (A.slidesHref(w.paper)) q.set('b', '1'); if (A.slidesHref(w.key)) q.set('kb', '1'); }
    new URLSearchParams(location.search).forEach((v, k) => { if (k === 'layout' || k === 'bar') q.set(k, v); });   // headless checks
    return VIEW + '?' + q.toString();
  }
  // note where the teacher is, as the lessons do (index.html puts this row back on Back), and the row to ring
  function note(el, w) {
    const row = rowOf(el), r = row.getBoundingClientRect(), now = Date.now();
    const txt = clean(row.textContent).slice(0, 80);
    try { localStorage.setItem('awsajReturn', JSON.stringify({ href: location.href, y: window.scrollY, t: now, row: { cls: typeof row.className === 'string' ? row.className.split(' ')[0] : '', tag: row.tagName, text: txt, top: Math.round(r.top) } })); } catch (x) { }
    try { sessionStorage.setItem(RET, JSON.stringify({ href: location.href, y: window.scrollY, t: now, paper: w.paper, top: Math.round(r.top) })); } catch (x) { }
    try { if (window.__maAssessView) sessionStorage.setItem('awsajAssessView', JSON.stringify(window.__maAssessView)); else sessionStorage.removeItem('awsajAssessView'); } catch (x) { }   // index.html: the Assessments page's grade or strand
  }
  function go(el, w, print) { const u = viewUrl(w, el, print); note(el, w); location.href = u; }

  document.addEventListener('click', e => {
    if (e.defaultPrevented || e.button !== 0) return;
    const t = e.target.closest && e.target.closest('a[href],[data-print-pdf]'); if (!t) return;
    if (t.matches('[data-print-pdf]')) {
      const w = what(t.dataset.printPdf); if (!w) return;
      e.preventDefault(); e.stopPropagation(); go(t, Object.assign(w, { mode: w.mode === 'key' ? 'key' : 'paper' }), true); return;
    }
    if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || t.hasAttribute('download')) return;   // a normal link: a new tab, as before
    const w = what(t.getAttribute('href')); if (!w) return;
    e.preventDefault(); go(t, w, false);
  }, true);

  // My Teaching's Print button calls AwsajAssess.printPdf(href) itself: it opens the viewer too
  function wrapPrint() {
    const A = window.AwsajAssess; if (!A || !A.printPdf || A.printPdf.__av) return;
    const old = A.printPdf;
    A.printPdf = function (u) {
      const w = what(u), el = document.activeElement && document.activeElement !== document.body ? document.activeElement : document.body;
      if (w) go(el, Object.assign(w, { mode: 'paper' }), true); else old(u);
    };
    A.printPdf.__av = 1;
  }
  wrapPrint(); setTimeout(wrapPrint, 0);

  /* ---------- back from the viewer: the same row, lit (ringed in gold for a moment); the scroll is kept */
  function ring() {
    let r = null; try { r = JSON.parse(sessionStorage.getItem(RET) || 'null'); } catch (x) { }
    let back = false; try { back = sessionStorage.getItem('awsajViewBack') === '1'; } catch (x) { }
    try { const n = performance.getEntriesByType('navigation')[0]; if (n && n.type === 'back_forward') back = true; } catch (x) { }
    if (!back || !r || Date.now() - (r.t || 0) > 864e5 || r.href.split('#')[0] !== location.href.split('#')[0]) return;
    try { sessionStorage.removeItem(RET); } catch (x) { }
    setTimeout(() => { try { sessionStorage.removeItem('awsajViewBack'); } catch (x) { } }, 8000);   // index.html reads it as its pages mount
    const abs = new URL(r.paper, ROOT).href;
    const find = () => {
      const ab = [...document.querySelectorAll('.ab3[data-ab3-forms]')].find(x => { try { return JSON.parse(x.dataset.ab3Forms).some(f => f[1] && (new URL(f[1], location.href).href === abs || new URL(f[1], ROOT).href === abs)); } catch (e) { return false; } });
      if (ab && ab.getClientRects().length) return rowOf(ab.querySelector('a,span') || ab);
      const a = [...document.querySelectorAll('a[href],[data-print-pdf]')].find(x => { const w = what(x.getAttribute('href') || x.dataset.printPdf); return w && w.paper === r.paper && x.getClientRects().length; });
      return a ? rowOf(a) : null;
    };
    let n = 0, gone = false, lit = null, end = 0;
    ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(t => addEventListener(t, () => { gone = true; }, { once: true, capture: true, passive: true }));
    const light = (el, first) => {
      if (first && !gone) { const top = el.getBoundingClientRect().top; if (top < 0 || top > innerHeight - 60) window.scrollTo(0, Math.max(0, top + scrollY - (r.top > 0 && r.top < innerHeight - 60 ? r.top : 120))); }
      el.classList.remove('av-lit'); void el.offsetWidth; el.classList.add('av-lit'); el.setAttribute('data-av-lit', '');
      setTimeout(() => { el.classList.remove('av-lit'); el.removeAttribute('data-av-lit'); }, Math.max(800, end - Date.now()));
    };
    // the page may draw its rows again while it loads: keep the ring on the row that is there now
    const t = setInterval(() => {
      n++;
      if (lit && lit.isConnected) { if (Date.now() > end) clearInterval(t); return; }
      const el = find();
      if (el) { const first = !lit; if (first) end = Date.now() + 2600; lit = el; light(el, first); }
      else if (n > 80 || (lit && Date.now() > end)) clearInterval(t);
    }, 100);
  }
  if (!document.querySelector('style[data-av]')) {
    const s = document.createElement('style'); s.dataset.av = '1';
    s.textContent = '@keyframes avLit{0%,70%{box-shadow:0 0 0 4px #F6C96A,0 0 0 7px #1A1614}100%{box-shadow:0 0 0 0 rgba(246,201,106,0)}}.av-lit{animation:avLit 2.6s ease-out;border-radius:6px;position:relative;z-index:1}';
    document.head.appendChild(s);
  }
  ring();
  addEventListener('pageshow', e => { if (e.persisted) ring(); });
  window.AwsajAssessOpen = { what, viewUrl, ring };
})();
