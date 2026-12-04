/* Mockup A+ "Calm stage with tabs": the side deck, tool placements, page camera buttons, Contents and dark mode.
   Runs on top of the shared engine (core.js). What it adds:
   - one side deck on the right. Pinned tabs on the left: 📘 Guide, 🧩 Support, ☰ Contents; then one tab per open tool
     (at most 5: a 6th closes the one used longest ago). Tabs are dragged to reorder (within their group), dragged
     down to float, ✕ closes a tool; ▾ lists them all; ⊟ shows two stacked on a tall board; ⟩ folds the deck to a
     rail; its left edge resizes it. Open tabs, width, fold and split are remembered per lesson;
   - every open tool keeps its tab. A tool can be in its tab, docked to an edge of the stage (top / bottom band,
     left / right split: the problem re-fits in the rest), floating, or a see-through layer on the problem (the
     ruler); one tool holds the stage at a time. While it is out, its tab stays as a SHADOW tab: tap it and the tool
     flies back into the tab (its values kept); tap it again and it goes back out to the same place and size.
     ⇲ Tidy brings every tool in at once. Drag a title bar to an edge / the deck to dock it there; the edge and size
     are remembered per tool, the catalogue's place is only the first time;
   - focus on the stage: tap a box on a slide with several problems (or ◀ ▶) to zoom to it, drag to let go; on the
     sheet and the PDF the page also moves freely (camera buttons: zoom, whole page, focus, page up / down);
   - dark mode for the whole player chrome, the deck and the tools (slides stay white; "dim slides" in Settings). */
