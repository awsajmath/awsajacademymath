/* Regenerate on the lesson problems and the paper questions (Tim, 5 Dec: "the regenerate, practice and the other
   buttons should be on the problem on both PDF and slides"; 5 Dec, night: "One corner button per problem").
   Each problem the Regenerate engine (lessons/regen/regen.js) can make again gets Easier, Same (a new version), Harder
   and Practice page in its corner button (probmenu.js: one small square button; touching it opens the group, with
   Steps and Feedback). Which problems, and with what engine params:
     lessons:  lessons/player/regen_matches.json (build_regen_matches.py, from lessons/regen/coverage*.py)
     papers:   lessons/player/paper_matches/<slug>.json (build_paper_matches.py, the same sorting; lessons/paper/)
   Slides: the problem's own menu (a box on a Warm-up, Check or Exit slide, a You Do list row, a one-problem slide, a
   paper question); the PDF view: the sheet problem's menu (probmenu.js places both).
   Easier / Same / Harder show a generated problem big (the player's big view, #ydpop, with its own pen ink; in the PDF
   view an overlay with the same look over the sheet); its version code shows small; Easier / Harder there step from the
   problem shown. Practice page: 8 problems, easy to hard, and a key, in a new tab with Print.
   Ladders (lessons/regen/ladder.js, the 6th item of each match): Easier / Harder step one level, shown as "Level n of N";
   Practice is centred on the level shown. The warm-up slide's title bar has the whole-set bar (WS below); not on the
   warm-up paper yet (Tim, 6 Dec: he is choosing a design first).
   The engine (about 540 KB) loads on the first tap only. Drawing a problem: regenview.js (ported from the engine demo). */
