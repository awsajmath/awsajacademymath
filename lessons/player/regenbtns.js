/* Regenerate buttons on the lesson problems (Tim, 5 Dec: "the regenerate, practice and the other buttons should be on
   the problem on both PDF and slides").
   Each lesson problem the Regenerate engine (lessons/regen/regen.js) can make again gets a small cluster of icon buttons
   in its corner: Easier, Same (a new version), Harder, Practice page, Feedback. Which problems, and with what engine
   params: lessons/player/regen_matches.json (built by build_regen_matches.py from lessons/regen/coverage*.py).
     Slides: a box on a Check or Exit slide, a You Do list row: in the box's top-right corner (the box's own content
       keeps clear of it); a one-problem slide (I Do, We Do, Extra Practice): a column at the slide's top-right, under
       the title bar, in the slide's side margin. Where it would still touch the problem's words, picture or answer box,
       it folds to one button that opens the five.
     PDF (the player's sheet view): the same cluster on each sheet problem that is a matched slide problem (data-q).
   Easier / Same / Harder show a generated problem big (the player's big view, #ydpop, with its own pen ink; in the PDF
   view an overlay with the same look over the sheet); its version code shows small; Easier / Harder there step from the
   problem shown. Practice page: 8 problems, easy to hard, and a key, in a new tab with Print. Feedback: the player's
   feedback dialog about this problem. Buttons are at least 44 x 44 px on screen at any zoom; they never print.
   More > "Problem buttons" hides or shows them (remembered on this device: localStorage awsajPlayer:regenBtns).
   The engine (about 540 KB) loads on the first tap only. Drawing a problem: regenview.js (ported from the engine demo). */