(function () {
  'use strict';
  const M = window.Mock, $ = M.$, $$ = M.$$, esc = M.esc, h = M.h, LS = M.LS;
  const root = document.documentElement;
  const RAIL = 76, CAMW = 80, ZONE = 150, MAX_TOOLS = 5, PAGE = 1122.5 + 28;
  const PINNED = ['guide', 'support', 'contents'];
  const mainEl = $('#main'), deck = $('#deck'), tabsEl = $('#tabs'), pinsEl = $('#pins'), scrollEl = $('#tscroll'), body = $('#deckBody'), stageEl = $('#stageTool'), stageIn = $('.st-in', stageEl);

  /* ------------------------------------------------------------------ theme */
  const mq = matchMedia('(prefers-color-scheme: dark)');
  let themePref = LS.get('a2:theme', 'auto'), dimSlides = LS.get('a2:dim', false), themeT;
  const isDark = () => themePref === 'dark' || (themePref === 'auto' && mq.matches);
  function applyTheme(anim) {
    if (anim) { root.classList.add('theming'); clearTimeout(themeT); themeT = setTimeout(() => root.classList.remove('theming'), 320); }
    const d = isDark();
    root.dataset.theme = d ? 'dark' : 'light';
    root.style.colorScheme = d ? 'dark' : 'light';
    root.toggleAttribute('data-dim', d && dimSlides);
    const b = $('#themeBtn');
    b.textContent = d ? '☀' : '☾'; b.title = d ? 'Light mode' : 'Dark mode'; b.setAttribute('aria-label', b.title);
    $$('[data-th]').forEach(x => x.classList.toggle('on', x.dataset.th === themePref));
  }
  M.setTheme = p => { themePref = p; LS.set('a2:theme', p); applyTheme(true); };
  M.setDim = on => { dimSlides = on; LS.set('a2:dim', on); applyTheme(true); };
  if (mq.addEventListener) mq.addEventListener('change', () => { if (themePref === 'auto') applyTheme(true); });
  applyTheme(false);
  $('#themeBtn').onclick = () => M.setTheme(isDark() ? 'light' : 'dark');
  const settings0 = M.settingsDlg;
  M.settingsDlg = function () {
    settings0();
    const mb = $('.modal-bg .modal-b'); if (!mb) return;
    const box = h('div', 'set-theme', `<b>Theme</b>
      <div class="seg" role="group" aria-label="Theme"><button data-th="auto">Auto (device)</button><button data-th="light">☀ Light</button><button data-th="dark">☾ Dark</button></div>
      <label class="chk"><input type="checkbox" data-dim ${dimSlides ? 'checked' : ''}><span>Dim slides in dark mode<small>Slides, sheet and PDF stay white by default: easiest to read from the back. Dim them for a dark room.</small></span></label>`);
    mb.prepend(box);
    box.addEventListener('click', e => { const t = e.target.closest('[data-th]'); if (t) M.setTheme(t.dataset.th); });
    box.addEventListener('change', e => { if (e.target.matches('[data-dim]')) M.setDim(e.target.checked); });
    applyTheme(false);
  };

  /* ------------------------------------------------------------------ deck state */
  // tab: { id, floating, tucked (brought in from outside: a tap sends it back out), used (last used, for the cap) }
  const S = M.deck = { tabs: [], active: null, second: null, split: false, collapsed: false, width: null, stage: null };
  let quiet = 0, opening = null, penOff = 0;
  const KEY = () => 'a2:deck:' + M.L().key;
  function save() {
    if (quiet) return;
    LS.set(KEY(), { tabs: S.tabs.map(t => ({ id: t.id, f: !!t.floating, t: !!t.tucked })), active: S.active, second: S.second, split: S.split, collapsed: S.collapsed, width: S.width, stage: S.stage });
  }
  const SHORT = { decgrid: 'Decimal grid', numberline: 'Number line', base10: 'Base-ten mat', pvchart: 'PV chart', shapes2d: 'Shapes' };
  const isTool = id => !!id && id.startsWith('tool:'), kOf = id => id.slice(5);
  const tab = id => S.tabs.find(t => t.id === id);
  const winOf = id => M.wins.find(w => 'tool:' + w.k === id);
  const winK = k => M.wins.find(w => w.k === k);
  const staged = t => isTool(t.id) && S.stage === kOf(t.id);
  const isOut = t => !!t && (!!t.floating || staged(t));
  function meta(id) {
    if (id === 'guide') return { icon: '📘', name: 'Guide', full: 'Guide (teacher wording)' };
    if (id === 'support') return { icon: '🧩', name: 'Support', full: 'Support (visual / concrete)' };
    if (id === 'contents') return { icon: '☰', name: 'Contents', full: 'Contents (parts and problems)' };
    const t = M.tool(kOf(id));
    return { icon: t.icon, name: SHORT[kOf(id)] || t.name, full: t.name };
  }

  /* ------------------------------------------------------------------ tool placement */
  // catalogue place: tab | band | split | overlay. Remembered per tool: tab or stage, which edge, how big.
  const EDGE_NAME = { top: 'band at the top', bottom: 'band at the bottom', left: 'split on the left', right: 'split on the right', overlay: 'on the problem' };
  const catPlace = k => (M.D.tools[k] && M.D.tools[k].place) || 'tab';
  const prefOf = k => LS.get('a2:place:' + k, null) || (catPlace(k) === 'tab' ? 'tab' : 'stage');
  const edgeOf = k => LS.get('a2:edge:' + k, null) || ({ band: 'bottom', split: 'right', overlay: 'overlay' }[catPlace(k)] || 'right');
  const band = e => e === 'top' || e === 'bottom';
  const sizeOf = (k, e) => LS.get('a2:size:' + k + ':' + (band(e) ? 'band' : 'split'), null) || (band(e) ? 0.32 : 0.5);
  const stagePlace = () => (S.stage ? edgeOf(S.stage) : null);
  const slideCells = () => M.st.view === 'slides' && (M.P().cells || []).length > 0;
  const camW = () => (M.st.view !== 'slides' || slideCells() ? CAMW : 0);
  function stageBox(k, e) {
    if (!k || !e || e === 'overlay') return null;
    const mw = mainEl.clientWidth, mh = mainEl.clientHeight - penOff, dw = deckW(), cw = camW(), sw = mw - dw - cw, f = sizeOf(k, e);
    if (band(e)) { const hh = Math.round(Math.min(mh * 0.55, Math.max(250, mh * f))); return { e, x: cw, w: sw, y: e === 'top' ? 0 : mh - hh, h: hh }; }
    const ww = Math.round(Math.min(sw - 380, Math.max(360, sw * f)));
    return { e, y: 0, h: mh, w: ww, x: e === 'left' ? cw : cw + sw - ww };
  }

  /* ------------------------------------------------------------------ widths and free space */
  const defW = () => (innerWidth <= 1500 ? Math.min(520, Math.max(380, innerWidth * 0.34)) : Math.min(640, Math.max(440, innerWidth * 0.3)));
  const maxW = () => Math.max(360, Math.min(innerWidth * 0.6, innerWidth - 620));
  const openW = () => Math.round(Math.min(maxW(), Math.max(360, S.width || defW())));
  const deckW = () => (S.collapsed ? RAIL : openW());
  const splitOK = () => mainEl.clientHeight >= 760 && !S.collapsed;
  const splitOn = () => !!(S.split && splitOK() && S.second);
  function layoutStage(anim = true) {
    const dw = deckW(), b = stageBox(S.stage, stagePlace());
    deck.style.width = dw + 'px';
    body.style.width = openW() + 'px';
    stageEl.classList.toggle('on', !!b);
    ['top', 'bottom', 'left', 'right'].forEach(e => stageEl.classList.toggle('e-' + e, !!b && b.e === e));
    stageEl.classList.toggle('band', !!b && band(b.e));
    stageEl.classList.toggle('split', !!b && !band(b.e));
    if (b) Object.assign(stageEl.style, { left: b.x + 'px', top: b.y + 'px', width: b.w + 'px', height: b.h + 'px' });
    $('#cam').classList.toggle('on', camW() > 0);
    const I = {
      top: b && b.e === 'top' ? b.h : 0,
      bottom: penOff + (b && b.e === 'bottom' ? b.h : 0),
      left: camW() + (b && b.e === 'left' ? b.w : 0),
      right: dw + (b && b.e === 'right' ? b.w : 0),
    };
    const I0 = M.insets;
    if (I.top !== I0.top || I.left !== I0.left || I.right !== I0.right || I.bottom !== I0.bottom) {
      Object.assign(M.insets, I);
      if (M.surf.slides) M.refit(anim);
    }
    ovlLayout(anim);
  }

  /* ------------------------------------------------------------------ panes (tab contents) */
  function pane(id, make = true) {
    let p = $$('.pane').find(x => x.dataset.id === id && !x.classList.contains('closing'));
    if (!p && make) {
      p = h('div', 'pane'); p.dataset.id = id; p.setAttribute('role', 'tabpanel');
      if (isTool(id)) p.innerHTML = '<div class="pane-tool"></div>';
      else { p.classList.add('pane-doc'); p.innerHTML = '<div class="doc"></div>'; }
      body.appendChild(p);
      if (id === 'guide') renderGuide();
      if (id === 'support') renderSupport();
      if (id === 'contents') renderContents();
    }
    return p;
  }
  const partCls = P => 'p-' + P.part.replace(/\W/g, '').toLowerCase();
  // what the Guide, Support and ★ tools show: the focused box of a slide with several problems, else the problem
  function view() {
    const P = M.P(), c = M.st.cell != null && (P.cells || [])[M.st.cell];
    if (!c) return P;
    return Object.assign({}, P, { label: c.label, guide: c.guide || P.guide, intro: (c.guide && c.guide.intro) || P.intro,
      best: c.best && c.best.length ? c.best : P.best, support: c.support && c.support.length >= 2 ? c.support : P.support });
  }
  M.view = view;
  function renderGuide() {
    const p = pane('guide', false); if (!p) return;
    const P = view(), g = P.guide;
    const notes = [['w', 'Watch for', g.watch], ['e', 'ELL', g.ell], ['t', 'Tier 2', g.tier2]].filter(x => x[2]).map(([c, n, t]) => `<p class="note ${c}"><b>${n}</b>${esc(t)}</p>`).join('');
    $('.doc', p).innerHTML = `<div class="g-top"><span class="pp ${partCls(P)}">${esc(P.label)}</span><span class="g-stu">Students: ${esc(P.intro || g.intro || '')}</span></div>
      <div class="g-say"><small>Say</small>${esc(g.say || g.point || '')}</div>
      <h5>How to do it</h5><ol class="g-steps">${(g.steps && g.steps.length ? g.steps : [g.point]).map(s => `<li>${esc(s)}</li>`).join('')}</ol>
      ${notes}
      <h5>★ Best tools for ${esc(P.label)}</h5><div class="g-best">${M.bestHTML(P)}</div>`;
    swap(p);
  }
  function renderSupport() {
    const p = pane('support', false); if (!p) return;
    const P = view();
    $('.doc', p).innerHTML = `<div class="g-top"><span class="pp ${partCls(P)}">${esc(P.label)}</span><span class="g-stu">Concrete first, then the picture</span></div>${M.supportHTML(P)}
      <p class="place-key">Tools open where they work best: in a tab, as a band or a split of the stage, or on the problem. ⤢ makes a tool bigger, ⤡ puts it back. Drag a tool's title bar to an edge of the stage to dock it there. While a tool is out, tap its tab to bring it in, and again to send it back out.</p>`;
    swap(p);
  }
  function swap(p) { p.classList.add('swap'); requestAnimationFrame(() => requestAnimationFrame(() => p.classList.remove('swap'))); }

  /* ------------------------------------------------------------------ Contents: every part and problem, with its slide and page */
  // the page of a problem (or one of its boxes) on the sheet and the PDF
  function pageOf(i, c) {
    const r = (c != null && M.sheetCells && M.sheetCells[i] && M.sheetCells[i][c]) || (M.sheetRects && M.sheetRects[i]);
    return r ? Math.floor((r.y + r.h / 2) / PAGE) + 1 : null;
  }
  M.pageOf = pageOf;
  function contentsHTML() {
    const ORDER = ['Warm-up', 'Check', 'Learn', 'I Do', 'We Do', 'You Do', 'Exit'];
    return M.D.lessons.map((L, li) => {
      const here = li === M.st.lesson;
      const parts = ORDER.map(part => [part, L.problems.map((p, i) => [p, i]).filter(([p]) => p.part === part)]).filter(x => x[1].length);
      const rows = parts.map(([part, ps]) => `<div class="ct-part"><span class="pp p-${part.replace(/\W/g, '').toLowerCase()}">${esc(part)}</span></div>` + ps.map(([p, i]) => {
        const on = here && i === M.st.prob, pg = here ? pageOf(i) : null;
        const where = `slide ${p.slideNo}${pg ? ` · p. ${pg}` : ''}`;
        let r = `<button class="ct-p ${on && M.st.cell == null ? 'on' : on ? 'in' : ''}" data-cgo="${li}:${i}:"><span class="ct-l">${esc(p.label)}</span><span class="ct-w">${where}</span></button>`;
        (p.cells || []).forEach((c, ci) => {
          const cp = here ? pageOf(i, ci) : null;
          r += `<button class="ct-p ct-c ${on && M.st.cell === ci ? 'on' : ''}" data-cgo="${li}:${i}:${ci}"><span class="ct-l">${esc(c.label)}</span><span class="ct-w">slide ${p.slideNo}${cp ? ` · p. ${cp}` : ''}</span></button>`;
        });
        return r;
      }).join('')).join('');
      return `<div class="ct-lesson ${here ? 'here' : ''}"><div class="ct-lt">${esc(L.grade)} · ${esc(L.title)}</div>${rows}</div>`;
    }).join('');
  }
  function renderContents() {
    const p = pane('contents', false);
    const v = { slides: 'the slides', sheet: 'the student sheet', pdf: 'the PDF' }[M.st.view];
    const html = `<p class="ct-hint">Tap a problem to go to it on ${v}.</p>` + contentsHTML();
    if (p) $('.doc', p).innerHTML = html;
    $('#dContents').innerHTML = html;
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-cgo]'); if (!b) return;
    const [li, i, c] = b.dataset.cgo.split(':');
    const cell = c === '' ? null : +c;
    if (+li !== M.st.lesson) { M.setLesson(+li, +i); if (cell != null) M.focusCell(cell); }
    else M.go(+i, { cell });
    if (b.closest('#drawer')) drawer(false);
  });

  /* ------------------------------------------------------------------ tabs */
  function makeTab(id) {
    const m = meta(id), pin = PINNED.includes(id);
    const el = h('div', 'tab' + (pin ? ' pinned' : ''), `<span class="ti" aria-hidden="true">${m.icon}</span><span class="tn">${esc(m.name)}</span><span class="tfl">⇱</span><span class="tst">▣</span><span class="ttk">↗</span>${isTool(id) ? '<button class="tpl" data-pl="toggle">⤢</button>' : ''}${pin ? '' : `<button class="tx" aria-label="Close ${esc(m.name)}" title="Close">✕</button>`}`);
    el.dataset.id = id; el.setAttribute('role', 'tab'); el.tabIndex = 0;
    return el;
  }
  const tabEl = id => tabsEl.querySelector(`.tab[data-id="${id}"]:not(.closing)`);
  function order() { S.tabs.sort((a, b) => (PINNED.includes(b.id) ? 1 : 0) - (PINNED.includes(a.id) ? 1 : 0) || (PINNED.includes(a.id) ? PINNED.indexOf(a.id) - PINNED.indexOf(b.id) : 0)); }
  function fixActive() {
    if (!tab(S.active)) S.active = (S.tabs[0] || {}).id || null;
    const ok = id => { const t = tab(id); return !!t && !isOut(t) && id !== S.active; };
    if (!ok(S.second)) S.second = (S.tabs.find(t => ok(t.id)) || {}).id || null;
  }
  function render() {
    order();
    const live = new Map($$('.tab', tabsEl).filter(e => !e.classList.contains('closing')).map(e => [e.dataset.id, e]));
    const split = splitOn();
    S.tabs.forEach(t => {
      let el = live.get(t.id);
      if (!el) { el = makeTab(t.id); el.classList.add('new'); requestAnimationFrame(() => requestAnimationFrame(() => el.classList.remove('new'))); }
      (PINNED.includes(t.id) ? pinsEl : scrollEl).appendChild(el); // pinned tabs never scroll away
      const m = meta(t.id), on = t.id === S.active, st = staged(t), out = isOut(t);
      el.classList.toggle('on', on);
      el.classList.toggle('second', split && t.id === S.second);
      el.classList.toggle('floating', !!t.floating);
      el.classList.toggle('staged', st);
      el.classList.toggle('shadow', out);
      el.classList.toggle('tucked', !out && !!t.tucked);
      el.classList.toggle('upd', !!t.upd);
      el.setAttribute('aria-selected', on ? 'true' : 'false');
      el.title = out ? `${m.full}: ${t.floating ? 'floating' : EDGE_NAME[edgeOf(kOf(t.id))]}. Tap to bring it into the tab` : t.tucked ? `${m.full}: tap to send it back out` : m.full;
      const pl = $('.tpl', el);
      if (pl) {
        pl.hidden = !on || !!t.floating;
        pl.textContent = st ? '⤡' : '⤢';
        pl.title = st ? 'Back to the tab (stays in the tab)' : `Bigger: ${EDGE_NAME[edgeOf(kOf(t.id))]}`;
        pl.setAttribute('aria-label', pl.title);
      }
    });
    // panes: the active tab (and the second one in split view); a tool that is out leaves a shadow note
    const act = tab(S.active), outAct = isOut(act);
    $$('.pane', body).forEach(p => {
      if (p.classList.contains('closing')) return;
      const id = p.dataset.id, t = tab(id), top = id === S.active && !outAct, bot = split && id === S.second;
      const show = !!t && !isOut(t) && (top || bot);
      p.classList.toggle('on', show);
      p.classList.toggle('top', show && split && top);
      p.classList.toggle('bot', show && bot);
    });
    const note = $('#outNote');
    note.classList.toggle('on', !!outAct);
    note.classList.toggle('top', !!outAct && split);
    if (outAct) {
      const m = meta(act.id);
      $('.on-t', note).innerHTML = `<b>${m.icon} ${esc(m.full)}</b> is ${act.floating ? 'floating' : esc(EDGE_NAME[edgeOf(kOf(act.id))])}.`;
    }
    M.wins.forEach(w => {
      let b = $('.tpl2', w.el);
      if (!b) {
        b = h('button', 'twb tpl2'); b.dataset.pl = 'toggle';
        b.addEventListener('click', e => { e.stopPropagation(); togglePlace(w.k); });
        $('.tw-btns', w.el).prepend(b);
      }
      const st = S.stage === w.k;
      b.hidden = !w.docked;
      b.textContent = st ? '⤡' : '⤢';
      b.title = st ? 'Back to the tab' : `Bigger: ${EDGE_NAME[edgeOf(w.k)]}`;
      b.setAttribute('aria-label', b.title);
      const d = $('[data-w="dock"]', w.el);
      d.title = w.docked ? 'Float this tool (or drag the title bar to an edge)' : 'Put it back in its tab';
      d.setAttribute('aria-label', d.title);
    });
    deck.classList.toggle('split', split);
    deck.classList.toggle('collapsed', S.collapsed);
    $('#splitBtn').hidden = !splitOK();
    $('#splitBtn').classList.toggle('on', split);
    $('#splitBtn').setAttribute('aria-pressed', split ? 'true' : 'false');
    const anyOut = S.tabs.some(isOut);
    $$('[data-tidy]').forEach(b => { b.disabled = !anyOut; });
    $('#collapseBtn').title = S.collapsed ? 'Open the deck' : 'Fold the deck to a thin rail';
    $('#collapseBtn').setAttribute('aria-label', $('#collapseBtn').title);
    ['guide', 'support', 'contents'].forEach(id => { const b = $(`[data-open="${id}"]`); if (b) b.classList.toggle('primary', S.active === id && !S.collapsed); });
    layoutStage(true);
    requestAnimationFrame(overflow);
  }
  function overflow() {
    const r = scrollEl.getBoundingClientRect();
    const hidden = S.collapsed ? 0 : $$('.tab:not(.closing)', scrollEl).filter(e => { const b = e.getBoundingClientRect(); return b.right > r.right + 2 || b.left < r.left - 2; }).length;
    $('#moreBtn b').textContent = hidden ? '+' + hidden : '';
    scrollEl.classList.toggle('more-r', !S.collapsed && scrollEl.scrollLeft + scrollEl.clientWidth < scrollEl.scrollWidth - 2);
  }
  scrollEl.addEventListener('scroll', overflow);
  function scrollToTab(id) {
    const el = tabEl(id); if (!el || S.collapsed || el.parentNode !== scrollEl) return;
    const l = el.offsetLeft - scrollEl.offsetLeft, r = l + el.offsetWidth;
    if (l < scrollEl.scrollLeft) scrollEl.scrollTo({ left: l - 8, behavior: 'smooth' });
    else if (r > scrollEl.scrollLeft + scrollEl.clientWidth) scrollEl.scrollTo({ left: r - scrollEl.clientWidth + 8, behavior: 'smooth' });
  }
  function activate(id, o = {}) {
    const t = tab(id); if (!t) return;
    if (splitOn() && S.second === id && S.active !== id) S.second = S.active;
    S.active = id; t.upd = false; t.used = Date.now();
    if (S.collapsed && o.expand !== false) S.collapsed = false;
    fixActive(); render(); save();
    setTimeout(() => scrollToTab(id), 30);
  }
  // a tap on a tab: a shadow tab brings its tool in; a tool that came in goes back out; else just show it
  function tapTab(id) {
    const t = tab(id); if (!t) return;
    if (isOut(t)) bringIn(id);
    else if (t.tucked) sendOut(id);
    else activate(id);
  }
  M.tapTab = tapTab;
  function openDoc(id) {
    const t = tab(id); if (!t) return;
    if (t.floating) { const c = cardOf(id); if (c) { c.classList.remove('pulse'); void c.offsetWidth; c.classList.add('pulse'); } return; }
    activate(id);
  }
  M.deckOpen = openDoc;
  function dropTab(id) {
    const i = S.tabs.findIndex(t => t.id === id); if (i < 0 || PINNED.includes(id)) return;
    S.tabs.splice(i, 1);
    const p = pane(id, false); if (p) { p.classList.add('closing'); p.classList.remove('on'); setTimeout(() => p.remove(), 220); }
    const el = tabEl(id); if (el) { el.classList.add('closing'); setTimeout(() => el.remove(), 220); }
  }
  function closeTab(id) { if (isTool(id)) M.closeTool(kOf(id)); }
  M.closeTab = closeTab;

  /* ------------------------------------------------------------------ fly a window between its tab and its outside place (220 ms) */
  function fly(el, from) {
    if (!from || !M.DUR || !el) return;
    const to = el.getBoundingClientRect();
    if (!to.width || !from.width) return;
    el.style.transition = 'none'; el.style.transformOrigin = '0 0';
    el.style.transform = `translate(${from.left - to.left}px,${from.top - to.top}px) scale(${from.width / to.width},${from.height / to.height})`;
    void el.offsetWidth;
    el.style.transition = 'transform 220ms cubic-bezier(.2,.7,.2,1)'; el.style.transform = '';
    clearTimeout(el._fly); el._fly = setTimeout(() => { el.style.transition = ''; el.style.transformOrigin = ''; }, 260);
  }
  const rectOf = el => { const r = el && el.getBoundingClientRect(); return r && r.width ? { left: r.left, top: r.top, width: r.width, height: r.height } : null; };

  /* ------------------------------------------------------------------ tools <-> tabs */
  function dockHost(w) {
    const id = 'tool:' + w.k;
    if (!tab(id)) S.tabs.push({ id, used: Date.now() });
    const p = pane(id);
    if (S.stage === w.k && edgeOf(w.k) !== 'overlay') return stageIn;
    return $('.pane-tool', p);
  }
  function syncTools() {
    M.wins.forEach(w => {
      const id = 'tool:' + w.k;
      let t = tab(id);
      if (!t) { t = { id, used: Date.now() }; S.tabs.push(t); pane(id); }
      if (!w.docked) t.tucked = false;
      t.floating = !w.docked;
    });
    S.tabs.filter(t => isTool(t.id) && !winOf(t.id)).forEach(t => dropTab(t.id));
    const sw = winK(S.stage);
    if (S.stage && S.stage !== opening && (!sw || !sw.docked)) S.stage = null;
    fixActive(); render(); save();
  }
  function stagePulse() {
    const w = winK(S.stage), el = S.stage === 'ruler' ? $('#ruler') : w && w.el;
    if (el) { el.classList.remove('pulse'); void el.offsetWidth; el.classList.add('pulse'); }
  }
  // the outside place of a tool, remembered: floating rect, or the stage edge
  const outMem = id => LS.get('a2:out:' + id, null);
  function toStage(k, edge, o = {}) {
    const w = winK(k); if (!w) return;
    const from = o.from || rectOf(w.el);
    LS.set('a2:place:' + k, 'stage');
    if (edge) LS.set('a2:edge:' + k, edge);
    const prev = S.stage;
    S.stage = k; opening = k;
    w.docked = true;
    if (prev && prev !== k) { const pw = winK(prev), pt = tab('tool:' + prev); if (pw && pw.docked) { M.setDocked(pw, true); if (pt) { pt.tucked = true; LS.set('a2:out:tool:' + prev, { kind: 'stage', edge: edgeOf(prev) }); } } }
    M.setDocked(w, true);
    opening = null;
    const t = tab('tool:' + k); if (t) { t.tucked = false; t.used = Date.now(); }
    S.active = 'tool:' + k;
    fixActive(); render(); save();
    if (edgeOf(k) !== 'overlay') fly(w.el, from); else stagePulse();
  }
  function tuck(k) { if (S.stage !== k) return; S.stage = null; const w = winK(k); if (w && w.docked) M.setDocked(w, true); }
  function toTab(k) {
    const w = winK(k), from = w && rectOf(w.el);
    LS.set('a2:place:' + k, 'tab'); LS.set('a2:out:tool:' + k, null);
    tuck(k);
    const t = tab('tool:' + k); if (t) t.tucked = false;
    S.active = 'tool:' + k; fixActive(); render(); save();
    if (w) requestAnimationFrame(() => fly(w.el, from));
  }
  function togglePlace(k) { if (S.stage === k) toTab(k); else toStage(k); }
  M.toStage = toStage; M.toTab = toTab;
  // shadow tab, 1st tap: the tool flies back into its tab; the outside place is remembered
  function bringIn(id, o = {}) {
    const t = tab(id); if (!t || !isOut(t)) return;
    if (isTool(id)) {
      const w = winOf(id), k = w.k, from = rectOf(k === 'ruler' && S.stage === k ? $('#ruler') : w.el);
      LS.set('a2:out:' + id, t.floating ? { kind: 'float', r: w.float } : { kind: 'stage', edge: edgeOf(k) });
      if (S.stage === k) tuck(k); else M.setDocked(w, true);
      t.tucked = true; t.floating = false;
      if (!o.keepActive) S.active = id;
      fixActive(); render(); save();
      if (!o.keepActive) requestAnimationFrame(() => fly(w.el, from));
    } else {
      const c = cardOf(id);
      if (c) { LS.set('a2:out:' + id, { kind: 'float', r: c._r }); body.appendChild(pane(id)); c.remove(); }
      t.floating = false; t.tucked = true;
      if (!o.keepActive) S.active = id;
      fixActive(); render(); save(); M.refit(true);
    }
  }
  // 2nd tap: back out, to the same place and size
  function sendOut(id) {
    const t = tab(id); if (!t) return;
    const mem = outMem(id), tr = rectOf(tabEl(id));
    t.tucked = false;
    if (isTool(id)) {
      const w = winOf(id);
      if (mem && mem.kind === 'stage') toStage(w.k, mem.edge, { from: tr });
      else {
        if (mem && mem.r) w.float = Object.assign({}, mem.r);
        M.setDocked(w, false);
        requestAnimationFrame(() => fly(w.el, tr));
      }
    } else floatDoc(id, null, mem && mem.r);
    render(); save();
  }
  M.bringIn = bringIn; M.sendOut = sendOut;
  // ⇲ Tidy: every tool and card that is out comes back into its tab (a tap on its tab sends it back out)
  function tidy() {
    const out = S.tabs.filter(isOut);
    out.forEach(t => bringIn(t.id, { keepActive: true }));
    if (out.length) M.toast(`Tidy: ${out.length} brought into the deck. Tap a tab with ↗ to put it back out.`);
  }
  M.tidy = tidy;
  $$('[data-tidy]').forEach(b => { b.onclick = tidy; });

  const open0 = M.openTool;
  M.openTool = function (spec, o = {}) {
    if (typeof spec === 'string') spec = { k: spec };
    const k = spec.k, had = winK(k);
    if (M.tool(k).status === 'planned') return open0(spec, o);
    if (!had) {
      const mem = LS.get('win:' + k, {}); mem.docked = !o.floating; LS.set('win:' + k, mem);
      if (!o.floating && prefOf(k) === 'stage' && o.stage !== false) {
        const prev = S.stage; S.stage = k; opening = k;
        if (prev) { const pw = winK(prev), pt = tab('tool:' + prev); if (pw && pw.docked) { M.setDocked(pw, true); if (pt) { pt.tucked = true; LS.set('a2:out:tool:' + prev, { kind: 'stage', edge: edgeOf(prev) }); } } }
      }
    }
    const w = open0(spec, o);
    opening = null;
    if (!w) return w;
    const t = tab('tool:' + k); if (t) t.used = Date.now();
    if (had && o.quiet) noteUpdated(w);
    if (!o.quiet) {
      if (!had) capTools(k);
      if (!w.docked) { w.el.classList.remove('pulse'); void w.el.offsetWidth; w.el.classList.add('pulse'); }
      else if (had && t && t.tucked) sendOut(t.id);
      else activate('tool:' + k);
    }
    render();
    return w;
  };
  // at most 5 tool tabs: the one used longest ago closes
  function capTools(keep) {
    const tools = S.tabs.filter(t => isTool(t.id));
    if (tools.length <= MAX_TOOLS) return;
    const lru = tools.filter(t => kOf(t.id) !== keep).sort((a, b) => (a.used || 0) - (b.used || 0))[0];
    if (!lru) return;
    M.closeTool(kOf(lru.id));
    M.toast(`${esc(meta(lru.id).full)} closed (5 tools at most). Reopen it from ★ or 🧰.`);
  }
  function noteUpdated(w) {
    let n = $('.tw-note', w.el);
    if (!n) { n = h('div', 'tw-note'); w.el.appendChild(n); }
    n.textContent = '↻ Updated to ' + M.curLabel();
    n.classList.remove('off'); clearTimeout(n._t); n._t = setTimeout(() => n.classList.add('off'), 3600);
    const t = tab('tool:' + w.k); if (t && S.active !== t.id && S.stage !== w.k) t.upd = true;
  }

  /* ------------------------------------------------------------------ floating cards (Guide, Support, Contents) */
  const bounds = () => { const r = mainEl.getBoundingClientRect(); return { x: 8, y: r.top + 8, w: innerWidth - 16, h: r.height - 16 }; };
  function defaultRect(size) {
    const r = mainEl.getBoundingClientRect(), w = Math.min(size[0], innerWidth * 0.34), hh = Math.min(size[1], r.height * 0.64);
    return { x: Math.max(8, innerWidth - deckW() - w - 16), y: r.bottom - hh - 16, w, h: hh };
  }
  const cardOf = id => $$('.dkf').find(x => x.dataset.id === id);
  function popOut(id, at) {
    const t = tab(id); if (!t || t.floating) return;
    if (isTool(id)) {
      const w = winOf(id);
      if (S.stage === w.k) S.stage = null;
      if (at) w.float = { x: at.x - 160, y: at.y - 30, w: Math.min(w.T.size[0], 560), h: Math.min(w.T.size[1], 520) };
      M.setDocked(w, false);
    } else floatDoc(id, at);
  }
  M.popOut = popOut;
  function cardRect(c, r) {
    const B = bounds();
    r.w = Math.min(Math.max(r.w, 320), B.w); r.h = Math.min(Math.max(r.h, 240), B.h);
    r.x = Math.min(Math.max(r.x, B.x), B.x + B.w - r.w); r.y = Math.min(Math.max(r.y, B.y), B.y + B.h - r.h);
    Object.assign(c.style, { left: r.x + 'px', top: r.y + 'px', width: r.w + 'px', height: r.h + 'px' });
    c._r = r;
  }
  function floatDoc(id, at, rect) {
    const t = tab(id), p = pane(id), m = meta(id), from = rectOf(tabEl(id));
    t.floating = true; t.tucked = false;
    const c = h('div', 'tw floating dkf', `<div class="tw-head"><span class="tw-ico">${m.icon}</span><b class="tw-name">${esc(m.name)}</b><span class="tw-sp"></span>
      <span class="tw-btns"><button class="twb" data-dk="retab" title="Put it back in the side deck" aria-label="Put it back in the side deck">⇲</button></span></div><div class="dkf-b"></div><div class="tw-grip" title="Resize" aria-label="Resize">⇲</div>`);
    c.dataset.id = id;
    $('.dkf-b', c).appendChild(p);
    p.classList.add('on');
    M.floatLayer.appendChild(c);
    const r = Object.assign({}, rect || LS.get('a2:dkf:' + id, null) || defaultRect([470, 560]));
    if (at) { r.x = at.x - 150; r.y = at.y - 30; }
    cardRect(c, r); bindCard(c);
    fixActive(); render(); save(); M.refit(true);
    fly(c, from);
  }
  function retab(id) {
    const t = tab(id); if (!t) return;
    if (isTool(id)) { const w = winOf(id); if (w && !w.docked) M.setDocked(w, true); t.tucked = false; S.active = id; fixActive(); render(); save(); return; }
    const c = cardOf(id);
    if (c) { body.appendChild(pane(id)); c.remove(); }
    t.floating = false; t.tucked = false; S.active = id;
    fixActive(); render(); save(); M.refit(true);
  }
  M.retab = retab;
  function bindCard(c) {
    const id = c.dataset.id, head = $('.tw-head', c), grip = $('.tw-grip', c);
    let d = null;
    c.addEventListener('click', e => { if (e.target.closest('[data-dk=retab]')) retab(id); });
    head.addEventListener('pointerdown', e => { if (e.target.closest('button')) return; d = { m: 'move', sx: e.clientX, sy: e.clientY, r: Object.assign({}, c._r), moved: false }; head.setPointerCapture(e.pointerId); });
    grip.addEventListener('pointerdown', e => { d = { m: 'size', sx: e.clientX, sy: e.clientY, r: Object.assign({}, c._r), moved: false }; grip.setPointerCapture(e.pointerId); e.stopPropagation(); });
    const mv = e => {
      if (!d) return;
      const dx = e.clientX - d.sx, dy = e.clientY - d.sy;
      if (!d.moved && Math.hypot(dx, dy) < 8) return;
      d.moved = true; c.classList.add('dragging');
      cardRect(c, d.m === 'move' ? Object.assign({}, d.r, { x: d.r.x + dx, y: d.r.y + dy }) : Object.assign({}, d.r, { w: d.r.w + dx, h: d.r.h + dy }));
      const hot = d.m === 'move' && zoneAt(e.clientX, e.clientY, false) === 'tab';
      document.body.classList.toggle('dock-hot', hot);
      showZones(d.m === 'move', false, hot ? 'tab' : null);
    };
    const up = () => {
      if (!d) return;
      const hot = document.body.classList.contains('dock-hot');
      document.body.classList.remove('dock-hot'); c.classList.remove('dragging'); showZones(false);
      if (d.moved) { LS.set('a2:dkf:' + id, c._r); if (hot) retab(id); else M.refit(true); }
      d = null;
    };
    [head, grip].forEach(t => { t.addEventListener('pointermove', mv); t.addEventListener('pointerup', up); t.addEventListener('pointercancel', up); });
  }

  /* ------------------------------------------------------------------ drop zones: into a tab, or an edge of the stage */
  const zonesEl = h('div', '', `<div class="zn" data-z="top"><span>⬆ Band at the top</span></div><div class="zn" data-z="bottom"><span>⬇ Band at the bottom</span></div>
    <div class="zn" data-z="left"><span>⬅ Split left</span></div><div class="zn" data-z="right"><span>➡ Split right</span></div><div class="zn" data-z="tab"><span>📑 Into its tab</span></div><div class="zghost"></div>`);
  zonesEl.id = 'zones'; mainEl.appendChild(zonesEl);
  let dropZone = null, lastPt = null, dragK = null;
  function zoneAt(x, y, edges = true) {
    const m = mainEl.getBoundingClientRect(), dl = m.right - deckW();
    if (x >= dl && y >= m.top && y <= m.bottom) return 'tab';
    if (!edges || x < m.left || x > dl || y < m.top || y > m.bottom) return null;
    const l = m.left + camW(), d = { top: y - m.top, bottom: m.bottom - penOff - y, left: x - l, right: dl - x };
    const best = Object.entries(d).filter(([, v]) => v >= -40 && v < ZONE).sort((a, b) => a[1] - b[1])[0];
    return best ? best[0] : null;
  }
  function showZones(on, edges = true, hot = null, k = null) {
    zonesEl.classList.toggle('on', !!on);
    zonesEl.classList.toggle('docs', !edges);
    const m = mainEl.getBoundingClientRect(), dw = deckW(), l = camW(), sw = m.width - dw - l, hh = m.height - penOff;
    const Z = { top: [l, 0, sw, ZONE], bottom: [l, hh - ZONE, sw, ZONE], left: [l, 0, ZONE, hh], right: [l + sw - ZONE, 0, ZONE, hh], tab: [m.width - dw, 0, dw, m.height] };
    $$('.zn', zonesEl).forEach(z => { const r = Z[z.dataset.z]; Object.assign(z.style, { left: r[0] + 'px', top: r[1] + 'px', width: r[2] + 'px', height: r[3] + 'px' }); z.classList.toggle('hot', z.dataset.z === hot); });
    const g = $('.zghost', zonesEl), b = hot && hot !== 'tab' && k ? stageBox(k, hot) : null;
    g.classList.toggle('on', !!b);
    if (b) Object.assign(g.style, { left: b.x + 'px', top: b.y + 'px', width: b.w + 'px', height: b.h + 'px' });
  }
  // a tool window dragged by its title bar (the engine moves it): track the zone under the finger (not when resizing)
  let gripDrag = false;
  addEventListener('pointerdown', e => { gripDrag = !!(e.target.closest && e.target.closest('.tw-grip')); }, true);
  addEventListener('pointermove', e => {
    const dw = $('.tw.dragging:not(.dkf)');
    if (!dw || gripDrag) return;
    const w = M.wins.find(x => x.el === dw); if (!w || dw.classList.contains('docked')) return;
    dragK = w.k; lastPt = { x: e.clientX, y: e.clientY };
    dropZone = zoneAt(e.clientX, e.clientY);
    showZones(true, true, dropZone, w.k);
  }, true);
  addEventListener('pointerup', () => {
    if (!dragK) return;
    const k = dragK, z = dropZone; dragK = null; dropZone = null; showZones(false);
    if (z && z !== 'tab') setTimeout(() => toStage(k, z), 0);
    else if (z === 'tab') setTimeout(() => { if (S.stage === k) tuck(k); LS.set('a2:place:' + k, 'tab'); const t = tab('tool:' + k); if (t) t.tucked = false; S.active = 'tool:' + k; render(); save(); }, 0);
  }, true);
  const dockZone = () => (dropZone && lastPt ? { x: lastPt.x - 4, y: lastPt.y - 4, w: 8, h: 8 } : { x: -9, y: -9, w: 0, h: 0 });

  // the stage tool's divider: resize (remembered per tool, band and split apart)
  (function () {
    const edge = $('.st-edge', stageEl); let d = null, raf = 0;
    edge.addEventListener('pointerdown', e => {
      const b = stageBox(S.stage, stagePlace()); if (!b) return;
      d = { b, sx: e.clientX, sy: e.clientY }; edge.setPointerCapture(e.pointerId); stageEl.classList.add('resizing');
    });
    edge.addEventListener('pointermove', e => {
      if (!d) return;
      const k = S.stage, b = d.b, mh = mainEl.clientHeight - penOff, sw = mainEl.clientWidth - deckW() - camW();
      let v;
      if (b.e === 'bottom') v = (b.h - (e.clientY - d.sy)) / mh;
      else if (b.e === 'top') v = (b.h + (e.clientY - d.sy)) / mh;
      else if (b.e === 'right') v = (b.w - (e.clientX - d.sx)) / sw;
      else v = (b.w + (e.clientX - d.sx)) / sw;
      v = Math.max(0.15, Math.min(0.75, v));
      LS.set('a2:size:' + k + ':' + (band(b.e) ? 'band' : 'split'), +v.toFixed(3));
      cancelAnimationFrame(raf); raf = requestAnimationFrame(() => layoutStage(false));
    });
    const up = () => { if (!d) return; d = null; stageEl.classList.remove('resizing'); layoutStage(false); };
    edge.addEventListener('pointerup', up); edge.addEventListener('pointercancel', up);
  })();

  /* ------------------------------------------------------------------ tab gestures: tap, drag to reorder, drag out */
  let td = null;
  tabsEl.addEventListener('pointerdown', e => {
    const el = e.target.closest('.tab');
    if (!el || e.target.closest('button') || e.button > 0) return;
    td = { el, id: el.dataset.id, sx: e.clientX, sy: e.clientY, moved: false, pop: false, zone: null };
    tabsEl.setPointerCapture(e.pointerId);
  });
  tabsEl.addEventListener('pointermove', e => {
    if (!td) return;
    const dx = e.clientX - td.sx, dy = e.clientY - td.sy;
    if (!td.moved && Math.hypot(dx, dy) < 10) return;
    td.moved = true; td.el.classList.add('dragging');
    const bar = $('#tabbar').getBoundingClientRect(), t = tab(td.id);
    td.pop = !isOut(t) && (S.collapsed ? e.clientX < bar.left - 60 : e.clientY > bar.bottom + 60);
    td.zone = td.pop && isTool(td.id) ? zoneAt(e.clientX, e.clientY) : null;
    if (td.zone === 'tab') td.zone = null;
    td.el.classList.toggle('will-pop', td.pop);
    $('#popHint').classList.toggle('on', td.pop && !td.zone);
    showZones(td.pop && isTool(td.id), true, td.zone, isTool(td.id) ? kOf(td.id) : null);
    if (td.pop) return;
    const pin = PINNED.includes(td.id);
    const over = $$('.tab:not(.closing)', tabsEl).find(x => {
      if (x === td.el || PINNED.includes(x.dataset.id) !== pin) return false; // pinned and tool tabs reorder in their own group
      const r = x.getBoundingClientRect();
      return S.collapsed ? e.clientY > r.top && e.clientY < r.bottom : e.clientX > r.left && e.clientX < r.right;
    });
    if (over && !pin) {
      const from = S.tabs.findIndex(x => x.id === td.id), to = S.tabs.findIndex(x => x.id === over.dataset.id), r = over.getBoundingClientRect();
      const past = S.collapsed ? (to > from ? e.clientY > r.top + r.height / 2 : e.clientY < r.top + r.height / 2) : (to > from ? e.clientX > r.left + r.width / 2 : e.clientX < r.left + r.width / 2);
      if (past) { const [x] = S.tabs.splice(from, 1); S.tabs.splice(to, 0, x); render(); }
    }
  });
  function tabEnd(e, cancel) {
    if (!td) return;
    const d = td; td = null;
    d.el.classList.remove('dragging', 'will-pop'); $('#popHint').classList.remove('on'); showZones(false);
    if (cancel) return;
    if (!d.moved) { tapTab(d.id); return; }
    if (d.zone) { const w = winOf(d.id); if (w) toStage(w.k, d.zone, { from: rectOf(d.el) }); }
    else if (d.pop) popOut(d.id, { x: e.clientX, y: e.clientY });
    else save();
  }
  tabsEl.addEventListener('pointerup', e => tabEnd(e, false));
  tabsEl.addEventListener('pointercancel', e => tabEnd(e, true));
  tabsEl.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const id = b.closest('.tab').dataset.id;
    if (b.classList.contains('tx')) closeTab(id);
    else if (b.dataset.pl) togglePlace(kOf(id));
  });
  tabsEl.addEventListener('keydown', e => {
    const el = e.target.closest('.tab'); if (!el) return;
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); e.stopPropagation(); tapTab(el.dataset.id); }
    else if (e.key === 'Delete') { e.stopPropagation(); closeTab(el.dataset.id); }
  });
  $('#outNote').addEventListener('click', e => { if (e.target.closest('[data-bring]') && S.active) bringIn(S.active); });
  $$('[data-open]').forEach(b => { b.onclick = () => openDoc(b.dataset.open); });

  /* ------------------------------------------------------------------ deck: fold, resize, split, ▾ menu */
  $('#collapseBtn').onclick = () => { S.collapsed = !S.collapsed; moreMenu(false); fixActive(); render(); save(); };
  $('#splitBtn').onclick = () => { S.split = !S.split; fixActive(); if (S.split && !S.second) M.toast('Open a second tab to see two at once.'); render(); save(); };
  (function () {
    const edge = $('#deckEdge'); let d = null, raf = 0;
    edge.addEventListener('pointerdown', e => {
      d = { sx: e.clientX, w0: deckW() };
      if (S.collapsed) { S.collapsed = false; S.width = RAIL + 300; d.w0 = RAIL; }
      edge.setPointerCapture(e.pointerId); deck.classList.add('resizing');
    });
    edge.addEventListener('pointermove', e => {
      if (!d) return;
      S.width = Math.round(Math.max(300, Math.min(maxW(), d.w0 - (e.clientX - d.sx))));
      cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { render(); layoutStage(false); });
    });
    const up = () => { if (!d) return; d = null; deck.classList.remove('resizing'); if (S.width < 340) { S.collapsed = true; S.width = null; } render(); save(); };
    edge.addEventListener('pointerup', up); edge.addEventListener('pointercancel', up);
  })();
  function moreMenu(show) {
    const m = $('#moreMenu');
    if (show) {
      m.innerHTML = '<h6>Open tabs</h6>' + S.tabs.map(t => {
        const mm = meta(t.id), st = t.floating ? 'floating' : staged(t) ? EDGE_NAME[edgeOf(kOf(t.id))] : t.tucked ? 'in its tab ↗' : '';
        return `<button class="mm" data-mm="go:${t.id}">${mm.icon} ${esc(mm.full)}${st ? `<small>${st}</small>` : ''}</button>`;
      }).join('') + '<h6>More</h6>' +
        '<button class="mm" data-mm="tools">🧰 Open a tool…</button>' +
        (S.tabs.some(isOut) ? '<button class="mm" data-mm="tidy">⇲ Tidy: bring every tool in</button>' : '') +
        (S.active && !isOut(tab(S.active)) ? `<button class="mm" data-mm="pop">⇱ Float “${esc(meta(S.active).name)}”</button>` : '') +
        (splitOK() ? `<button class="mm" data-mm="split">⊟ Two tabs at once: ${S.split ? 'off' : 'on'}</button>` : '') +
        (M.wins.length ? '<button class="mm" data-mm="closetools">✕ Close all tools</button>' : '');
    }
    m.classList.toggle('on', !!show);
    $('#moreBtn').setAttribute('aria-expanded', show ? 'true' : 'false');
  }
  $('#moreBtn').onclick = e => { e.stopPropagation(); moreMenu(!$('#moreMenu').classList.contains('on')); };
  $('#moreMenu').addEventListener('click', e => {
    const b = e.target.closest('[data-mm]'); if (!b) return;
    const [a, ...rest] = b.dataset.mm.split(':'), v = rest.join(':');
    moreMenu(false);
    if (a === 'go') { const t = tab(v); if (t && isOut(t)) bringIn(v); else activate(v); }
    if (a === 'tools') setTimeout(() => toolsPop(true), 0);
    if (a === 'tidy') tidy();
    if (a === 'pop' && S.active) popOut(S.active);
    if (a === 'split') $('#splitBtn').click();
    if (a === 'closetools') M.wins.slice().forEach(w => M.closeTool(w.k));
  });
  document.addEventListener('click', e => { if (!e.target.closest('#moreMenu,#moreBtn')) moreMenu(false); });

  /* ------------------------------------------------------------------ the ruler: see-through, on the problem */
  const RD = { fx: 0.5, fy: 0.72, fl: 0.62, a: 0 };
  let rp = Object.assign({}, RD, LS.get('a2:ruler', {}));
  function rulerG(L, H) {
    let g = `<rect x="0" y="0" width="${L}" height="${H}" rx="6" fill="rgba(255,214,90,.55)" stroke="#7a5a00" stroke-width="2"/>`;
    const n = 10, u = (L - 24) / n, fs = Math.max(11, Math.min(22, H * 0.3));
    for (let i = 0; i <= n * 4; i++) {
      const x = 12 + i * u / 4, big = i % 4 === 0;
      g += `<line x1="${x}" y1="0" x2="${x}" y2="${big ? H * 0.45 : i % 2 ? H * 0.18 : H * 0.28}" stroke="#3d2d00" stroke-width="${big ? 2 : 1.2}"/>`;
      if (big) g += `<text x="${x}" y="${H * 0.82}" text-anchor="middle" font-size="${fs}" font-family="Lexend" font-weight="700" fill="#3d2d00">${i / 4}</text>`;
    }
    return g;
  }
  M.TOOLS.ruler = {
    size: [560, 320],
    init() { return { src: 'A see-through ruler that sits on the problem' }; },
    ctl: () => '<button class="tbtn wide" data-act="stage">⤢ Put it on the problem</button>',
    act(st, a) { if (a === 'stage') setTimeout(() => toStage('ruler', 'overlay'), 0); },
    draw(st, w, hh) { const L = Math.max(120, Math.min(w - 40, 520)), H = Math.max(40, L * 0.13); return `<g transform="translate(${(w - L) / 2},${(hh - H) / 2})">${rulerG(L, H)}</g>`; },
    read: () => '<span class="sub">On the problem: drag to move, ↻ to turn, ✕ to put it away.</span>',
  };
  function ovlLayout(anim) {
    const el = $('#ruler'), on = S.stage === 'ruler' && edgeOf('ruler') === 'overlay' && !!winK('ruler');
    el.classList.toggle('on', on);
    if (!on || !M.surf[M.st.view] || !M.surf[M.st.view].T) return;
    const P = M.problemScreenRect(), L = Math.max(160, rp.fl * P.w), H = Math.max(48, L * 0.11);
    el.classList.toggle('anim', !!anim);
    Object.assign(el.style, { left: P.x + rp.fx * P.w - L / 2 + 'px', top: P.y + rp.fy * P.h - H / 2 + 'px', width: L + 'px', height: H + 'px', transform: `rotate(${rp.a}deg)` });
    $$('.ovb', el).forEach(b => { b.style.transform = `rotate(${-rp.a}deg)`; }); // the button icons stay upright
    const svg = $('svg', el);
    svg.setAttribute('viewBox', `0 0 ${L} ${H}`);
    svg.innerHTML = rulerG(L, H);
  }
  (function () {
    const el = $('#ruler'); let d = null;
    el.addEventListener('pointerdown', e => {
      const b = e.target.closest('[data-rl]');
      if (b && b.dataset.rl !== 'rot') return;
      e.stopPropagation();
      const P = M.problemScreenRect(), r = el.getBoundingClientRect();
      d = { rot: !!b, sx: e.clientX, sy: e.clientY, fx: rp.fx, fy: rp.fy, P, cx: r.left + r.width / 2, cy: r.top + r.height / 2, a0: rp.a };
      if (d.rot) d.p0 = Math.atan2(e.clientY - d.cy, e.clientX - d.cx) * 180 / Math.PI;
      el.setPointerCapture(e.pointerId); el.classList.remove('anim');
    });
    el.addEventListener('pointermove', e => {
      if (!d) return;
      if (d.rot) {
        let a = d.a0 + Math.atan2(e.clientY - d.cy, e.clientX - d.cx) * 180 / Math.PI - d.p0;
        const s = Math.round(a / 15) * 15; if (Math.abs(a - s) < 4) a = s;
        rp.a = Math.round(a * 10) / 10;
      } else { rp.fx = d.fx + (e.clientX - d.sx) / d.P.w; rp.fy = d.fy + (e.clientY - d.sy) / d.P.h; }
      ovlLayout(false);
    });
    const up = () => { if (!d) return; d = null; LS.set('a2:ruler', rp); };
    el.addEventListener('pointerup', up); el.addEventListener('pointercancel', up);
    el.addEventListener('click', e => {
      const b = e.target.closest('[data-rl]'); if (!b) return;
      if (b.dataset.rl === 'x') M.closeTool('ruler');
      if (b.dataset.rl === 'tuck') bringIn('tool:ruler');
    });
  })();
  M.on('fit', () => ovlLayout(M.camAnim));
  M.on('view', () => requestAnimationFrame(() => ovlLayout(true)));

  /* ------------------------------------------------------------------ camera column: slide boxes, or page moves */
  function camHTML() {
    if (M.st.view === 'slides') {
      const cells = M.P().cells || [];
      return `<button class="ib ${M.st.cell == null ? 'on' : ''}" data-cam="slide" title="Whole slide" aria-label="Whole slide">⤢<small>Slide</small></button><hr>` +
        cells.map((c, i) => `<button class="ib cellb ${M.st.cell === i ? 'on' : ''}" data-cell="${i}" title="Focus ${esc(c.label)}" aria-label="Focus ${esc(c.label)}">${esc(c.label.split(' ').pop())}</button>`).join('');
    }
    const pi = M.pageInfo();
    return `<button class="ib" data-cam="in" title="Zoom in" aria-label="Zoom in">＋</button>
      <button class="ib" data-cam="out" title="Zoom out" aria-label="Zoom out">−</button><hr>
      <button class="ib ${M.st.free ? '' : 'on'}" data-cam="focus" title="Focus the problem" aria-label="Focus the problem">⊙<small>Focus</small></button>
      <button class="ib" data-cam="page" title="Whole page (then move it freely)" aria-label="Whole page">⤢<small>Page</small></button><hr>
      <button class="ib" data-cam="up" title="Page up" aria-label="Page up" ${pi.pg === 0 ? 'disabled' : ''}>⇞</button>
      <div class="pg">p. ${pi.pg + 1}/${pi.n}</div>
      <button class="ib" data-cam="down" title="Page down" aria-label="Page down" ${pi.pg >= pi.n - 1 ? 'disabled' : ''}>⇟</button>`;
  }
  $('#cam').addEventListener('click', e => {
    const c = e.target.closest('[data-cell]'); if (c) return M.focusCell(+c.dataset.cell);
    const b = e.target.closest('[data-cam]'); if (!b) return;
    ({ in: () => M.zoomBy(1.25), out: () => M.zoomBy(0.8), focus: () => M.focus(), page: () => M.wholePage(), up: () => M.pageBy(-1), down: () => M.pageBy(1), slide: () => M.wholeSlide() })[b.dataset.cam]();
  });
  let camT;
  function camState() {
    mainEl.classList.toggle('free', !!M.st.free);
    $('#cam').innerHTML = camHTML();
    const p = M.P(), c = M.st.cell != null && (p.cells || [])[M.st.cell];
    $('#pos').innerHTML = `${esc(c ? c.label : p.label)}<small>${M.st.prob + 1} of ${M.L().problems.length}</small>`;
  }
  M.on('cam', () => { camState(); renderContents(); });
  M.on('cell', () => { camState(); renderContents(); layoutStage(true); });
  M.on('fit', () => { clearTimeout(camT); camT = setTimeout(camState, 80); });

  // the stage never scrolls (a focus() or a click near an edge could nudge an overflow:hidden box)
  [mainEl, $('#ovl')].forEach(el => el.addEventListener('scroll', () => { el.scrollTop = 0; el.scrollLeft = 0; }));

  /* ------------------------------------------------------------------ start */
  M.start({
    viewport: $('#vp'),
    probTransition: 'slide',
    maxTools: 9,
    freeCam: true,
    cellStep: true,
    dockHost,
    dockZone,
    floatBounds: bounds,
    defaultFloat: w => defaultRect(w.T.size),
    layoutTools: () => syncTools(),
    obstacles: () => $$('.dkf'),
  });

  // each lesson remembers its deck (tabs, which are out or tucked, width, fold, split, the tool on the stage)
  function restoreDeck() {
    quiet++;
    try {
      const st = LS.get(KEY(), null) || { tabs: [], active: 'guide' };
      M.wins.slice().forEach(w => M.closeTool(w.k, true));
      $$('.dkf').forEach(c => c.remove()); $$('.pane').forEach(p => p.remove()); pinsEl.innerHTML = ''; scrollEl.innerHTML = '';
      S.tabs = []; S.stage = null;
      Object.assign(S, { split: !!st.split, collapsed: !!st.collapsed, width: st.width || null });
      PINNED.forEach(id => { S.tabs.push({ id }); pane(id); });
      st.tabs.forEach(t => {
        if (!isTool(t.id)) { const x = tab(t.id); if (x && t.f) floatDoc(t.id); else if (x) x.tucked = !!t.t; return; }
        const k = kOf(t.id), spec = M.bestFor(k) || { k };
        M.openTool(spec, { quiet: true, floating: t.f });
        const x = tab(t.id); if (x && !t.f) x.tucked = !!t.t;
      });
      if ('stage' in st) {
        if (st.stage && winK(st.stage) && winK(st.stage).docked && S.stage !== st.stage) toStage(st.stage);
        else if (!st.stage && S.stage) tuck(S.stage);
      }
      st.tabs.forEach(t => { const x = tab(t.id); if (x && !isOut(x)) x.tucked = !!t.t; });
      S.active = st.active; S.second = st.second;
      fixActive(); render(); layoutStage(false);
    } finally { quiet--; }
  }
  const setLesson0 = M.setLesson;
  M.setLesson = function (i, p = 0) {
    if (i === M.st.lesson && M.surf.slides) return setLesson0(i, p);
    save(); quiet++;
    try { setLesson0(i, p); } finally { quiet--; }
  };
  M.on('lesson', restoreDeck);

  M.on('problem', p => {
    const L = M.L();
    $('#lt').textContent = L.title; $('#lg').textContent = `${L.grade} · ${L.ican}`;
    barBest();
    $('#prev').disabled = M.st.prob === 0 && M.st.cell == null; $('#next').disabled = M.st.prob === L.problems.length - 1 && !((p.cells || []).length && (M.st.cell == null || M.st.cell < p.cells.length - 1));
    renderGuide(); renderSupport(); renderContents();
    toolsPop(false);
    camState();
    render();
    requestAnimationFrame(() => ovlLayout(true));
  });
  function barBest() { $('#barBest').innerHTML = view().best.filter(t => M.tool(t.k).status !== 'planned').slice(0, 2).map((t, i) => M.toolBtn(t, i + 1)).join(''); }
  M.on('cell', () => { renderGuide(); renderSupport(); barBest(); toolsPop(false); });
  M.on('cell', () => { const L = M.L(), p = M.P(); $('#prev').disabled = M.st.prob === 0 && M.st.cell == null; $('#next').disabled = M.st.prob === L.problems.length - 1 && !((p.cells || []).length && (M.st.cell == null || M.st.cell < p.cells.length - 1)); });
  M.on('view', v => { $$('#views button').forEach(b => b.classList.toggle('on', b.dataset.v === v)); layoutStage(true); camState(); renderContents(); });
  M.on('ink', m => { $$('[data-ink]').forEach(b => b.classList.toggle('on', b.dataset.ink === m)); penPop(); });
  M.on('resize', () => { $$('.dkf').forEach(c => cardRect(c, c._r)); render(); layoutStage(false); penPop(); });

  $('#views').addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (b) M.setView(b.dataset.v); });
  $('#prev').onclick = () => M.prev(); $('#next').onclick = () => M.next();
  $('#undo').onclick = M.undo;
  $('#clTeach').addEventListener('click', e => { const b = e.target.closest('[data-ink]'); if (b) M.setInk(M.st.ink === b.dataset.ink && b.dataset.ink !== 'pointer' ? 'pointer' : b.dataset.ink); });

  function penPop() {
    const pop = $('#penPop'), m = M.st.ink, cl = $('#clTeach').getBoundingClientRect();
    if (m === 'pen') pop.innerHTML = M.PEN_COLORS.map(c => `<button class="sw ${M.st.pen.color === c ? 'on' : ''}" data-c="${c}" style="background:${c}" aria-label="colour"></button>`).join('') +
      [4, 6, 10].map(s => `<button class="sz ${M.st.pen.size === s ? 'on' : ''}" data-s="${s}" aria-label="size"><i style="width:${s * 2}px;height:${s * 2}px"></i></button>`).join('') +
      '<button class="ib" data-clear title="Clear ink" aria-label="Clear">🗑</button><span class="hint">Two fingers move the page</span>';
    else if (m === 'magic') pop.innerHTML = M.MAGIC_COLORS.map(c => `<button class="sw ${M.st.mg === c ? 'on' : ''}" data-m="${c}" style="background:${c}" aria-label="magic colour"></button>`).join('') + '<span class="hint">Tap part of a picture</span>';
    else if (m === 'answer') pop.innerHTML = '<span class="hint" style="font-size:16px">✨ Tap an answer box to show its answer. Tap again to hide.</span>';
    else if (m === 'hl' || m === 'erase') pop.innerHTML = `<button class="ib" data-clear title="Clear ink" aria-label="Clear">🗑</button><span class="hint">${m === 'erase' ? 'Tap a line to rub it out' : 'Highlighter'}</span>`;
    pop.style.left = Math.max(8, cl.left) + 'px';
    const on = m !== 'pointer';
    pop.classList.toggle('on', on);
    const off = on ? 84 : 0;
    if (off !== penOff) { penOff = off; layoutStage(true); }
  }
  $('#penPop').addEventListener('click', e => {
    const c = e.target.closest('[data-c]'), s = e.target.closest('[data-s]'), mg = e.target.closest('[data-m]');
    if (c) M.st.pen.color = c.dataset.c;
    if (s) M.st.pen.size = +s.dataset.s;
    if (mg) M.st.mg = mg.dataset.m;
    if (e.target.closest('[data-clear]')) M.clearInk();
    penPop();
  });
  const PLACE_LBL = { tab: 'in a tab', band: 'band', split: 'split', overlay: 'on the problem' };
  function toolsPop(show) {
    const pop = $('#toolsPop'), p = view();
    if (show) {
      const btn = t => M.toolBtn(t, 0).replace(/<\/button>\s*$/, `<span class="pl">${PLACE_LBL[catPlace(t.k)]}</span></button>`);
      const others = Object.keys(M.D.tools).filter(k => !p.best.concat(p.support).some(t => t.k === k) && M.D.tools[k].status !== 'planned');
      pop.innerHTML = `<h6>★ Best for ${esc(p.label)}</h6>${M.bestHTML(p)}<h6>Support card</h6>${btn(p.support[0])}${btn(p.support[1])}<h6>More tools</h6>${others.map(k => btn({ k })).join('')}`;
    }
    pop.classList.toggle('on', !!show);
  }
  $('#allTools').onclick = e => { e.stopPropagation(); toolsPop(!$('#toolsPop').classList.contains('on')); };
  document.addEventListener('click', e => {
    if (!e.target.closest('#toolsPop,#allTools,[data-mm=tools]')) toolsPop(false);
    else if (e.target.closest('#toolsPop [data-tool]')) setTimeout(() => toolsPop(false), 0);
  });
  const drawer = on => { $('#drawer').classList.toggle('on', on); $('#scrim').classList.toggle('on', on); };
  $('#menuBtn').onclick = () => { renderContents(); drawer(true); };
  $('#drawerX').onclick = () => drawer(false); $('#scrim').onclick = () => drawer(false);
  M.on('nav', () => drawer(false));
  M.on('escape', () => { drawer(false); toolsPop(false); moreMenu(false); });
  document.addEventListener('click', e => { if (e.target.closest('#drawer [data-cmd]')) drawer(false); });
})();