(function () {
  'use strict';
  if (window.AwsajRegen) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  const L = window.LESSON || {};
  const R = window.AwsajRegen = { ready: false, list: [], clusters: [] };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const TOUCH = 46;                                // screen px per button (44 px is the least for a touch target)
  let PM = null;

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
  // the big view's own buttons (Easier, Same, Harder, Practice page from the problem shown): TOUCH px on screen at any scale
  function sizeCluster(c) {
    const r = [...c.querySelectorAll('.rgb-b')].map(b => b.getBoundingClientRect()).find(x => x.width > 0); if (!r) return false;
    const u0 = +getComputedStyle(c).getPropertyValue('--rgu') || 1, s = r.width / (TOUCH * u0) || 1;
    const u = Math.max(0.3, Math.min(8, 1 / s));
    if (Math.abs(u - u0) / u0 < 0.03) return false;
    c.style.setProperty('--rgu', u.toFixed(4)); return true;
  }

  /* ---------------------------------------------------------------- the engine: loaded on the first tap */
  const ENGINE = ['pictures/objects.js', 'regen.js', 'banks/banks.js', 'types/truefalse.js', 'types/tiny.js', 'types/match.js', 'types/sort.js', 'types/estimate.js', 'types/story.js', 'types/check.js', 'types/pv.js', 'types/pk.js', 'types/pk2.js', 'types/pk3.js', 'types/pk4.js', 'types/pk5.js', 'types/claim.js', 'types/quick.js', 'types/fill.js', 'types/fill2.js', 'types/yesno.js', 'banks/wp_banks.js', 'types/wp.js'];
  const STRANDS = ['strands/addsub.js', 'strands/multdiv.js', 'strands/algebra3.js', 'strands/fractions.js', 'strands/grade6.js', 'strands/ratio.js', 'strands/measure.js', '../paper/clock.js', 'strands/clockmoney.js', 'strands/rulerjug.js', 'strands/charts.js', 'strands/data2.js', 'strands/balance.js', 'strands/compare.js', 'strands/timetable.js', 'strands/heavy.js', 'strands/geometry.js', 'strands/geometry2d.js', 'strands/geometry3d.js', 'strands/geometrypos.js', 'strands/ms_kit.js', 'strands/area2.js', 'strands/units2.js', 'strands/scales2.js', 'strands/things2.js', 'strands/time2.js', 'strands/money2.js', 'strands/line2.js', 'strands/more2.js'];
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
    const single = sl('You Do', s => s.querySelector(':scope > .badge.pb') && !s.dataset.ms && !/^Extra Practice/.test(bar(s)));
    const yd = Object.keys(GP).filter(k => k.startsWith('youdo-') && /^You Do \d+/.test(GP[k].label));
    const y0 = yd.length ? Math.min(...yd.map(k => num(k, 'You Do'))) : 0;   // a mixed review day numbers its You Do 5 to 8
    yd.forEach(k => { const i = num(k, 'You Do') - y0, key = 'youdo-' + k.split('-')[1];
      if (lis.length === yd.length) at[key] = { el: lis[i], kind: 'row' }; else if (single.length === yd.length) at[key] = { el: single[i], kind: 'slide' }; });
    const ex = Object.keys(GP).filter(k => k.startsWith('exit-') && /^Exit \d+/.test(GP[k].label));
    const es = sl('Exit')[0], eb = es ? [...es.querySelectorAll('.egrid > .ecell')] : [];
    if (eb.length === ex.length) ex.forEach(k => { at['exit-' + k.split('-')[1]] = { el: eb[num(k, 'Exit')], kind: 'cell' }; });
    const extra = sl('You Do', s => /^Extra Practice/.test(bar(s)));
    const xp = Object.keys(GP).filter(k => /^Extra Practice \d+/.test(GP[k].label));
    if (extra.length === xp.length) xp.forEach(k => { const part = k.split('-')[0];
      if (part === 'youdo' || part === 'exit') at[part + '-' + k.split('-')[1]] = { el: extra[num(k, 'Extra Practice')], kind: 'slide' }; });
    secs.forEach(s => { if (s.dataset.sec === 'Homework' && s.dataset.q) at[s.dataset.q] = { el: s, kind: 'slide' }; });   // homework.js
    return at;
  }

  /* ---------------------------------------------------------------- the problem's corner button (probmenu.js): Easier, Same, Harder, Practice page */
  // slides: the problem's menu (one per problem, shared with Steps and Feedback); the PDF view: the sheet problem's menu
  // (probmenu.js places both)
  function addItems(el, m) {
    ['easier', 'same', 'harder', 'practice'].forEach(k => {
      if ((k === 'easier' && m.hide.includes('e')) || (k === 'harder' && m.hide.includes('h'))) return;
      PM.add(el, k, () => act(m, k));
    });
  }
  function placeSlides() {
    const at = L.paper ? paperPlaces() : places();
    R.list.forEach(m => {
      const p = at[m.q.replace(/^pre-/, 'prereq-')]; m.slide = p || null; if (!p || !p.el) return;
      const el = PM.get(p.el, m.q, p.kind); m.cl = el; addItems(el, m);
      R.clusters.push(el);
      // the PDF view: the same items on the sheet problem's menu
      m.sc = PM.sheet(m.q); addItems(m.sc, m);
    });
    R.placed = R.clusters.length;
  }
  // a paper (lessons/paper/paper.js): one question per slide (section data-q="q-1" ...)
  function paperPlaces() {
    const at = {};
    P.slides.forEach(s => { if (s.dataset.sec === 'Question' && s.dataset.q) at[s.dataset.q] = { el: s, kind: 'slide' }; });
    return at;
  }

  /* ---------------------------------------------------------------- the actions */
  const LEVEL = { easier: 'Easier', same: 'Same', harder: 'Harder' };
  function act(m, k) {
    if (k === 'feedback') return feedback(m);
    // the level the problem shows now: the lesson's own, or (a warm-up box the whole set changed) the set's level for it.
    // Practice builds a whole page of that type at that level (no Print here: Print is only in the whole-set menu)
    const c = m.part === 'warm' && WS.cur[m.q], j = m.lad && c && c.j != null ? c.j : null;
    if (k === 'practice') return practice(m, j, c ? c.p : null);
    // a multiply or divide fact: the new numbers go in the slide itself (newnums.js, Tim 27 Dec); the rest, and the PDF view, open big
    const NN = window.AwsajNewNums; if (NN && P.nav.mode() === 'slides' && NN.can(m)) { if (c && !c.inl) WS.drop(m.q); if (NN.go(m, k)) return; }
    show(m, k, m.lad ? j : m.tier);              // from the problem shown: its own level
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
    card._rg = p;                                   // Magic answer (magic.js) draws the key from it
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
  // while the big view shows a new problem, the Guide and the Support tab step aside: their words and answers are for the slide's own
  // problem ("Nothing ever shows the old numbers"). They are back as soon as the view closes
  function guideAside() {
    const on = [...document.querySelectorAll('#ydpop .rgv, #rgpop .rgv')].some(c => c._rg && !c.closest('[hidden]'));
    [['guide', 'guideBody'], ['apSupport', null]].forEach(([id, body]) => {
      const g = document.getElementById(id); if (!g) return; const at = body ? document.getElementById(body) : g.querySelector(':scope > .doc'); if (!at) return;
      let n = g.querySelector(':scope > .rg-aside');
      if (on && !n) { n = document.createElement('div'); n.className = 'rg-aside'; n.innerHTML = '<b>New numbers on the board.</b> Press Show answer to see the answer. Close the new problem to see these notes again.'; at.before(n); }
      if (n && !on) n.remove();
      g.classList.toggle('rg-new', on);
    });
  }
  new MutationObserver(guideAside).observe(document.body, { attributes: true, attributeFilter: ['class'] });
  function afterShow(card, refit) {
    guideAside();
    const go = () => { try { window.AwsajRegenView.fit(card); } catch (e) { } refit(); };
    go(); requestAnimationFrame(go);
    try { P.answer.sync(); } catch (e) { }          // a new problem opens with its answer hidden: the button says Show answer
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
</style></head><body><div class="rgpp-bar"><span>Practice page <small>${meta.level ? esc(meta.level) + ' · ' : ''}${esc(meta.title)} · ${esc(meta.sub)} · ${esc(meta.grade)} · version ${esc(pg.code)}. The key comes after the problems.</small></span><button type="button" onclick="window.print()">Print</button></div>
<div class="rg-pages" id="pages" data-ladder-level="${Ld ? j + 1 : ''}" data-type="${esc(lvT)}">${V.pageHTML(pg, meta, false)}${V.pageHTML(pg, meta, true)}</div>
<script src="regenview.js"><\/script><script>
function fitAll(){var W=document.documentElement.clientWidth,H=innerHeight-110,s=Math.min(0.9,(W-60)/2/794,H/1123);if(W<900)s=Math.min(1,(W-40)/794);['pages','pagesFill'].forEach(function(id){var e=document.getElementById(id);if(e)e.style.setProperty('--s',s.toFixed(3));});AwsajRegenView.fit(document);}
[].forEach.call(document.querySelectorAll('.rgpp-ch'),function(b){b.onclick=function(){[].forEach.call(document.querySelectorAll('.rgpp-ch'),function(x){x.setAttribute('aria-pressed',String(x===b));document.getElementById(x.dataset.ch).hidden=x!==b;});fitAll();};});
fitAll();addEventListener('resize',fitAll);if(document.fonts)document.fonts.ready.then(fitAll);setTimeout(fitAll,300);setTimeout(fitAll,1200);
<\/script></body></html>`;
    if (w) { w.document.open(); w.document.write(html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w); return; }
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
  OWN.settings = '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>';
  OWN['rotate-ccw'] = '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>';
  const wbtn = k => `<button type="button" class="rgb-b rgb-${k === 'print' ? 'practice' : k === 'reset' ? 'feedback' : k}" data-ws="${k}" title="${esc(WBTN[k].tip)}" aria-label="${esc(WBTN[k].tip)}">${icon(WBTN[k].ic)}<span class="rgb-c">${WBTN[k].word}</span></button>`;
  const warmItems = () => R.list.filter(m => m.part === 'warm' && m.slide && m.slide.el);
  // the set's name: "Lesson set", "Harder set: each problem 1 level up", "Same level, new numbers" ...
  function setName() {
    const own = Object.keys(WS.cur).length + Object.keys(WS.inl || {}).length;
    if (!own) return 'Lesson set';
    if (!WS.made) return own + ' problem' + (own > 1 ? 's' : '') + ' made again';
    const a = Math.abs(WS.k), lv = a + ' level' + (a > 1 ? 's' : '');
    return (WS.k < 0 ? 'Easier set: each problem ' + lv + ' down' : WS.k > 0 ? 'Harder set: each problem ' + lv + ' up' : 'Same level, new numbers') + ' · set ' + WS.n;
  }
  function warmStart() {
    const ws = warmItems(); if (!ws.length) return;
    const sec = ws[0].slide.el.closest('section'), bar = sec && sec.querySelector(':scope > .bar'); if (!bar) return;
    // Tim, 6 Dec ("Warm-up and problem buttons, final design"): one small gear button on the right of the warm-up's
    // header; it opens Easier, Same, Harder, Print and Lesson, with the set's name and "Level n of N"
    const g = WS.el = document.createElement('span');
    g.className = 'rgw'; g.setAttribute('role', 'group'); g.setAttribute('aria-label', 'The whole warm-up set');
    const tip = 'The whole warm-up set: Easier, Same, Harder, Print, Lesson';
    g.innerHTML = `<button type="button" class="rgb-b rgw-gear" aria-haspopup="true" aria-expanded="false" title="${esc(tip)}" aria-label="${esc(tip)}">${icon('settings')}<span class="rgb-c">Set</span></button>` +
      `<div class="rgw-menu" role="menu" hidden><span class="rgw-t">Whole warm-up set<b class="rgw-lvl" aria-live="polite">Lesson set</b><small class="rgw-ln"></small></span>` +
      `<span class="rgw-bs">${['easier', 'same', 'harder', 'print', 'reset'].map(wbtn).join('')}</span></div>`;
    const menu = g.querySelector('.rgw-menu'), gear = g.querySelector('.rgw-gear');
    const openMenu = o => { menu.hidden = !o; gear.setAttribute('aria-expanded', String(o)); g.classList.toggle('open', o);
      if (o) { sizeCluster(g); engine().then(Rg => { warmItems().forEach(m => ladderOf(m, Rg)); labelSet(); }).catch(() => { }); } };
    WS.open = openMenu;
    ['pointerdown', 'mousedown', 'touchstart'].forEach(t => g.addEventListener(t, e => e.stopPropagation(), { passive: true }));
    g.addEventListener('click', e => { e.stopPropagation(); e.preventDefault();
      if (e.target.closest('.rgw-gear')) return openMenu(menu.hidden);
      const b = e.target.closest('[data-ws]'); if (b) warmSet(b.dataset.ws); });
    document.addEventListener('pointerdown', e => { if (!menu.hidden && !g.contains(e.target)) openMenu(false); }, true);
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) { openMenu(false); e.stopPropagation(); } }, true);
    bar.insertBefore(g, bar.querySelector(':scope > small'));
    sec.classList.add('rgw-on');
    window.addEventListener('beforeprint', () => fitSheetWarm(true));
    window.addEventListener('afterprint', () => fitSheetWarm());
  }
  async function warmSet(k) {
    if (k === 'print') return printSet();
    const NN = window.AwsajNewNums;
    let Rg; try { Rg = await engine(); } catch (e) { return toast('The problem maker did not load.'); }
    if (k === 'reset') { if (NN) NN.changed().filter(q => /^warm-/.test(q)).forEach(q => NN.restore(q)); WS.k = 0; WS.made = false; const old = WS.cur; WS.cur = {}; Object.keys(old).forEach(q => drawWarm(q)); return labelSet(); }
    const nk = WS.k + (k === 'easier' ? -1 : k === 'harder' ? 1 : 0), code = 'v' + (9000 + WS.n + 1), made = {};   // the set's version: v9001, v9002 ...
    const old = WS.cur;
    let moved = 0;
    for (const m of warmItems()) {
      const Ld = ladderOf(m, Rg);
      try {
        // a multiply or divide fact gets its new numbers in the lesson's own box (newnums.js), as from its own button
        if (NN && NN.can(m)) { if (k !== 'same' && !NN.has(m, k)) { if (WS.inl[m.q]) WS.inl[m.q].same = true; } else if (NN.go(m, k)) moved++; continue; }
        if (Ld) {
          // at the end of its ladder a problem stays as it is (Tim, 6 Dec: a small "same" tag on it)
          const j = Math.max(0, Math.min(Ld.levels.length - 1, Ld.at + nk)), was = old[m.q] ? old[m.q].j : Ld.at;
          if (nk !== WS.k && j === was) { if (old[m.q]) made[m.q] = Object.assign({}, old[m.q], { same: true }); continue; }
          made[m.q] = { p: Rg.ladder.problem(Ld.levels[j], code), j, Ld }; moved++;
        } else if (!nk) { made[m.q] = { p: Rg.generate(m.type, m.params, 'same', code), j: null }; moved++; }
        else if (old[m.q]) made[m.q] = Object.assign({}, old[m.q], { same: true });
      } catch (e) { console.warn('warm-up set: ' + m.q + ': ' + (e.message || e)); }
    }
    if (!moved) return toast(nk < WS.k ? 'The warm-up is at its easiest.' : nk > WS.k ? 'The warm-up is at its hardest.' : 'This warm-up could not be made again.');
    WS.k = nk; WS.n++; WS.made = true;
    WS.cur = made;
    new Set(Object.keys(old).concat(Object.keys(made))).forEach(q => drawWarm(q));
    labelSet();
  }
  // a box made again on its own: it shows in the set (on the slide, the answers slide and the sheet)
  // a box with new numbers in the slide itself (newnums.js; p null = the lesson's own again): on the student sheet too, as before
  WS.inl = {};
  R.inSlide = (m, p) => {
    if (m.part !== 'warm') return;
    if (p) { const c = m.slide.el.cloneNode(true); c.querySelectorAll('.badge, .pm, .nnb, .wtag, .rgw-same, .rgw-p, .answer, .wansv, .kd.ans').forEach(x => x.remove());
      const bl = [...c.querySelectorAll('.wtxt, .wvis')].filter(x => !x.parentElement.closest('.wtxt, .wvis')); bl.forEach(v => { v.removeAttribute('style'); if (v.matches('.wvis')) v.querySelectorAll('svg').forEach(x => x.removeAttribute('style')); });
      WS.inl[m.q] = { html: bl.map(x => x.outerHTML).join(''), code: 'n' + p.key }; } else delete WS.inl[m.q];
    drawSheetWarm(m); labelSet(); };
  WS.drop = q => { delete WS.cur[q]; drawWarm(q); labelSet(); };
  WS.put = (m, p, j) => { WS.cur[m.q] = { p, j, Ld: m.L || null }; WS.made = true; drawWarm(m.q); labelSet(); };
  function labelSet() {
    if (!WS.el) return;
    const t = setName(); WS.el.querySelector('.rgw-lvl').textContent = t; WS.el.dataset.k = String(WS.k);
    // the set's level: from the easiest set (every problem at its ladder's foot) to the hardest
    const lads = warmItems().map(m => m.L).filter(Boolean);
    if (lads.length) { const lo = -Math.max(...lads.map(L => L.at)), hi = Math.max(...lads.map(L => L.levels.length - 1 - L.at));
      WS.el.querySelector('.rgw-ln').textContent = 'Level ' + (WS.k - lo + 1) + ' of ' + (hi - lo + 1); WS.level = { n: WS.k - lo + 1, of: hi - lo + 1 }; }
    const sec = WS.el.closest('section'); if (sec) sec.dataset.warmSet = Object.keys(WS.cur).length ? t : '';
    fitSheetWarm(); tagSame();
  }
  // Tim, 6 Dec: a small "same" tag on each box the new set did not change (the end of its ladder, or no ladder), on the
  // slide and on the student sheet (it prints); the Print set page has it too
  const isSame = i => { if (!WS.made || !Object.keys(WS.cur).length && !Object.keys(WS.inl).length) return false;
    const m = R.list.find(x => x.part === 'warm' && x.n === i), c = m && WS.cur[m.q]; const n = m && WS.inl[m.q]; return n ? !!n.same : !c || !!c.same; };
  const sameTag = () => '<span class="rgw-same" title="The new set did not change this problem">same</span>';
  function tagSame() {
    const wu = P.slides.find(s => s.dataset.sec === 'Warm-up' && s.querySelector('.w4grid') && !s.querySelector('.aval'));
    (wu ? [...wu.querySelectorAll('.w4grid > .wcell')] : []).forEach((c, i) => {
      const t = c.querySelector(':scope > .rgw-same'), on = isSame(i);
      if (on && !t) c.insertAdjacentHTML('beforeend', sameTag()); else if (!on && t) t.remove();
    });
    const pages = P.sheetPages ? P.sheetPages() : [];
    pages.forEach(pg => pg && pg.el && pg.el.querySelectorAll('.rgw-ssame').forEach(x => x.remove()));
    (P.sheetMap || []).forEach(e => { const mm = /^warm-(\d+)$/.exec(e.q); if (!mm || !pages[e.p] || !isSame(+mm[1])) return;
      const pg = pages[e.p].el; if (pg.querySelector(`.rgw-ssame[data-q="${e.q}"]`)) return;
      const d = document.createElement('div'); d.className = 'rgw-ssame'; d.dataset.q = e.q; d.textContent = 'same';
      Object.assign(d.style, { left: `calc(${(e.l * 100).toFixed(3)}% + 30px)`, top: `calc(${(e.t * 100).toFixed(3)}% + 4px)` });
      pg.insertBefore(d, pg.querySelector('canvas.sink'));
    });
  }
  const answersCells = () => { const s = P.slides.find(x => x.dataset.sec === 'Warm-up' && x.querySelector('.w4ans')); return s ? [...s.querySelectorAll('.w4ans > .acell')] : []; };
  // one box: the new problem in place of the lesson's (the box's number and buttons stay); without one, the lesson's back
  function drawWarm(q) {
    const m = R.list.find(x => x.q === q); if (!m || !m.slide) return;
    if (window.AwsajNewNums && AwsajNewNums.changed(q)) AwsajNewNums.restore(q);   // the set's problem takes the box: the numbers put in the slide go
    const c = WS.cur[q], i = m.n;
    const swap = (box, keep, key) => {
      if (!box) return;
      const MA = window.AwsajMagic && window.AwsajMagic.ans; if (MA) MA.cellHide(box);      // a new problem starts with its answer hidden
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
      // the answers slide holds the problem twice: without its answer until Next or Show answer (Tim 23 Dec), then with it
      d.innerHTML = lvl + (key ? cardHTML(c.p, false) : '') + cardHTML(c.p, key) + (key ? '' : `<div class="rgw-key">${esc(c.p.answer)}</div>`);
      box.appendChild(d);
      fitBox(box, d);
    };
    swap(m.slide.el, k => k.matches('.badge, .pm, .nnb, .rgb, .rgw-same'), false);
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
      const wraps = [...d.querySelectorAll('.rgw-cw')]; if (!wraps.length || !box.clientHeight) return;
      const cs = getComputedStyle(box), padL = parseFloat(cs.paddingLeft) || 0, padR = parseFloat(cs.paddingRight) || 0;
      let used = 0; [...d.children].forEach(k => { if (!wraps.includes(k) && getComputedStyle(k).display !== 'none') used += k.offsetHeight + 6; });
      wraps.forEach(w => scaleCard(w, box.clientWidth - padL - padR - 8, box.clientHeight - 44 - used));
    };
    go(); requestAnimationFrame(go); setTimeout(go, 300);
  }
  // the student sheet (PDF view): the new problem over the sheet's own box, white behind it, so it shows and prints;
  // the set's name over the warm-up
  function drawSheetWarm(m) {
    const pages = P.sheetPages ? P.sheetPages() : [], e = (P.sheetMap || []).find(x => x.q === m.q && pages[x.p]); if (!e) return;
    const pg = pages[e.p].el, n = WS.inl[m.q], c = WS.cur[m.q] || n;
    let o = pg.querySelector(`.rgw-sheet[data-q="${m.q}"]`);
    if (!c) { if (o) o.remove(); fitSheetWarm(); return; }
    if (!o) { o = document.createElement('div'); o.className = 'rgw-sheet'; o.dataset.q = m.q; pg.insertBefore(o, pg.querySelector('canvas.sink'));
      Object.assign(o.style, { left: (e.l * 100) + '%', top: (e.t * 100) + '%', width: ((e.r - e.l) * 100) + '%', height: ((e.b - e.t) * 100) + '%' }); }
    o.innerHTML = `<b class="rgw-sn">${m.n + 1}</b>` + (n ? `<div class="rgw-cw"><div class="rgv rgw-v rgw-inl"><div class="rg-body">${n.html}</div></div></div>` : cardHTML(c.p, false));
    o.dataset.code = n ? n.code : c.p.code;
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
    // an answer as plain words: a fraction in it reads 1 3/4, not 1 34
    const ansText = a => { const c = a.cloneNode(true); c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); if (n && d) f.textContent = n.textContent + '/' + d.textContent; });
      return c.textContent.replace(/^=\s*/, ''); };
    const items = cells.map((cell, i) => {
      const m = ws.find(x => x.n === i), c = m && WS.cur[m.q];
      if (c) return { p: c.p, same: isSame(i) };
      const cl = cell.cloneNode(true); cl.querySelectorAll('.badge, .pm, .nnb, .rgb, .rgw-same, .wtag, .rgw-p, button, .answer, .wansv').forEach(x => x.remove());
      const fi = cl.querySelector('.fillin'); if (fi) cl.innerHTML = fi.innerHTML;   // the slide's own scaled frame stays on the slide
      cl.querySelectorAll('.wtxt, .wside, .wvis, .wvis > svg, .wvis > img').forEach(x => x.removeAttribute('style'));
      const own = cl.innerHTML.replace(/\d+<b class="gdp">\.<\/b>\d+/g, '<span class="mglue">$&</span>');   // a decimal stays on one line
      const a = ans[i] && ans[i].querySelector('.aval');
      return { same: isSame(i), own: own.replace(/<span class="kd ans">[^<]*<\/span>/g, '<span class="kd"></span>'), ans: a ? ansText(a) : '' };
    });
    // "Fill the page" (Tim, 6 Dec): the set's problems first, then problems like them (the same type and level, in turn)
    // until the page is full (10: 5 rows of 2)
    const FULL = 10, fill = items.slice(), like = ws.filter(m => cells[m.n]).map(m => { const c = WS.cur[m.q], Ld = ladderOf(m, Rg);
      return { m, Ld, j: c && c.j != null ? c.j : Ld ? Ld.at : null }; });
    const seen = new Set(items.filter(it => it.p).map(it => window.Regen.signature(it.p)));
    for (let k = 0, miss = 0; fill.length < FULL && like.length && miss < 40; k++) {
      const x = like[k % like.length], code = 'v' + (9500 + k + 10 * WS.n);
      let q = null; try { q = x.Ld ? Rg.ladder.problem(x.Ld.levels[x.j], code) : Rg.generate(x.m.type, x.m.params, 'same', code); } catch (e) { q = null; }
      if (!q || seen.has(window.Regen.signature(q))) { miss++; continue; }
      seen.add(window.Regen.signature(q)); fill.push({ p: q, more: true });
    }
    const name = setName(), title = 'Warm-up · ' + (L.title || ''), grade = L.gradeName || '';
    const box = (it, i, key) => `<div class="rg-pc2 rgw-pc"><span class="rg-n">${i + 1}</span>` + (it.same && !key ? sameTag() : '') + (it.p ? V.problemHTML(it.p, { key, scale: 0.7, avail: 300, paper: true }) :
      `<div class="rgw-own">${it.own}</div>` + (key && it.ans ? `<div class="rgw-ownans">= ${esc(it.ans)}</div>` : '')) + '</div>';
    const page = (key, items) => `<div class="rg-pagewrap"><div class="rg-page"><div class="rg-top">Name:<span class="rg-l"></span>Date:<span class="rg-d"></span></div>` +
      (key ? '<span class="rg-keytag">Key</span>' : '') + `<span class="rg-lvl">${esc(WS.level ? 'Level ' + WS.level.n + ' of ' + WS.level.of : WS.k ? (WS.k > 0 ? 'Harder ' : 'Easier ') + Math.abs(WS.k) : 'Lesson level')}</span>` +
      `<h2>Warm-up</h2><div class="rg-sub">${esc(L.title || '')} · ${items.length} problems${items.length > cells.length ? ': the set, then more like it' : ''}</div><div class="rg-sub rg-lvlname">${esc(name)}</div><div class="rg-rule"></div>` +
      `<div class="rg-grid" style="grid-template-rows:repeat(${Math.ceil(items.length / 2)},minmax(0,1fr))">${items.map((it, i) => box(it, i, key)).join('')}</div>` +
      `<div class="rg-foot"><span>${esc(grade)} · Warm-up${key ? ' · Key' : ''}${WS.made ? ' · set ' + WS.n : ''}</span></div></div></div>`;
    const css = wu ? [...wu.querySelectorAll('style')].map(s => s.outerHTML).join('') : '';
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="${esc(DIR)}">
<title>${esc(title)}</title><link rel="stylesheet" href="regenview.css">${css}<style>
html,body{margin:0;background:#eef1f5;font-family:Andika,sans-serif}
.rgpp-bar{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:10px 18px;background:#fff;border-bottom:1px solid #d6dce6;font:700 18px Lexend,Andika,sans-serif;color:#1F4E8C}
.rgpp-bar span{flex:1}.rgpp-bar small{font:400 14px Andika,sans-serif;color:#555}
.rgpp-bar button{font:700 18px Lexend,Andika,sans-serif;min-height:48px;padding:0 22px;border-radius:12px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.rg-pages{padding:16px}.rg-pages[hidden]{display:none!important}.rgpp-bar .rgpp-ch{background:#fff;color:#1F4E8C}.rgpp-bar .rgpp-ch[aria-pressed=true]{background:#FFF3C4;color:#1F4E8C;border-color:#C48A00}/* the lesson's own problems, copied from the slide: whole on their card (24 Dec: boxes and words ran off the side) */
.rgw-own{flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;font-size:20px;text-align:center;padding:4px}
.rgw-own .wtxt{display:block;flex:none;width:100%;margin:0;font-size:22px;font-weight:400;white-space:normal!important}.rgw-own .jbox{--js:40px!important;border-width:2.5px}.rgw-own .jbox>.jd+.jd{border-left-width:2px}
.rgw-own .fillarea,.rgw-own .fillin{display:contents!important}.rgw-own .mglue{white-space:nowrap}.rgw-own .wside{display:flex;flex-direction:column;align-items:center;gap:14px;width:100%!important;margin:0!important;padding:0!important}.rgw-own .sbelow{font-size:22px!important;margin:0!important;max-width:100%}
.rgw-own .wvis{max-width:100%;height:auto}.rgw-own .wvis svg,.rgw-own .wvis img{width:auto;max-width:100%!important;height:auto;max-height:170px}.rgw-ownans{color:#c62828;font:700 22px Andika,sans-serif;text-align:center}
@media print{.rgpp-bar{display:none}html,body{background:#fff}.rg-pages{display:block;padding:0}.rg-pagewrap{--s:1!important;box-shadow:none;page-break-after:always;break-after:page}@page{size:A4;margin:0}}
</style></head><body><div class="rgpp-bar"><span>Warm-up <small>${esc(name)} · ${esc(L.title || '')} · ${esc(grade)}. The key comes after the problems.</small></span><button type="button" class="rgpp-ch" data-ch="pages" aria-pressed="true">Only these problems</button><button type="button" class="rgpp-ch" data-ch="pagesFill" aria-pressed="false">Fill the page</button><button type="button" onclick="window.print()">Print</button></div>
<div class="rg-pages" id="pages" data-set="${esc(name)}">${page(false, items)}${page(true, items)}</div>
<div class="rg-pages" id="pagesFill" data-set="${esc(name)}" hidden>${page(false, fill)}${page(true, fill)}</div>
<script src="regenview.js"><\/script><script>
function fitAll(){var W=document.documentElement.clientWidth,H=innerHeight-110,s=Math.min(0.9,(W-60)/2/794,H/1123);if(W<900)s=Math.min(1,(W-40)/794);['pages','pagesFill'].forEach(function(id){document.getElementById(id).style.setProperty('--s',s.toFixed(3));});AwsajRegenView.fit(document);[].forEach.call(document.querySelectorAll('.rgw-own'),function(o){if(!o.clientWidth)return;o.style.zoom=1;for(var z=1;z>.5&&(o.scrollWidth>o.clientWidth+1||o.scrollHeight>o.clientHeight+1);)o.style.zoom=z-=.05;});}
[].forEach.call(document.querySelectorAll('.rgpp-ch'),function(b){b.onclick=function(){[].forEach.call(document.querySelectorAll('.rgpp-ch'),function(x){x.setAttribute('aria-pressed',String(x===b));document.getElementById(x.dataset.ch).hidden=x!==b;});fitAll();};});
fitAll();addEventListener('resize',fitAll);if(document.fonts)document.fonts.ready.then(fitAll);setTimeout(fitAll,300);setTimeout(fitAll,1200);
<\/script></body></html>`;
    void Rg;
    if (w) { w.document.open(); w.document.write(html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w); return; }
    toast('Allow pop-ups for this site to open the warm-up page.');
  }
  // the sheet view loads after the set was made (or again): each made box gets its place on the sheet
  function syncSheetWarm() {
    Object.keys(WS.inl).forEach(q => { const m = R.list.find(x => x.q === q), e = (P.sheetMap || []).find(x => x.q === q), pg = e && (P.sheetPages ? P.sheetPages() : [])[e.p], o = pg && pg.el.querySelector(`.rgw-sheet[data-q="${q}"]`); if (pg && m && (!o || o.dataset.code !== WS.inl[q].code)) drawSheetWarm(m); });
    if (!Object.keys(WS.cur).length) return;
    const pg0 = (P.sheetPages ? P.sheetPages() : []).find(pg => pg && pg.el && pg.el.querySelector('.rgw-sheet, .rgw-slbl'));
    if (pg0 && !pg0.el.querySelector('.rgw-ssame') && [0, 1, 2, 3].some(isSame)) tagSame();
    const pages = P.sheetPages ? P.sheetPages() : [];
    Object.keys(WS.cur).forEach(q => { const e = (P.sheetMap || []).find(x => x.q === q && pages[x.p]); if (!e) return;
      const o = pages[e.p].el.querySelector(`.rgw-sheet[data-q="${q}"]`); if (!o || o.dataset.code !== WS.cur[q].p.code) { const m = R.list.find(x => x.q === q); if (m) drawSheetWarm(m); } });
  }
  R.warm = { set: warmSet, name: setName, open: o => WS.open && WS.open(o !== false), state: () => ({ k: WS.k, n: WS.n, made: !!WS.made, level: WS.level || null, inSlide: Object.keys(WS.inl).map(q => ({ q, same: !!WS.inl[q].same })), cur: Object.keys(WS.cur).map(q => ({ q, code: WS.cur[q].p.code, level: WS.cur[q].j == null ? null : WS.cur[q].j + 1, answer: WS.cur[q].p.answer, same: !!WS.cur[q].same })) }) };

  /* ---------------------------------------------------------------- on / off (More > Problem buttons: probmenu.js) */
  /* ---------------------------------------------------------------- Extra Practice builder (M19, Tim 11 Dec, mockup
     M19-C2-builder-level-per-type): the lesson's own problem types (the ones the problem maker can make again), each with
     a small picture, its title and its own level (Easier / Same / Harder); Select all; layout One type (a page per type) /
     Mixed / In sections; Set all levels (Easy to hard = each type easy to hard); also add the problems that did not fit
     on the sheet (extra.html, from nav.js) and a key. New numbers every time. Opened from Print > Extra Practice > Build. */
  const XB = { sel: null, lv: {}, lay: 'sections', left: true, key: false, n: 0 };
  function xbTypes() {
    const seen = new Map();
    R.list.forEach(m => { if (m.part === 'hw') return; const pr = Object.assign({}, m.params); delete pr.tier;
      const k = m.type + '|' + JSON.stringify(pr); if (!seen.has(k)) seen.set(k, { k, type: m.type, params: m.params, part: m.part }); });
    return [...seen.values()];
  }
  async function xbOpen() {
    let Rg; try { Rg = await engine(); } catch (e) { return toast('The problem maker did not load: ' + (e.message || e)); }
    const V = window.AwsajRegenView, types = xbTypes().filter(t => Rg.TYPES[t.type]);
    if (!types.length) return toast('This lesson has no problem types the problem maker can make yet.');
    if (!XB.sel) XB.sel = new Set(types.map(t => t.k));
    let ov = document.getElementById('xbOv'); if (ov) ov.remove();
    ov = document.createElement('div'); ov.id = 'xbOv'; ov.className = 'xb-ov'; document.body.appendChild(ov);
    const ex = {}; types.forEach(t => { try { const p = Rg.example(t.type, t.params, 1); p.title = ''; ex[t.k] = { html: '<div class="xb-mini">' + V.problemHTML(p, { scale: 0.7, avail: 300, paper: true }) + '</div>', say: String(p.prompt || '').replace(/<[^>]+>/g, '') }; } catch (e) { ex[t.k] = { html: '', say: '' }; } });
    const pic = t => ex[t.k].html;
    const lvBtns = t => ['easier', 'same', 'harder'].map(l => `<button data-lv="${l}" data-t="${esc(t.k)}" class="${(XB.lv[t.k] || 'same') === l ? 'on' : ''}">${l[0].toUpperCase() + l.slice(1)}</button>`).join('');
    const hasLeft = !!(L.extraHtml || (window.AwsajNav && window.AwsajNav.extraUrl));
    const draw = () => {
      const n = types.filter(t => XB.sel.has(t.k)).length;
      ov.innerHTML = `<div class="xb" role="dialog" aria-label="Extra Practice: build a sheet"><div class="xb-hd">${icon('printer')}<b>Extra Practice: build a sheet</b><button class="xb-x" data-x="1" aria-label="Close">${icon('x')}</button></div><div class="xb-bd">
<div class="xb-h1"><b>1. Pick the problem types, and the level for each</b><button class="xb-all" data-all="1">${icon('check')} ${n === types.length ? 'Clear all' : 'Select all'}</button></div>
<div class="xb-types">${types.map(t => `<div class="xb-ty${XB.sel.has(t.k) ? ' on' : ''}"><label><input type="checkbox" data-k="${esc(t.k)}" ${XB.sel.has(t.k) ? 'checked' : ''}><span class="xb-pic">${pic(t)}</span><span class="xb-tt"><b>${esc(Rg.TYPES[t.type].label || t.type)}</b>${ex[t.k].say ? `<small>${esc(ex[t.k].say)}</small>` : ''}</span></label><div class="xb-lv">${lvBtns(t)}</div></div>`).join('')}</div>
<div class="xb-opt"><span class="xb-lab">2. Layout</span><span class="xb-sg">${[['one', 'One type a page'], ['mixed', 'Mixed'], ['sections', 'In sections']].map(([k, t]) => `<button data-lay="${k}" class="${XB.lay === k ? 'on' : ''}">${t}</button>`).join('')}</span>
<span class="xb-lab">3. Set all levels</span><span class="xb-sg">${[['easier', 'Easier'], ['same', 'Same'], ['harder', 'Harder'], ['mixed', 'Easy to hard']].map(([k, t]) => `<button data-setall="${k}">${t}</button>`).join('')}</span></div>
<div class="xb-opt"><span class="xb-lab">4. Also add</span>${hasLeft ? `<label class="xb-ck${XB.left ? ' on' : ''}"><input type="checkbox" data-left="1" ${XB.left ? 'checked' : ''}><span><b>The problems that did not fit on the sheet</b><small>Today's Extra Practice page</small></span></label>` : ''}<label class="xb-ck${XB.key ? ' on' : ''}"><input type="checkbox" data-key="1" ${XB.key ? 'checked' : ''}><span><b>Answer key</b><small>After the problems</small></span></label></div>
<div class="xb-foot"><span>${n} type${n === 1 ? '' : 's'} · ${XB.lay === 'one' ? 'a page each' : XB.lay === 'mixed' ? 'mixed' : 'in sections'} · new numbers each time</span><button class="xb-go" data-go="1" ${n ? '' : 'disabled'}>${icon('printer')} Make the sheet</button></div></div></div>`;
      try { V.fit(ov); } catch (e) { }
    };
    draw();
    ov.onchange = e => { const t = e.target;
      if (t.dataset.k) { t.checked ? XB.sel.add(t.dataset.k) : XB.sel.delete(t.dataset.k); }
      else if (t.dataset.left) XB.left = t.checked; else if (t.dataset.key) XB.key = t.checked; draw(); };
    ov.onclick = e => { const b = e.target.closest('button'); if (e.target === ov) return ov.remove(); if (!b) return;
      if (b.dataset.x) return ov.remove();
      if (b.dataset.all) { if (XB.sel.size === types.length) XB.sel.clear(); else types.forEach(t => XB.sel.add(t.k)); }
      else if (b.dataset.lv) XB.lv[b.dataset.t] = b.dataset.lv;
      else if (b.dataset.lay) XB.lay = b.dataset.lay;
      else if (b.dataset.setall) types.forEach(t => { XB.lv[t.k] = b.dataset.setall; });
      else if (b.dataset.go) return xbMake(Rg, types.filter(t => XB.sel.has(t.k)));
      draw(); };
    ov.onkeydown = e => { if (e.key === 'Escape') ov.remove(); };
  }
  async function xbMake(Rg, types) {
    const w = window.open('', '_blank');
    if (!w) return toast('Allow pop-ups for this site to open the Extra Practice sheet.');
    w.document.write('<!doctype html><title>Preparing…</title><body style="font:20px Lexend,sans-serif;padding:40px;color:#333">Making the Extra Practice sheet…</body>');
    const V = window.AwsajRegenView, code = 'v' + ((++XB.n) * 1000 + Date.now() % 1000);
    const item = t => ({ type: t.type, params: t.params, level: XB.lv[t.k] || 'same' });
    const grade = Rg.GRADE_LABEL[(types[0].params || {}).grade] || '';
    let pages = '', keys = '';
    try {
      const add = (pg, title) => { const meta = { heading: 'Extra Practice', title, sub: L.title || '', grade };
        pages += V.pageHTML(pg, meta, false); if (XB.key) keys += V.pageHTML(pg, meta, true); };
      if (XB.lay === 'one') types.forEach((t, i) => add(Rg.practicePage([item(t)], { count: 8, level: 'mixed' }, 'v' + (parseInt(code.slice(1)) * 10 + i)), Rg.TYPES[t.type].label || ''));
      else { const n = Math.min(12, Math.max(types.length === 1 ? 8 : 6, types.length * 2));   // 2 a type, 6 to 12 on the page
        add(Rg.practicePage(types.map(item), { count: n, level: 'mixed', layout: XB.lay }, code), types.length === 1 ? Rg.TYPES[types[0].type].label : 'This lesson\'s problems'); }
    } catch (e) { console.warn('xb', e); w.close(); return toast('The sheet could not be made: ' + (e.message || e)); }
    let left = '';
    if (XB.left && window.AwsajNav && window.AwsajNav.extraPages) { try { left = await window.AwsajNav.extraPages(); } catch (e) { left = ''; } }
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="${esc(DIR)}"><title>Extra Practice · ${esc(L.title || '')}</title><link rel="stylesheet" href="regenview.css"><style>
html,body{margin:0;background:#eef1f5;font-family:Andika,sans-serif}
.rgpp-bar{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:10px 18px;background:#fff;border-bottom:1px solid #d6dce6;font:700 18px Lexend,Andika,sans-serif;color:#1F4E8C}
.rgpp-bar span{flex:1}.rgpp-bar small{font:400 14px Andika,sans-serif;color:#555}
.rgpp-bar button{font:700 18px Lexend,Andika,sans-serif;min-height:48px;padding:0 22px;border-radius:12px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.rg-pages{padding:16px}.xpold{background:#fff;margin:16px auto;width:210mm}
@media print{.rgpp-bar{display:none}html,body{background:#fff}.rg-pages{display:block;padding:0}.rg-pagewrap{--s:1!important;box-shadow:none;page-break-after:always;break-after:page}.xpold{margin:0}@page{size:A4;margin:0}}
</style>${left ? left.css : ''}</head><body><div class="rgpp-bar"><span>Extra Practice <small>${esc(L.title || '')} · ${types.length} type${types.length === 1 ? '' : 's'} · version ${esc(code)}${XB.key ? '. The key comes after the problems.' : ''}</small></span><button onclick="print()">Print</button></div>
<div class="rg-pages" id="pages">${pages}</div>${left ? left.html : ''}${keys ? `<div class="rg-pages" id="keys">${keys}</div>` : ''}
<script src="regenview.js"><\/script><script>
function fitAll(){var W=document.documentElement.clientWidth,H=innerHeight-110,s=Math.min(0.9,(W-60)/794,H/1123);if(W<900)s=Math.min(1,(W-40)/794);['pages','keys'].forEach(function(id){var e=document.getElementById(id);if(e)e.style.setProperty('--s',s.toFixed(3));});if(window.AwsajRegenView)AwsajRegenView.fit(document);}
fitAll();addEventListener('resize',fitAll);if(document.fonts)document.fonts.ready.then(fitAll);setTimeout(fitAll,300);setTimeout(fitAll,1200);
<\/script></body></html>`;
    w.document.open(); w.document.write(html); w.document.close(); window.AwsajDocFb && window.AwsajDocFb(w);
  }
  R.xpBuilder = () => { if (!R.list.length) { toast('This lesson has no problem types the problem maker can make yet.'); return false; } xbOpen(); return true; };
  R.xpTypes = () => xbTypes().length;
  R.set = v => PM.set(v); R.on = () => PM.on(); R.engine = engine; R.act = (q, k) => { const m = R.list.find(x => x.q === q); if (m) act(m, k); };
  R.ladder = async q => { const m = R.list.find(x => x.q === q); if (!m) return null; const Ld = ladderOf(m, await engine()); return Ld && { at: Ld.at, levels: Ld.levels.map(x => ({ kind: x.kind, type: x.type, label: x.label, grade: x.grade })) }; };
  R.practiceAt = (q, j) => { const m = R.list.find(x => x.q === q); if (m) practice(m, j); };

  /* ---------------------------------------------------------------- start */
  // the matches: a lesson's from regen_matches.json; a paper's from paper_matches/<slug>.json (build_paper_matches.py),
  // by the question's item id (GP[q].pid)
  async function matches() {
    if (L.paper && L.paper.file) {
      const [slug, name] = String(L.paper.file).split('/');
      const r = await fetch(DIR + 'paper_matches/' + slug + '.json'); if (!r.ok) return [];
      const d = await r.json(), mine = ((d && d.papers) || {})[name] || {};
      return Object.keys(GP).filter(q => GP[q].pid && mine[GP[q].pid]).map(q => { const [type, params, hide] = mine[GP[q].pid];
        return { part: 'q', n: +q.split('-')[1], type, params, hide: hide || '', tier: params.tier, q }; });
    }
    if (L.mwSheet) return [];   // an MW4K sheet has no lesson problems to match
    const d = await (await fetch(DIR + 'regen_matches.json')).json();
    const ms = (((d && d.lessons) || {})[L.id] || []).filter(m => m[1] >= 0);   // -1: for the Extra practice sheet only
    SPECS = (d && d.specs) || [];
    // the homework's questions (homework.js): from the paper's matches, by the question's item id
    let hw = [];
    if (window.AwsajHomework && window.AwsajHomework.file) try {
      const [slug, name] = window.AwsajHomework.file.split('/'), r = await fetch(DIR + 'paper_matches/' + slug + '.json');
      const mine = r.ok ? (((await r.json()) || {}).papers || {})[name] || {} : {};
      hw = Object.keys(GP).filter(q => /^hw-/.test(q) && GP[q].pid && mine[GP[q].pid]).map(q => { const [type, params, hide] = mine[GP[q].pid];
        return { part: 'hw', n: +q.split('-')[1], type, params, hide: hide || '', tier: params.tier, q }; });
    } catch (e) { }
    return ms.map(([part, n, type, params, hide, lad]) => ({ part, n, type, params, hide: hide || '', tier: params.tier, lad: lad || null, q: QK[part] + '-' + n })).concat(hw);
  }
  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer; PM = window.AwsajProbMenu;
    if (!(P && P.nav && P.slides && P.openGen && PM && PM.ready) && tries++ < 300) return setTimeout(wait, 50);
    if (!P || !P.nav || !PM || !L.id) { R.ready = true; return; }
    GP = L.guideProblems || {};
    matches().then(async list => {
      if (window.AwsajNewNums && AwsajNewNums.load) await AwsajNewNums.load(list);      // the kits of its problem types (newnums/)
      R.list = list;
      if (R.list.length) { placeSlides(); if (!L.paper) warmStart(); }
      R.ready = true;
      // the whole warm-up set: its bar's size, and the set on the sheet when the PDF view (re)loads
      if (WS.el || R.list.some(m => m.part === 'warm')) {
        const tick = () => { if (P.nav.mode() === 'sheet') syncSheetWarm(); else if (WS.el && WS.el.offsetParent) sizeCluster(WS.el); };
        setInterval(tick, 700); window.addEventListener('resize', () => setTimeout(tick, 120)); tick();
      }
    }).catch(() => { R.ready = true; });
  })();
})();
