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
  const ENGINE = ['pictures/objects.js', 'regen.js', 'banks/banks.js', 'types/truefalse.js', 'types/tiny.js', 'types/match.js', 'types/sort.js', 'types/estimate.js', 'types/story.js', 'types/check.js'];
  const STRANDS = ['strands/addsub.js', 'strands/multdiv.js', 'strands/fractions.js'];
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
      return window.Regen;
    })();
    return engineP;
  }

  /* ---------------------------------------------------------------- where each match is on the page (build_regen_matches.py page_slots does the same) */
  let P, GP = L.guideProblems || {};
  const QK = { prereq: 'pre', ido: 'ido', wedo: 'wedo', youdo: 'youdo', exit: 'exit' };
  function places() {
    const secs = P.slides, at = {};
    const bar = s => { const b = s.querySelector(':scope > .bar'); return b ? b.textContent.trim() : ''; };
    const keys = p => Object.keys(GP).filter(k => k.startsWith(p + '-')).map(k => +k.split('-')[1]).sort((a, b) => a - b);
    const num = (k, pre) => { const m = new RegExp('^' + pre + ' (\\d+)').exec((GP[k] || {}).label || ''); return m ? +m[1] - 1 : -1; };
    const sl = (sec, extra) => secs.filter(s => s.dataset.sec === sec && (!extra || extra(s)));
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
    if (k === 'practice') return practice(m);
    show(m, k, m.tier);                           // from the lesson problem: its own tier
  }
  function feedback(m) {
    const g = GP[m.q] || {};
    try { P.feedback({ type: 'problem', problem: { key: m.q, label: g.label || m.q, text: String(g.intro || '').replace(/<[^>]+>/g, '').slice(0, 240) } }); } catch (e) { }
  }
  const nextCode = m => { m.v = (m.v || 0) + 1; return 'v' + m.v; };
  async function show(m, level, tier) {
    let p, Rg;
    try {
      Rg = await engine();
      const params = Object.assign({}, m.params); if (tier != null) params.tier = tier;
      p = Rg.generate(m.type, params, level, nextCode(m));
    } catch (e) { return toast('This problem could not be made: ' + (e.message || e)); }
    m.shown = p;
    const card = document.createElement('div'); card.className = 'rgv';
    card.innerHTML = `<div class="rg-bar ${level}"><span>${LEVEL[level]} <small>${esc(p.gradeLabel)} · like ${esc((GP[m.q] || {}).label || 'this problem')}</small></span><span class="rg-code" title="Version code">${esc(p.code)}</span></div>` +
      `<div class="rg-body">${window.AwsajRegenView.problemHTML(p, { scale: 1, avail: 760 })}</div>`;
    card.dataset.type = m.type; card.dataset.level = level; card.dataset.code = p.code;
    card._rg = p;                                   // Magic answer (magic.js) draws the key from it
    // the view's own buttons: step from the problem shown
    const tools = document.createElement('span'); tools.className = 'rgb rgb-head';
    tools.innerHTML = (Rg.canEasier(p) ? btnHTML('easier') : '') + btnHTML('same') + (Rg.canHarder(p) ? btnHTML('harder') : '') + btnHTML('practice');
    tools.addEventListener('click', e => { const b = e.target.closest('[data-rg]'); if (!b) return; e.stopPropagation();
      const k = b.dataset.rg; if (k === 'practice') return practice(m); show(m, k, p.tier); });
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

  // Practice page: 8 problems, easy to hard, and its key, in a new tab with Print
  async function practice(m) {
    const w = window.open('', '_blank');          // opened on the tap itself (browsers block a later one)
    let pg;
    try { const Rg = await engine(); pg = Rg.practicePage([{ type: m.type, params: m.params }], { count: 8, level: 'mixed' }, 'v' + ((m.pv = (m.pv || 0) + 1))); }
    catch (e) { if (w) w.close(); return toast('The practice page could not be made: ' + (e.message || e)); }
    const V = window.AwsajRegenView, T = window.Regen.TYPES[m.type] || {};
    const meta = { title: T.label || 'Practice', sub: L.title || '', grade: window.Regen.GRADE_LABEL[m.params.grade] || '' };
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base href="${esc(DIR)}">
<title>Practice page · ${esc(L.title || '')}</title><link rel="stylesheet" href="regenview.css"><style>
html,body{margin:0;background:#eef1f5;font-family:Andika,sans-serif}
.rgpp-bar{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:14px;padding:10px 18px;background:#fff;border-bottom:1px solid #d6dce6;font:700 18px Lexend,Andika,sans-serif;color:#1F4E8C}
.rgpp-bar span{flex:1}.rgpp-bar small{font:400 14px Andika,sans-serif;color:#555}
.rgpp-bar button{font:700 18px Lexend,Andika,sans-serif;min-height:48px;padding:0 22px;border-radius:12px;border:2px solid #1F4E8C;background:#1F4E8C;color:#fff;cursor:pointer}
.rg-pages{padding:16px}
@media print{.rgpp-bar{display:none}html,body{background:#fff}.rg-pages{display:block;padding:0}.rg-pagewrap{--s:1!important;box-shadow:none;page-break-after:always;break-after:page}@page{size:A4;margin:0}}
</style></head><body><div class="rgpp-bar"><span>Practice page <small>${esc(meta.title)} · ${esc(meta.sub)} · ${esc(meta.grade)} · version ${esc(pg.code)}. Page 2 is the key.</small></span><button type="button" onclick="window.print()">Print</button></div>
<div class="rg-pages" id="pages">${V.pageHTML(pg, meta, false)}${V.pageHTML(pg, meta, true)}</div>
<script src="regenview.js"><\/script><script>
function fitAll(){var W=document.documentElement.clientWidth,H=innerHeight-110,s=Math.min(0.9,(W-60)/2/794,H/1123);if(W<900)s=Math.min(1,(W-40)/794);document.getElementById('pages').style.setProperty('--s',s.toFixed(3));AwsajRegenView.fit(document);}
fitAll();addEventListener('resize',fitAll);if(document.fonts)document.fonts.ready.then(fitAll);setTimeout(fitAll,300);setTimeout(fitAll,1200);
<\/script></body></html>`;
    if (w) { w.document.open(); w.document.write(html); w.document.close(); return; }
    toast('Allow pop-ups for this site to open the practice page.');
  }

  /* ---------------------------------------------------------------- on / off (More > Problem buttons: probmenu.js) */
  R.set = v => PM.set(v); R.on = () => PM.on(); R.engine = engine; R.act = (q, k) => { const m = R.list.find(x => x.q === q); if (m) act(m, k); };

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
    const d = await (await fetch(DIR + 'regen_matches.json')).json();
    const ms = ((d && d.lessons) || {})[L.id] || [];
    return ms.map(([part, n, type, params, hide]) => ({ part, n, type, params, hide: hide || '', tier: params.tier, q: QK[part] + '-' + n }));
  }
  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer; PM = window.AwsajProbMenu;
    if (!(P && P.nav && P.slides && P.openGen && PM && PM.ready) && tries++ < 300) return setTimeout(wait, 50);
    if (!P || !P.nav || !PM || !L.id) { R.ready = true; return; }
    GP = L.guideProblems || {};
    matches().then(list => {
      R.list = list;
      if (R.list.length) placeSlides();
      R.ready = true;
    }).catch(() => { R.ready = true; });
  })();
})();