(function () {
  'use strict';
  if (window.AwsajRegen) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  const L = window.LESSON || {};
  const LSK = 'awsajPlayer:regenBtns';
  const R = window.AwsajRegen = { ready: false, list: [], clusters: [] };
  const lsGet = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const lsSet = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };
  let on = lsGet(LSK) !== 'off';
  const root = document.documentElement;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const TOUCH = 46;                                // screen px per button (44 px is the least for a touch target)

  /* ---------------------------------------------------------------- icons: Lucide (vendor/lucide.js); the ones it lacks, from lucide-static 1.83.0 (ISC) */
  const OWN = {
    'chevrons-down': '<path d="m7 6 5 5 5-5"/><path d="m7 13 5 5 5-5"/>',
    'chevrons-up': '<path d="m17 11-5-5-5 5"/><path d="m17 18-5-5-5 5"/>',
    'refresh-cw': '<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>',
    'file-plus': '<path d="M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z"/><path d="M14 2v5a1 1 0 0 0 1 1h5"/><path d="M9 15h6"/><path d="M12 18v-6"/>',
    'wand-sparkles': '<path d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72"/><path d="m14 7 3 3"/><path d="M5 6v4"/><path d="M19 14v4"/><path d="M10 2v2"/><path d="M7 8H3"/><path d="M21 16h-4"/><path d="M11 3H9"/>'
  };
  const icon = n => { const I = window.AwsajIcons; if (I && I.has && I.has(n)) return I.svg(n, { cls: 'lu' });
    return `<svg class="lu" data-lu="${n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${OWN[n] || ''}</svg>`; };
  const BTN = {
    easier: { ic: 'chevrons-down', word: 'Easier', tip: 'Easier: a new problem like this one, a step easier' },
    same: { ic: 'refresh-cw', word: 'Same', tip: 'Same: a new version of this problem (new numbers, same kind)' },
    harder: { ic: 'chevrons-up', word: 'Harder', tip: 'Harder: a new problem like this one, a step harder' },
    practice: { ic: 'file-plus', word: 'Practice', tip: 'Practice page: 8 problems like this one, easy to hard, with a key, to print' },
    feedback: { ic: 'message-square', word: 'Feedback', tip: 'Feedback on this problem' },
    more: { ic: 'wand-sparkles', word: 'New', tip: 'New problems like this one: Easier, Same, Harder, Practice page, Feedback' }
  };
  const btnHTML = (k, extra) => `<button type="button" class="rgb-b rgb-${k}" data-rg="${k}" title="${esc(BTN[k].tip)}" aria-label="${esc(BTN[k].tip)}"${extra || ''}>${icon(BTN[k].ic)}<span class="rgb-c">${BTN[k].word}</span></button>`;

  /* ---------------------------------------------------------------- the engine: loaded on the first tap */
  const ENGINE = ['pictures/objects.js', 'regen.js', 'banks/banks.js', 'types/truefalse.js', 'types/tiny.js', 'types/match.js', 'types/sort.js', 'types/estimate.js', 'types/story.js', 'types/check.js'];
  const STRANDS = ['strands/addsub.js', 'strands/multdiv.js', 'strands/fractions.js', 'strands/grade6.js'];
  const loadScript = src => new Promise(res => { const s = document.createElement('script'); s.src = src; s.onload = () => res(true); s.onerror = () => res(false); document.head.appendChild(s); });
  let engineP = null;
  function engine() {
    if (engineP) return engineP;
    engineP = (async () => {
      if (!document.querySelector('link[href*="regenview.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'regenview.css'; document.head.appendChild(l); }
      if (!window.AwsajRegenView) await loadScript(DIR + 'regenview.js');
      for (const f of ENGINE) await loadScript(DIR + '../regen/' + f);
      if (!window.Regen) throw new Error('The problem maker did not load.');
      const cpv = new Set(Object.keys(window.Regen.TYPES));
      for (const f of STRANDS) await loadScript(DIR + '../regen/' + f);
      Object.keys(window.Regen.TYPES).forEach(t => { if (!cpv.has(t)) window.AwsajRegenView.strand(t, true); });
      await loadScript(DIR + '../regen/ladder.js');               // the difficulty ladders (Level n of N)
      return window.Regen;
    })();
    return engineP;
  }

  /* ---------------------------------------------------------------- where each match is on the page (build_regen_matches.py page_slots does the same) */
  let P, GP = L.guideProblems || {}, SPECS = [];
  const QK = { warm: 'warm', prereq: 'pre', ido: 'ido', wedo: 'wedo', youdo: 'youdo', exit: 'exit' };
  function places() {
    const secs = P.slides, at = {};
    const bar = s => { const b = s.querySelector(':scope > .bar'); return b ? b.textContent.trim() : ''; };
    const keys = p => Object.keys(GP).filter(k => k.startsWith(p + '-')).map(k => +k.split('-')[1]).sort((a, b) => a - b);
    const num = (k, pre) => { const m = new RegExp('^' + pre + ' (\\d+)').exec((GP[k] || {}).label || ''); return m ? +m[1] - 1 : -1; };
    const sl = (sec, extra) => secs.filter(s => s.dataset.sec === sec && (!extra || extra(s)));
    // Warm-up: the first warm-up slide's 4 boxes (warm-0 .. warm-3), like a Check box (Tim, 5 Dec: "like the rest of the lesson")
    const wu = sl('Warm-up', s => s.querySelector('.w4grid') && !s.querySelector('.aval'))[0];
    (wu ? [...wu.querySelectorAll('.w4grid > .wcell')] : []).forEach((c, i) => { at['warm-' + i] = { el: c, kind: 'cell' }; });
    const chk = sl('Check', s => s.querySelector('.ccell') && !s.querySelector('.aval'))[0];
    const cells = chk ? [...chk.querySelectorAll('.cgrid > .ccell')] : [], pre = keys('pre');
    if (cells.length && cells.length === pre.length) pre.forEach((n, i) => { at['prereq-' + n] = { el: cells[i], kind: 'cell' }; });
    [['ido', 'I Do'], ['wedo', 'We Do']].forEach(([part, sec]) => {
      const ss = sl(sec, s => s.querySelector(':scope > .badge.pb')), ks = keys(part);
      if (ss.length === ks.length) ks.forEach((n, i) => { at[part + '-' + n] = { el: ss[i], kind: 'slide' }; });
    });
    const yl = sl('You Do', s => s.querySelector('.ylist') && !s.querySelector('.ylist.ans'))[0];
    const lis = yl ? [...yl.querySelectorAll('.ylist > li')] : [];
    const single = sl('You Do', s => s.querySelector(':scope > .badge.pb') && !/^Extra Practice/.test(bar(s)));
    const yd = Object.keys(GP).filter(k => k.startsWith('youdo-') && /^You Do \d+/.test(GP[k].label));
    yd.forEach(k => { const i = num(k, 'You Do'), key = 'youdo-' + k.split('-')[1];
      if (lis.length === yd.length) at[key] = { el: lis[i], kind: 'row' }; else if (single.length === yd.length) at[key] = { el: single[i], kind: 'slide' }; });
    const ex = Object.keys(GP).filter(k => k.startsWith('exit-') && /^Exit \d+/.test(GP[k].label));
    const es = sl('Exit')[0], eb = es ? [...es.querySelectorAll('.egrid > .ecell')] : [];
    if (eb.length === ex.length) ex.forEach(k => { at['exit-' + k.split('-')[1]] = { el: eb[num(k, 'Exit')], kind: 'cell' }; });
    const extra = sl('You Do', s => /^Extra Practice/.test(bar(s)));
    const xp = Object.keys(GP).filter(k => /^Extra Practice \d+/.test(GP[k].label));
    if (extra.length === xp.length) xp.forEach(k => { const part = k.split('-')[0];
      if (part === 'youdo' || part === 'exit') at[part + '-' + k.split('-')[1]] = { el: extra[num(k, 'Extra Practice')], kind: 'slide' }; });
    return at;
  }

  /* ---------------------------------------------------------------- the clusters */
  function makeCluster(m, kind) {
    const el = document.createElement('div');
    el.className = 'rgb rgb-' + kind; el.setAttribute('role', 'group'); el.setAttribute('aria-label', 'New problems like this one');
    el.dataset.q = m.q;
    const ks = ['easier', 'same', 'harder', 'practice', 'feedback'].filter(k => !(k === 'easier' && m.hide.includes('e')) && !(k === 'harder' && m.hide.includes('h')));
    el.innerHTML = btnHTML('more', ' aria-expanded="false"') + '<div class="rgb-all">' + ks.map(k => btnHTML(k)).join('') + '</div>';
    el._m = m;
    // a tap here is never a tap on the problem (which opens it big) or on the sheet (which picks a problem)
    ['pointerdown', 'mousedown', 'touchstart'].forEach(t => el.addEventListener(t, e => e.stopPropagation(), { passive: true }));
    el.addEventListener('click', e => {
      e.stopPropagation(); e.preventDefault();
      const b = e.target.closest('[data-rg]'); if (!b) return;
      const k = b.dataset.rg;
      if (k === 'more') { const o = !el.classList.contains('open'); closeMenus(); el.classList.toggle('open', o); b.setAttribute('aria-expanded', String(o)); return; }
      closeMenus(); act(m, k);
    });
    return el;
  }
  const closeMenus = () => document.querySelectorAll('.rgb.open').forEach(c => { c.classList.remove('open'); const b = c.querySelector('.rgb-more'); if (b) b.setAttribute('aria-expanded', 'false'); });
  document.addEventListener('pointerdown', e => { if (!e.target.closest || !e.target.closest('.rgb.open')) closeMenus(); }, true);

  // the size of one local px on screen: buttons stay TOUCH px on screen whatever the slide's scale, A+ zoom or list zoom
  function sizeCluster(c) {
    const r = [...c.querySelectorAll('.rgb-b')].map(b => b.getBoundingClientRect()).find(x => x.width > 0); if (!r) return false;
    // the button's width on screen against its width in its own px (46 x --rgu): works with transforms and CSS zoom alike
    const u0 = +getComputedStyle(c).getPropertyValue('--rgu') || 1, s = r.width / (TOUCH * u0) || 1;
    const u = Math.max(0.3, Math.min(8, 1 / s));
    if (Math.abs(u - u0) / u0 < 0.03) return false;
    c.style.setProperty('--rgu', u.toFixed(4)); return true;
  }

  // what the problem shows: text lines, pictures, answer boxes (the cluster must not cover any of them)
  const CONTENT = 'img, svg, canvas, .sbox, .jbox, .kd, td, th, .sfrac, input';
  function contentRects(host, skip) {
    const out = [], add = r => { if (r.width > 1 && r.height > 1) out.push(r); };
    const doc = host.ownerDocument, tw = doc.createTreeWalker(host, NodeFilter.SHOW_TEXT);
    const hidden = e => e.closest('.rgb, template, .answer, style, script, #ydpop, #ydhead, .fillwork');
    for (let n = tw.nextNode(); n; n = tw.nextNode()) {
      if (!n.nodeValue.trim()) continue; const p = n.parentElement; if (!p || hidden(p) || p.closest('svg')) continue;
      const rg = doc.createRange(); rg.selectNodeContents(n); [...rg.getClientRects()].forEach(add);
    }
    host.querySelectorAll(CONTENT).forEach(e => { if (hidden(e) || (e.tagName.toLowerCase() === 'svg' && e.parentElement.closest('svg')) || (skip && skip(e))) return;
      if (getComputedStyle(e).visibility === 'hidden') return; add(e.getBoundingClientRect()); });
    return out;
  }
  const hits = (a, list, pad) => list.filter(r => a.left < r.right + pad && a.right > r.left - pad && a.top < r.bottom + pad && a.bottom > r.top - pad);
  // slides: does the cluster touch its problem? (-> folded, and checked again)
  function overlapSlide(c) {
    const host = c._host; if (!host || !c.offsetParent) return [];
    const parts = [...c.querySelectorAll(':scope > .rgb-b:not([hidden]), :scope > .rgb-all')].filter(x => getComputedStyle(x).display !== 'none').map(x => x.getBoundingClientRect());
    const list = contentRects(host);
    // a column taller than its box (a warm-up or Check box) runs into the next box: that counts as touching too
    const hb = host.getBoundingClientRect(), out = c._m && c._m.slide && c._m.slide.kind === 'cell' ? parts.filter(r => r.bottom > hb.bottom + 2) : [];
    return parts.reduce((a, r) => a.concat(hits(r, list, 2)), out);
  }

  /* slides */
  function placeSlides() {
    const at = places();
    R.list.forEach(m => {
      const p = at[m.q.replace(/^pre-/, 'prereq-')]; m.slide = p || null; if (!p || !p.el) return;
      const c = makeCluster(m, p.kind); c._host = p.el; m.cl = c;
      p.el.appendChild(c);
      p.el.classList.add('rgon', 'rgon-' + p.kind);
      R.clusters.push(c);
    });
    R.placed = R.clusters.length;
  }
  // the title bar's bottom and the "I can" strip (stems.js): the column starts under them
  function slideTop(sec) {
    const v = parseFloat(sec.style.getPropertyValue('--st-top'));
    if (v && root.classList.contains('stems') && sec.classList.contains('st')) return v;
    const b = sec.querySelector(':scope > .bar'); return b ? b.offsetTop + b.offsetHeight + 14 : 40;
  }
  // a cluster on the slide shown now: its size, its room (the box's content keeps clear of it), folded if it still touches
  let refitT = 0;
  function layoutCurrent() {
    if (!P || !on) return;
    const sec = P.slides[P.nav.cur()]; if (!sec || P.nav.mode() !== 'slides') return;
    let changed = false;
    sec.querySelectorAll('.rgb').forEach(c => {
      if (sizeCluster(c)) changed = true;
      const u = +c.style.getPropertyValue('--rgu') || 1, host = c._host, kind = c._m.slide.kind;
      const bw = TOUCH * u;                          // one button, in the slide's px
      if (kind === 'slide') {
        const top = slideTop(sec) + 'px'; if (c.style.top !== top) c.style.top = top;
        const want = Math.max(110, Math.round(bw + 24)) + 'px';
        if (sec.style.getPropertyValue('--rgr') !== want) { sec.style.setProperty('--rgr', want); changed = true; }
      } else if (kind === 'cell') {
        const want = Math.round(bw + 20 * u) + "px";
        if (host.style.getPropertyValue('--rgw') !== want) { host.style.setProperty('--rgw', want); changed = true; }
      }
    });
    if (changed) { clearTimeout(refitT); refitT = setTimeout(() => { try { P.refit(); } catch (e) { } checkFold(sec); }, 60); }
    else checkFold(sec);
  }
  function checkFold(sec) {
    sec.querySelectorAll('.rgb').forEach(c => {
      if (c.classList.contains('open')) return;
      let ov = overlapSlide(c);
      if (ov.length && !c.classList.contains('rgb-fold')) { c.classList.add('rgb-fold'); ov = overlapSlide(c); }
      else if (!ov.length && c.classList.contains('rgb-fold') && !c._foldTried) {   // try unfolded again once (the room may have grown)
        c._foldTried = true; c.classList.remove('rgb-fold'); if (overlapSlide(c).length) c.classList.add('rgb-fold');
      }
      c.dataset.ov = ov.length ? String(ov.length) : '';
    });
  }

  /* PDF (sheet view): a cluster on each sheet problem (data-q) that is a matched slide problem */
  function placeSheet() {
    if (!on || P.nav.mode() !== 'sheet') return;
    const pages = P.sheetPages(), map = P.sheetMap || [], outs = new Map();
    R.list.forEach(m => {
      if (!m.slide) return;                        // only the problems that have their buttons on the slides
      const e = map.find(x => x.q === m.q && pages[x.p]); if (!e) return;
      const pg = pages[e.p].el;
      let c = m.sc;
      if (!c) { c = m.sc = makeCluster(m, 'sheet'); R.sheetClusters = (R.sheetClusters || []).concat(c);
        const w = c.querySelector('.rgb-more .rgb-c'); if (w) w.textContent = ((GP[m.q] || {}).label || 'New').replace(/\s*★+$/, '').replace(/^Extra Practice/, 'Extra'); }
      c._e = e;
      if (c.classList.contains('open')) return;
      sizeCluster(c);
      // placing it again moves it in the page (which would take the focus from a button in it, e.g. Steps after Close)
      const fo = c.contains(document.activeElement) ? document.activeElement : null;
      if (foldSheet(c, pg, e) === 'out') { if (!outs.has(pg)) outs.set(pg, []); outs.get(pg).push(c); }
      if (fo && document.activeElement !== fo) { try { fo.focus({ preventScroll: true }); } catch (x) { } }
    });
    // buttons beside the page: in the order of their problems, never on top of each other
    outs.forEach(list => { list.sort((a, b) => a._top - b._top); let y = -1e9;
      list.forEach(c => { const t = Math.max(c._top, y); c.style.top = t + 'px'; y = t + c.offsetHeight + 6; }); });
  }
  // the sheet problem's own content (inside its page frame) on screen
  function sheetContent(pg, e) {
    const f = pg.querySelector('iframe.hframe'), d = f && f.contentDocument; if (!d) return null;
    const host = [...d.querySelectorAll('[data-q]')].find(x => x.dataset.q === e.q); if (!host) return null;
    const fr = f.getBoundingClientRect(), k = fr.width / (f.offsetWidth || fr.width);
    return contentRects(host).map(r => ({ left: fr.left + r.left * k, right: fr.left + r.right * k, top: fr.top + r.top * k, bottom: fr.top + r.bottom * k }));
  }
  // in the problem's top-right corner: the five, else one button that opens them; where even that touches the
  // problem's words, picture or answer boxes (a small page), one button beside the page at the problem's top, named
  // for the problem ("Check C")
  function foldSheet(c, pg, e) {
    const top = e.t * pg.offsetHeight + 4;
    const inside = () => { if (c.parentElement !== pg) pg.appendChild(c);
      c.classList.remove('rgb-out'); c.style.left = ''; c.style.top = top + 'px'; c.style.right = `calc(${((1 - e.r) * 100).toFixed(3)}% + 4px)`; };
    const list = sheetContent(pg, e);
    c.classList.remove('rgb-fold'); inside();
    if (!list) { c.classList.add('rgb-fold'); c.dataset.ov = ''; return 'in'; }      // a PDF page (no text to check): one button
    const ov = () => [...c.querySelectorAll(':scope > .rgb-b, :scope > .rgb-all')].filter(x => getComputedStyle(x).display !== 'none')
      .reduce((a, x) => a.concat(hits(x.getBoundingClientRect(), list, 2)), []);
    let o = ov(); if (o.length) { c.classList.add('rgb-fold'); o = ov(); }
    if (o.length) {
      const box = document.getElementById('sheet').getBoundingClientRect(), pr = pg.getBoundingClientRect(), u = +c.style.getPropertyValue('--rgu') || 1;
      if (box.right - pr.right >= (TOUCH + 16) && pr.right > box.left) {
        // beside the page: in the page's own container (the page clips what sticks out of it)
        if (c.parentElement !== pg.parentElement) pg.parentElement.appendChild(c);
        c.classList.add('rgb-out'); c.style.right = ''; c.style.left = (pg.offsetLeft + pg.offsetWidth + 8 * u) + 'px'; c._top = pg.offsetTop + top;
        c.dataset.ov = ''; return 'out';
      }
    }
    c.dataset.ov = o.length ? String(o.length) : '';
    return 'in';
  }

  /* ---------------------------------------------------------------- the actions */
  const LEVEL = { easier: 'Easier', same: 'Same', harder: 'Harder' };
  function act(m, k) {
    if (k === 'feedback') return feedback(m);
    if (k === 'practice') return practice(m);
    show(m, k, m.lad ? null : m.tier);           // from the lesson problem: its own level
  }
  // the problem's ladder (lessons/regen/ladder.js): Prerequisite levels, its own type's levels, Enrichment levels
  function ladderOf(m, Rg) {
    if (!m.lad || !Rg.ladder) return null;
    if (!m.L) m.L = Rg.ladder.levels(m.type, m.params, m.lad, SPECS);
    return m.L;
  }
  const levelWords = (Ld, j) => 'Level ' + (j + 1) + ' of ' + Ld.levels.length;
  const levelLabel = (Ld, j) => { const x = Ld.levels[j]; return x.label || (j === Ld.at ? "this lesson's level" : ''); };
  function feedback(m) {
    const g = GP[m.q] || {};
    try { P.feedback({ type: 'problem', problem: { key: m.q, label: g.label || m.q, text: String(g.intro || '').replace(/<[^>]+>/g, '').slice(0, 240) } }); } catch (e) { }
  }
  const nextCode = m => { m.v = (m.v || 0) + 1; return 'v' + m.v; };
  // from: the ladder level (index) shown now, or the lesson's own level (null); without a ladder, the engine's tier
  async function show(m, level, from) {
    let p, Rg, Ld = null, j = null;
    try {
      Rg = await engine();
      Ld = ladderOf(m, Rg);
      if (Ld) {
        // Easier / Harder: exactly one level down or up the ladder; Same: a new problem at the level shown
        const j0 = from == null ? Ld.at : from;
        j = Math.max(0, Math.min(Ld.levels.length - 1, j0 + (level === 'easier' ? -1 : level === 'harder' ? 1 : 0)));
        p = Rg.ladder.problem(Ld.levels[j], nextCode(m));
      } else {
        const params = Object.assign({}, m.params); if (from != null) params.tier = from;
        p = Rg.generate(m.type, params, level, nextCode(m));
      }
    } catch (e) { return toast('This problem could not be made: ' + (e.message || e)); }
    m.shown = p; m.shownJ = j;
    const lv = Ld ? `${levelWords(Ld, j)}${levelLabel(Ld, j) ? ': ' + levelLabel(Ld, j) : ''}` : '';
    const card = document.createElement('div'); card.className = 'rgv';
    card.innerHTML = `<div class="rg-bar ${level}"><span>${LEVEL[level]} <small>${lv ? '<b class="rg-lvlw">' + esc(lv) + '</b> · ' : ''}${esc(p.gradeLabel)} · like ${esc((GP[m.q] || {}).label || 'this problem')}</small></span><span class="rg-code" title="Version code">${esc(p.code)}</span></div>` +
      `<div class="rg-body">${window.AwsajRegenView.problemHTML(p, { scale: 1, avail: 760 })}</div>`;
    card.dataset.type = p.type || m.type; card.dataset.level = level; card.dataset.code = p.code;
    if (Ld) { card.dataset.ladderLevel = String(j + 1); card.dataset.ladderCount = String(Ld.levels.length); card.dataset.ladderKind = Ld.levels[j].kind; }
    // the view's own buttons: step from the problem shown
    const tools = document.createElement('span'); tools.className = 'rgb rgb-head';
    const canE = Ld ? j > 0 : Rg.canEasier(p), canH = Ld ? j < Ld.levels.length - 1 : Rg.canHarder(p);
    tools.innerHTML = (canE ? btnHTML('easier') : '') + btnHTML('same') + (canH ? btnHTML('harder') : '') + btnHTML('practice');
    tools.addEventListener('click', e => { const b = e.target.closest('[data-rg]'); if (!b) return; e.stopPropagation();
      const k = b.dataset.rg; if (k === 'practice') return practice(m, Ld ? j : null, p); show(m, k, Ld ? j : p.tier); });
    if (m.part === 'warm' && R.warmSet) R.warmSet.put(m, p, j);       // a warm-up problem made again shows in the set (and prints)
    const title = `${LEVEL[level]} · ${p.code}`;
    if (P.nav.mode() === 'slides' && P.openGen) { P.openGen(card, title, tools); afterShow(card, () => { P.fitPop(); sizeCluster(tools); }); }
    else { overlay(card, title, tools); sizeCluster(tools); }
  }
  function afterShow(card, refit) {
    const go = () => { try { window.AwsajRegenView.fit(card); } catch (e) { } refit(); };
    go(); requestAnimationFrame(go);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go);
  }
  const toast = t => { try { P.nav.toast(t); } catch (e) { } };

  // the PDF view: the big view's look, over the sheet; the pen draws on it (its own ink, cleared for each new problem)
  let ov = null;
  function overlay(card, title, tools) {
    if (!ov) {
      ov = document.createElement('div'); ov.id = 'rgpop'; ov.hidden = true;
      ov.innerHTML = '<div class="rgp-head"><span class="rgp-t"></span><span class="rgp-n"><button type="button" class="rgp-x" title="Close (Esc)">' + icon('x') + '<span>Close</span></button></span></div><div class="rgp-b"><div class="rgp-i"></div></div><canvas class="rgp-ink"></canvas>';
      document.body.appendChild(ov);
      ov.querySelector('.rgp-x').onclick = () => closeOverlay();
      document.addEventListener('keydown', e => { if (e.key === 'Escape' && !ov.hidden) { closeOverlay(); e.stopPropagation(); } }, true);
      const cv = ov.querySelector('canvas'); ov._ink = [];
      const redraw = () => { try { P.inkApi.size(cv); P.inkApi.paint(cv, ov._ink); } catch (e) { } };
      ov._redraw = redraw;
      try { P.inkApi.bind(cv, () => ov._ink, l => { ov._ink = l; }, redraw, 1, () => { }); } catch (e) { }
      window.addEventListener('resize', () => { if (!ov.hidden) placeOverlay(); });
    }
    ov.querySelector('.rgp-t').textContent = title;
    const n = ov.querySelector('.rgp-n'); n.querySelectorAll('.rgb-head').forEach(x => x.remove()); n.prepend(tools);
    ov.querySelector('.rgp-i').replaceChildren(card);
    ov._ink = []; ov.hidden = false; document.body.classList.add('rgpopen');
    placeOverlay();
    afterShow(card, placeOverlay);
  }
  function placeOverlay() {
    const s = document.getElementById('sheet'), r = (s && s.getBoundingClientRect()) || { left: 0, top: 0, width: innerWidth, height: innerHeight };
    Object.assign(ov.style, { left: r.left + 'px', top: r.top + 'px', width: r.width + 'px', height: r.height + 'px' });
    const box = ov.querySelector('.rgp-b'), body = ov.querySelector('.rgp-i'), g = body.firstElementChild;
    if (g) { const k = Math.min(2.4, (box.clientWidth - 24) / g.offsetWidth, (box.clientHeight - 16) / g.offsetHeight);
      body.style.transform = `translate(${Math.max(0, (box.clientWidth - g.offsetWidth * k) / 2)}px, ${Math.max(0, (box.clientHeight - g.offsetHeight * k) / 2)}px) scale(${k})`; }
    const cv = ov.querySelector('canvas'); const cr = cv.getBoundingClientRect(); cv._lw = Math.max(1, Math.round(cr.width)); cv._lh = Math.max(1, Math.round(cr.height));
    ov._redraw();
  }
  function closeOverlay() { if (!ov) return; ov.hidden = true; document.body.classList.remove('rgpopen'); }

  // Practice page: 8 problems and its key, in a new tab with Print. With a ladder it is centred on the level shown (j; the
  // lesson's own level from the problem's buttons): 2 from the level below, 4 at it, 2 from the level above (Tim, 5 Dec:
  // "there is a mismatch in difficulty")
  async function practice(m, j, shown) {
    const w = window.open('', '_blank');          // opened on the tap itself (browsers block a later one)
    let pg, Ld = null, Rg;
    try {
      Rg = await engine(); Ld = ladderOf(m, Rg);
      const code = 'v' + ((m.pv = (m.pv || 0) + 1));
      if (Ld) { if (j == null) j = Ld.at; pg = Rg.ladder.page(Ld.levels, j, { count: 8 }, code); }
      else pg = Rg.practicePage([{ type: m.type, params: m.params }], { count: 8, level: 'mixed' }, code);
    }
    catch (e) { if (w) w.close(); return toast('The practice page could not be made: ' + (e.message || e)); }
    const V = window.AwsajRegenView, lvT = Ld ? Ld.levels[j].type : m.type, T = window.Regen.TYPES[lvT] || {};
    const meta = { title: T.label || 'Practice', sub: L.title || '', grade: (shown && shown.gradeLabel) || window.Regen.GRADE_LABEL[m.params.grade] || '' };
    if (Ld) { meta.level = levelWords(Ld, j); meta.levelLabel = levelLabel(Ld, j) ? meta.level + ': ' + levelLabel(Ld, j) : ''; }
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="${esc(DIR)}">
<title>Practice page · ${esc(L.title || '')}</title><link rel="stylesheet" href="regenview.css"><style>
html,body{margin:0;background:#eef1f5;font-family:Andika,sans-serif}
.rgpp-bar{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:10px 18px;background:#fff;border-bottom:1px solid #d6dce6;font:700 18px Lexend,Andika,sans-serif;color:#1F4E8C}
.rgpp-bar span{flex:1}.rgpp-bar small{font:400 14px Andika,sans-serif;color:#555}
.rgpp-bar button{font:700 18px Lexend,Andika,sans-serif;min-height:48px;padding:0 22px;border-radius:12px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.rg-pages{padding:16px}
@media print{.rgpp-bar{display:none}html,body{background:#fff}.rg-pages{display:block;padding:0}.rg-pagewrap{--s:1!important;box-shadow:none;page-break-after:always;break-after:page}@page{size:A4;margin:0}}
</style></head><body><div class="rgpp-bar"><span>Practice page <small>${meta.level ? esc(meta.level) + ' · ' : ''}${esc(meta.title)} · ${esc(meta.sub)} · ${esc(meta.grade)} · version ${esc(pg.code)}. Page 2 is the key.</small></span><button type="button" onclick="window.print()">Print</button></div>
<div class="rg-pages" id="pages" data-ladder-level="${Ld ? j + 1 : ''}" data-type="${esc(lvT)}">${V.pageHTML(pg, meta, false)}${V.pageHTML(pg, meta, true)}</div>
<script src="regenview.js"><\/script><script>
function fitAll(){var W=document.documentElement.clientWidth,H=innerHeight-110,s=Math.min(0.9,(W-60)/2/794,H/1123);if(W<900)s=Math.min(1,(W-40)/794);document.getElementById('pages').style.setProperty('--s',s.toFixed(3));AwsajRegenView.fit(document);}
fitAll();addEventListener('resize',fitAll);if(document.fonts)document.fonts.ready.then(fitAll);setTimeout(fitAll,300);setTimeout(fitAll,1200);
<\/script></body></html>`;
    if (w) { w.document.open(); w.document.write(html); w.document.close(); return; }
    toast('Allow pop-ups for this site to open the practice page.');
  }

  /* ---------------------------------------------------------------- the warm-up's whole set (Tim, 5 Dec, night:
     "Warm-ups: per problem AND whole set"). Each warm-up box keeps its own buttons (above); a bar in the warm-up slide's
     title bar makes a new fluency set: Easier / Harder move every problem one level along its own ladder, Same makes new
     numbers at the set's level, Lesson puts the lesson's own problems back. The set redraws the warm-up slide's boxes,
     the warm-up answers slide (the key) and the warm-up on the student sheet (the PDF view), so the player's Print prints
     exactly the set on screen, labelled with its level; Print set opens the set and its key as a page to print.
     A box made again on its own (its Easier / Same / Harder) shows in the set too. */
  const WS = R.warmSet = { k: 0, n: 0, cur: {}, el: null };
  const WBTN = {
    easier: { ic: 'chevrons-down', word: 'Easier', tip: 'Easier set: every warm-up problem one level easier' },
    same: { ic: 'refresh-cw', word: 'Same', tip: 'Same set: new numbers, every problem at the same level' },
    harder: { ic: 'chevrons-up', word: 'Harder', tip: 'Harder set: every warm-up problem one level harder' },
    print: { ic: 'printer', word: 'Print', tip: 'Print this warm-up set and its key' },
    reset: { ic: 'rotate-ccw', word: 'Lesson', tip: "Put the lesson's own warm-up back" }
  };
  OWN.printer = '<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>';
  OWN['rotate-ccw'] = '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>';
  const wbtn = k => `<button type="button" class="rgb-b rgb-${k === 'print' ? 'practice' : k === 'reset' ? 'feedback' : k}" data-ws="${k}" title="${esc(WBTN[k].tip)}" aria-label="${esc(WBTN[k].tip)}">${icon(WBTN[k].ic)}<span class="rgb-c">${WBTN[k].word}</span></button>`;
  const warmItems = () => R.list.filter(m => m.part === 'warm' && m.slide && m.slide.el);
  // the set's name: "Lesson set", "Harder set: each problem 1 level up", "Same level, new numbers" ...
  function setName() {
    const own = Object.keys(WS.cur).length;
    if (!own) return 'Lesson set';
    if (!WS.made) return own + ' problem' + (own > 1 ? 's' : '') + ' made again';
    const a = Math.abs(WS.k), lv = a + ' level' + (a > 1 ? 's' : '');
    return (WS.k < 0 ? 'Easier set: each problem ' + lv + ' down' : WS.k > 0 ? 'Harder set: each problem ' + lv + ' up' : 'Same level, new numbers') + ' · set ' + WS.n;
  }
  function warmStart() {
    const ws = warmItems(); if (!ws.length) return;
    const sec = ws[0].slide.el.closest('section'), bar = sec && sec.querySelector(':scope > .bar'); if (!bar) return;
    const g = WS.el = document.createElement('span');
    g.className = 'rgw'; g.setAttribute('role', 'group'); g.setAttribute('aria-label', 'The whole warm-up set');
    g.innerHTML = `<span class="rgw-t">Whole set<b class="rgw-lvl" aria-live="polite">Lesson set</b></span>` + ['easier', 'same', 'harder', 'print', 'reset'].map(wbtn).join('');
    ['pointerdown', 'mousedown', 'touchstart'].forEach(t => g.addEventListener(t, e => e.stopPropagation(), { passive: true }));
    g.addEventListener('click', e => { e.stopPropagation(); e.preventDefault(); const b = e.target.closest('[data-ws]'); if (b) warmSet(b.dataset.ws); });
    bar.insertBefore(g, bar.querySelector(':scope > small'));
    sec.classList.add('rgw-on');
    window.addEventListener('beforeprint', () => fitSheetWarm(true));
    window.addEventListener('afterprint', () => fitSheetWarm());
  }
  async function warmSet(k) {
    if (k === 'print') return printSet();
    let Rg; try { Rg = await engine(); } catch (e) { return toast('The problem maker did not load.'); }
    if (k === 'reset') { WS.k = 0; WS.made = false; const old = WS.cur; WS.cur = {}; Object.keys(old).forEach(q => drawWarm(q)); return labelSet(); }
    const nk = WS.k + (k === 'easier' ? -1 : k === 'harder' ? 1 : 0), code = 'v' + (9000 + WS.n + 1), made = {};   // the set's version: v9001, v9002 ...
    let moved = 0;
    for (const m of warmItems()) {
      const Ld = ladderOf(m, Rg);
      try {
        if (Ld) {
          const j = Math.max(0, Math.min(Ld.levels.length - 1, Ld.at + nk)); if (j !== Ld.at + nk) continue;
          made[m.q] = { p: Rg.ladder.problem(Ld.levels[j], code), j, Ld }; moved++;
        } else if (!nk) { made[m.q] = { p: Rg.generate(m.type, m.params, 'same', code), j: null }; moved++; }
      } catch (e) { console.warn('warm-up set: ' + m.q + ': ' + (e.message || e)); }
    }
    if (!moved) return toast(nk < WS.k ? 'The warm-up is at its easiest.' : nk > WS.k ? 'The warm-up is at its hardest.' : 'This warm-up could not be made again.');
    WS.k = nk; WS.n++; WS.made = true;
    const old = WS.cur; WS.cur = made;
    new Set(Object.keys(old).concat(Object.keys(made))).forEach(q => drawWarm(q));
    labelSet();
  }
  // a box made again on its own: it shows in the set (on the slide, the answers slide and the sheet)
  WS.put = (m, p, j) => { WS.cur[m.q] = { p, j, Ld: m.L || null }; drawWarm(m.q); labelSet(); };
  function labelSet() {
    if (!WS.el) return;
    const t = setName(); WS.el.querySelector('.rgw-lvl').textContent = t; WS.el.dataset.k = String(WS.k);
    const sec = WS.el.closest('section'); if (sec) sec.dataset.warmSet = Object.keys(WS.cur).length ? t : '';
    fitSheetWarm();
  }
  const answersCells = () => { const s = P.slides.find(x => x.dataset.sec === 'Warm-up' && x.querySelector('.w4ans')); return s ? [...s.querySelectorAll('.w4ans > .acell')] : []; };
  // one box: the new problem in place of the lesson's (the box's number and buttons stay); without one, the lesson's back
  function drawWarm(q) {
    const m = R.list.find(x => x.q === q); if (!m || !m.slide) return;
    const c = WS.cur[q], i = m.n;
    const swap = (box, keep, key) => {
      if (!box) return;
      [...box.children].forEach(k => {
        if (k.classList.contains('rgw-p')) { k.remove(); return; }
        if (keep(k)) return;
        // hidden with an inline style (a class's display would win over the hidden attribute), put back as it was
        if (c) { if (k.dataset.rgwHid == null) { k.dataset.rgwHid = k.style.display || ''; k.style.display = 'none'; } }
        else if (k.dataset.rgwHid != null) { k.style.display = k.dataset.rgwHid; delete k.dataset.rgwHid; }
      });
      box.classList.toggle('rgw-new', !!c);
      if (!c) return;
      const d = document.createElement('div'); d.className = 'rgw-p'; d.dataset.code = c.p.code; d.dataset.type = c.p.type;
      if (c.j != null) d.dataset.ladderLevel = String(c.j + 1);
      const lvl = !key && c.Ld && c.j != null ? `<div class="rgw-lv">${esc(levelWords(c.Ld, c.j))}${levelLabel(c.Ld, c.j) ? ' · ' + esc(levelLabel(c.Ld, c.j)) : ''}</div>` : '';
      d.innerHTML = lvl + cardHTML(c.p, key) + (key ? '' : `<div class="rgw-key">${esc(c.p.answer)}</div>`);
      box.appendChild(d);
      fitBox(box, d);
    };
    swap(m.slide.el, k => k.matches('.badge, .rgb'), false);
    swap(answersCells()[i], k => k.matches('.badge'), true);
    drawSheetWarm(m);
  }
  // the problem drawn as in the big view (a 560 x 290 card), then scaled to its place
  const CW = 560, CH = 290;
  const cardHTML = (p, key) => `<div class="rgw-cw"><div class="rgv rgw-v"><div class="rg-body">${window.AwsajRegenView.problemHTML(p, { key: !!key, scale: 1, avail: CW - 40 })}</div></div></div>`;
  function scaleCard(wrap, w, h) {
    const card = wrap.firstElementChild; if (!card || !(w > 0) || !(h > 0)) return;
    // the card takes the box's shape (a short wide box: a short wide card), so the problem fills it
    const ch = Math.max(170, Math.min(420, CW * h / w));
    if (card._ch !== ch) { card._ch = ch; card.style.height = ch.toFixed(0) + 'px'; try { window.AwsajRegenView.fit(card); } catch (e) { } }
    const k = Math.min(w / CW, h / ch);
    card.style.transform = `scale(${k.toFixed(4)})`; wrap.style.width = (CW * k).toFixed(1) + 'px'; wrap.style.height = (ch * k).toFixed(1) + 'px';
  }
  // the card fills what the box has left (its number, buttons and level line keep their room)
  function fitBox(box, d) {
    const go = () => {
      const wrap = d.querySelector('.rgw-cw'); if (!wrap || !box.clientHeight) return;
      const cs = getComputedStyle(box), padL = parseFloat(cs.paddingLeft) || 0, padR = parseFloat(cs.paddingRight) || 0;
      let used = 0; [...d.children].forEach(k => { if (k !== wrap && getComputedStyle(k).display !== 'none') used += k.offsetHeight + 6; });
      scaleCard(wrap, box.clientWidth - padL - padR - 8, box.clientHeight - 44 - used);
    };
    go(); requestAnimationFrame(go); setTimeout(go, 300);
  }
  // the student sheet (PDF view): the new problem over the sheet's own box, white behind it, so it shows and prints;
  // the set's name over the warm-up
  function drawSheetWarm(m) {
    const pages = P.sheetPages ? P.sheetPages() : [], e = (P.sheetMap || []).find(x => x.q === m.q && pages[x.p]); if (!e) return;
    const pg = pages[e.p].el, c = WS.cur[m.q];
    let o = pg.querySelector(`.rgw-sheet[data-q="${m.q}"]`);
    if (!c) { if (o) o.remove(); fitSheetWarm(); return; }
    if (!o) { o = document.createElement('div'); o.className = 'rgw-sheet'; o.dataset.q = m.q; pg.insertBefore(o, pg.querySelector('canvas.sink'));
      Object.assign(o.style, { left: (e.l * 100) + '%', top: (e.t * 100) + '%', width: ((e.r - e.l) * 100) + '%', height: ((e.b - e.t) * 100) + '%' }); }
    o.innerHTML = `<b class="rgw-sn">${m.n + 1}</b>` + cardHTML(c.p, false);
    o.dataset.code = c.p.code;
    fitSheetWarm();
  }
  // print: the page is 210 mm (794 px) wide, not its width on screen: the cards are scaled for it
  function fitSheetWarm(print) {
    const pages = P && P.sheetPages ? P.sheetPages() : [];
    pages.forEach(pg => {
      if (!pg || !pg.el) return;
      const os = [...pg.el.querySelectorAll('.rgw-sheet')], k = print && pg.el.clientWidth ? 794 / pg.el.clientWidth : 1;
      let lb = pg.el.querySelector('.rgw-slbl');
      if (!os.length) { if (lb) lb.remove(); return; }
      os.forEach(o => { const wrap = o.querySelector('.rgw-cw'); if (wrap) scaleCard(wrap, (o.clientWidth - 30) * k, (o.clientHeight - 4) * k); });
      // the set's name, just over the warm-up's first box
      const top = Math.min(...(P.sheetMap || []).filter(x => /^warm-/.test(x.q) && pages[x.p] === pg).map(x => x.t));
      if (!lb) { lb = document.createElement('div'); lb.className = 'rgw-slbl'; pg.el.insertBefore(lb, pg.el.querySelector('canvas.sink')); }
      lb.style.top = `calc(${(top * 100).toFixed(2)}% - 1.9%)`; lb.textContent = 'Warm-up: ' + setName();
    });
  }
  // the set on screen as a page to print (page 2: its key), labelled with its level
  async function printSet() {
    const w = window.open('', '_blank');
    let Rg; try { Rg = await engine(); } catch (e) { if (w) w.close(); return toast('The problem maker did not load.'); }
    const V = window.AwsajRegenView, ws = R.list.filter(m => m.part === 'warm');
    const wu = P.slides.find(s => s.dataset.sec === 'Warm-up' && s.querySelector('.w4grid') && !s.querySelector('.aval'));
    const cells = wu ? [...wu.querySelectorAll('.w4grid > .wcell')] : [], ans = answersCells();
    // every box of the set, in order: a made problem, or the lesson's own (its words and picture; its answer from the answers slide)
    const items = cells.map((cell, i) => {
      const m = ws.find(x => x.n === i), c = m && WS.cur[m.q];
      if (c) return { p: c.p };
      const cl = cell.cloneNode(true); cl.querySelectorAll('.badge, .rgb, .wtag, .rgw-p, button, .answer').forEach(x => x.remove());
      const own = cl.innerHTML;
      const a = ans[i] && ans[i].querySelector('.aval');
      return { own: own.replace(/<span class="kd ans">[^<]*<\/span>/g, '<span class="kd"></span>'), ans: a ? a.textContent.replace(/^=\s*/, '') : '' };
    });
    const name = setName(), title = 'Warm-up · ' + (L.title || ''), grade = L.gradeName || '';
    const box = (it, i, key) => `<div class="rg-pc2 rgw-pc"><span class="rg-n">${i + 1}</span>` + (it.p ? V.problemHTML(it.p, { key, scale: 0.7, avail: 300, paper: true }) :
      `<div class="rgw-own">${it.own}</div>` + (key && it.ans ? `<div class="rgw-ownans">= ${esc(it.ans)}</div>` : '')) + '</div>';
    const page = key => `<div class="rg-pagewrap"><div class="rg-page"><div class="rg-top">Name:<span class="rg-l"></span>Date:<span class="rg-d"></span></div>` +
      (key ? '<span class="rg-keytag">Key</span>' : '') + `<span class="rg-lvl">${esc(WS.k ? (WS.k > 0 ? 'Harder ' : 'Easier ') + Math.abs(WS.k) : 'Lesson level')}</span>` +
      `<h2>Warm-up</h2><div class="rg-sub">${esc(L.title || '')} · ${items.length} problems</div><div class="rg-sub rg-lvlname">${esc(name)}</div><div class="rg-rule"></div>` +
      `<div class="rg-grid" style="grid-template-rows:repeat(${Math.ceil(items.length / 2)},minmax(0,1fr))">${items.map((it, i) => box(it, i, key)).join('')}</div>` +
      `<div class="rg-foot"><span>${esc(grade)} · Warm-up${key ? ' · Key' : ''}${WS.made ? ' · set ' + WS.n : ''}</span><span>Awsaj Academy</span></div></div></div>`;
    const css = wu ? [...wu.querySelectorAll('style')].map(s => s.outerHTML).join('') : '';
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="${esc(DIR)}">
<title>${esc(title)}</title><link rel="stylesheet" href="regenview.css">${css}<style>
html,body{margin:0;background:#eef1f5;font-family:Andika,sans-serif}
.rgpp-bar{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:10px 18px;background:#fff;border-bottom:1px solid #d6dce6;font:700 18px Lexend,Andika,sans-serif;color:#1F4E8C}
.rgpp-bar span{flex:1}.rgpp-bar small{font:400 14px Andika,sans-serif;color:#555}
.rgpp-bar button{font:700 18px Lexend,Andika,sans-serif;min-height:48px;padding:0 22px;border-radius:12px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.rg-pages{padding:16px}.rgw-own{font-size:20px;text-align:center;padding:8px;zoom:.7;overflow:hidden}.rgw-own svg{max-width:100%;height:auto;max-height:150px}.rgw-own .wtxt{font-size:22px}.rgw-ownans{color:#c62828;font:700 22px Andika,sans-serif;text-align:center}
@media print{.rgpp-bar{display:none}html,body{background:#fff}.rg-pages{display:block;padding:0}.rg-pagewrap{--s:1!important;box-shadow:none;page-break-after:always;break-after:page}@page{size:A4;margin:0}}
</style></head><body><div class="rgpp-bar"><span>Warm-up <small>${esc(name)} · ${esc(L.title || '')} · ${esc(grade)}. Page 2 is the key.</small></span><button type="button" onclick="window.print()">Print</button></div>
<div class="rg-pages" id="pages" data-set="${esc(name)}">${page(false)}${page(true)}</div>
<script src="regenview.js"><\/script><script>
function fitAll(){var W=document.documentElement.clientWidth,H=innerHeight-110,s=Math.min(0.9,(W-60)/2/794,H/1123);if(W<900)s=Math.min(1,(W-40)/794);document.getElementById('pages').style.setProperty('--s',s.toFixed(3));AwsajRegenView.fit(document);}
fitAll();addEventListener('resize',fitAll);if(document.fonts)document.fonts.ready.then(fitAll);setTimeout(fitAll,300);setTimeout(fitAll,1200);
<\/script></body></html>`;
    void Rg;
    if (w) { w.document.open(); w.document.write(html); w.document.close(); return; }
    toast('Allow pop-ups for this site to open the warm-up page.');
  }
  // the sheet view loads after the set was made (or again): each made box gets its place on the sheet
  function syncSheetWarm() {
    if (!Object.keys(WS.cur).length) return;
    const pages = P.sheetPages ? P.sheetPages() : [];
    Object.keys(WS.cur).forEach(q => { const e = (P.sheetMap || []).find(x => x.q === q && pages[x.p]); if (!e) return;
      const o = pages[e.p].el.querySelector(`.rgw-sheet[data-q="${q}"]`); if (!o || o.dataset.code !== WS.cur[q].p.code) { const m = R.list.find(x => x.q === q); if (m) drawSheetWarm(m); } });
  }
  R.warm = { set: warmSet, name: setName, state: () => ({ k: WS.k, n: WS.n, made: !!WS.made, cur: Object.keys(WS.cur).map(q => ({ q, code: WS.cur[q].p.code, level: WS.cur[q].j == null ? null : WS.cur[q].j + 1, answer: WS.cur[q].p.answer })) }) };

  /* ---------------------------------------------------------------- on / off (More > Problem buttons) */
  function setOn(v) {
    on = !!v; lsSet(LSK, on ? 'on' : 'off'); root.classList.toggle('rg-off', !on);
    if (on) { layoutCurrent(); placeSheet(); }
    try { P.refit(); } catch (e) { }
    window.dispatchEvent(new Event('resize'));        // the PDF view's pages: their width with or without the gutter
    toast(on ? 'Problem buttons are on.' : 'Problem buttons are off.');
  }
  R.set = setOn; R.on = () => on; R.engine = engine; R.act = (q, k) => { const m = R.list.find(x => x.q === q); if (m) act(m, k); };
  R.ladder = async q => { const m = R.list.find(x => x.q === q); if (!m) return null; const Ld = ladderOf(m, await engine()); return Ld && { at: Ld.at, levels: Ld.levels.map(x => ({ kind: x.kind, type: x.type, label: x.label, grade: x.grade })) }; };
  R.practiceAt = (q, j) => { const m = R.list.find(x => x.q === q); if (m) practice(m, j); };

  /* ---------------------------------------------------------------- start */
  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav && P.slides && P.openGen) && tries++ < 200) return setTimeout(wait, 50);
    if (!P || !P.nav || !L.id) return;
    GP = L.guideProblems || {};
    fetch(DIR + 'regen_matches.json').then(r => r.json()).then(d => {
      const ms = ((d && d.lessons) || {})[L.id] || [];
      SPECS = (d && d.specs) || [];
      R.list = ms.map(([part, n, type, params, hide, lad]) => ({ part, n, type, params, hide: hide || '', tier: params.tier, lad: lad || null, q: QK[part] + '-' + n }));
      if (!R.list.length) { R.ready = true; return; }
      root.classList.toggle('rg-off', !on);
      document.body.classList.add('rg-gutter');
      placeSlides();
      warmStart();
      R.ready = true;
      const tick = () => { if (P.nav.mode() === 'sheet') syncSheetWarm(); if (!on) return; if (P.nav.mode() === 'sheet') placeSheet(); else { layoutCurrent(); if (WS.el && WS.el.offsetParent) sizeCluster(WS.el); } };
      const mo = new MutationObserver(() => setTimeout(tick, 30));        // a new slide, the sheet view: place again
      P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
      mo.observe(document.body, { attributes: true, attributeFilter: ['class'] });
      window.addEventListener('resize', () => setTimeout(tick, 120));
      setInterval(tick, 700);
      tick();
      const add = () => { if (!window.AwsajBar) return;
        window.AwsajBar.add({ id: 'regen', g: 'Lesson', label: 'Problem buttons', ic: 'rotate-cw', title: 'Easier, Same, Harder, Practice page and Feedback on each problem: show or hide', run: () => setOn(!on), active: () => on, avail: () => true }); };
      if (window.AwsajBar) add(); else setTimeout(add, 1500);
    }).catch(() => { R.ready = true; });
  })();
})();
