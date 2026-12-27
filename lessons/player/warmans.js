/* Warm-up answers after each problem (Tim, 5 Dec, night, "Warm-ups: answer after each problem"): on a lesson's Warm-up
   slide (the 4 boxes, .w4grid .wcell), each box's corner button (Answer) shows that problem's answer in its own box (its
   answer digits fill in red, the answer under it). Show answer (the player's Answer button) toggles (Tim, 6 Dec): the
   answer of the box in focus, or every box's on the whole slide; then Hide hides them. The answers come from the lesson's "Warm-up answers" slide (the next
   slide, .acell .aval, in the same order), which stays for a teacher who wants them all at once.
   window.AwsajWarmAns = {show(cellIndex), hide(), state()} (the problem corner menu's Answer uses show). */
(function () {
  'use strict';
  if (window.AwsajWarmAns) return;
  const API = window.AwsajWarmAns = { ready: false };
  let P = null, tries = 0;
  const CSS = '.wcell.wshow .jbox .kd.ans{visibility:visible!important}.wcell .wansv{display:none}' +
    '.wcell.wshow .wansv{display:block;width:fit-content!important;min-width:0!important;flex:none!important;max-width:94%;position:absolute;z-index:3;background:#fff5f5;border:3px solid #C62828;color:#C62828;border-radius:12px;padding:2px 16px;font:700 48px/1.15 Lexend,Andika,sans-serif;text-align:center}' +
    '.wcell.wshow .mg-a{color:#C62828!important}.wcell.wshow svg text[data-mg]{fill:#C62828!important}.wcell .mg-pick{border-color:#C62828!important;color:#C62828!important;background:#fff5f5!important;box-shadow:0 0 0 3px #C62828}' +
    '@media print{.wcell .wansv{display:none!important}}';
  function setup() {
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    P.slides.forEach((s, i) => {
      if (s.dataset.sec !== 'Warm-up' || !s.querySelector('.w4grid .wcell')) return;
      const nx = P.slides[i + 1], cells = [...s.querySelectorAll('.w4grid .wcell')];
      const ans = nx && nx.dataset.sec === 'Warm-up' && nx.querySelector('.acell .aval') ? [...nx.querySelectorAll('.acell')].map(a => {      // as it is on the answers slide, so a fraction keeps its line (7/8 read "78")
        const v = a.querySelector('.aval'); if (!v) return ''; const c = v.cloneNode(true); c.removeAttribute('style');
        const w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT), n = w.nextNode(); if (n) n.nodeValue = n.nodeValue.replace(/^\s*=\s*/, '');
        return c.innerHTML.trim(); }) : [];
      if (ans.length !== cells.length) return;
      cells.forEach((c, k) => { if (c.querySelector('.wansv') || c.querySelector('.kd.ans')) return;      /* the answer boxes fill in: no answer line too */ const v = document.createElement('div'); v.className = 'wansv'; v.innerHTML = ans[k]; c.appendChild(v); });
      s.dataset.wans = cells.length;
      // a box that changes its size after its answer shows (the slide is laid out again): the answer finds its place again (27 Dec)
      if (window.ResizeObserver) { const ro = new ResizeObserver(E => E.forEach(e => { const c = e.target, v = c.querySelector('.wansv'); if (v && c.classList.contains('wshow') && v.style.display !== 'none') place(c, v); })); cells.forEach(c => ro.observe(c)); }
    });
  }
  /* The answer never covers its problem: it goes in the problem's own empty box, or rings the right card (magic.js cellShow);
     else its line sits in a free part of the box, as big as fits there, and the problem gets a little smaller when no part is free. */
  function place(c, v) {
    const area = c.querySelector(':scope > .fillarea'), st = c.closest('section').getBoundingClientRect(), k = st.width / 1600 || 1, cr = c.getBoundingClientRect();
    if (v.parentNode !== c) c.appendChild(v);              // out of the part that grows to fill the box
    v.style.zoom = ''; v.style.width = '';
    const W = cr.width / k, H = cr.height / k, G = 10;
    const rects = () => { const o = [], add = r => { if (r.width > 1 && r.height > 1) o.push([(r.left - cr.left) / k, (r.top - cr.top) / k, (r.right - cr.left) / k, (r.bottom - cr.top) / k]); };
      const w = document.createTreeWalker(c, NodeFilter.SHOW_TEXT);
      for (let n = w.nextNode(); n; n = w.nextNode()) { const e = n.parentElement; if (!n.nodeValue.trim() || e.closest('.wansv, .pm-g, svg, style, script, template') || !e.offsetParent) continue; const g = document.createRange(); g.selectNodeContents(n); [...g.getClientRects()].forEach(add); }
      c.querySelectorAll('svg, img, .badge, .sbox, .jbox, .sch, .spick, .pm > button').forEach(e => { if (!e.closest('.wansv, .pm-g') && !(e.parentElement.closest('svg'))) add(e.getBoundingClientRect()); });
      return o; };
    for (const [z, F] of [[1, [72, 60, 48, 40, 34]], [.9, [48, 40, 34, 28]], [.8, [40, 34, 28]], [1, [28, 26]], [.7, [34, 28, 26]], [.6, [34, 28, 26]], [.5, [30, 26]], [.4, [26]]]) {
      if (area) { area.style.transformOrigin = '50% 0'; area.style.transform = z < 1 ? 'scale(' + z + ')' : ''; }
      const o = rects();
      for (const f of F) {
        v.style.fontSize = f + 'px'; v.style.left = '0'; v.style.top = '0';
        const w = v.offsetWidth, h = v.offsetHeight, ys = [H - h - G, (H - h) / 2, G], xs = [(W - w) / 2, W - w - G, G];
        for (let y = H - h - G; y > G; y -= 20) ys.push(y);
        for (const y of ys) for (const x of xs) {
          if (x < G - 1 || y < G - 1) continue;
          if (o.every(r => x > r[2] + 8 || x + w < r[0] - 8 || y > r[3] + 6 || y + h < r[1] - 6)) { v.style.left = x + 'px'; v.style.top = y + 'px'; return; }
        }
      }
    }
  }
  function on(c, yes) {
    const M = window.AwsajMagic && window.AwsajMagic.ans, v = c.querySelector('.wansv'), area = c.querySelector(':scope > .fillarea');
    if (!yes) { c.classList.remove('wshow'); if (area) area.style.transform = ''; if (M && M.cellHide) M.cellHide(c); if (v) v.style.display = ''; return; }
    if (c.classList.contains('wshow')) return;
    c.classList.add('wshow');
    if (!v) { try { if (M && M.cellTrack) M.cellTrack(c); } catch (e) { } return; }      // the answer stands in its own boxes: the drawn number track under them fills too
    let inBox = false; try { inBox = !!(M && M.cellShow && M.cellShow(c)); } catch (e) { }
    v.style.setProperty('display', inBox ? 'none' : '', inBox ? 'important' : '');
    if (!inBox) place(c, v);
  }
  const cur = () => P.slides[P.nav.cur()];
  const cellsOf = s => s && s.dataset.wans ? [...s.querySelectorAll('.w4grid .wcell')] : [];
  function label() {
    const c = scope(), b = document.getElementById('ansBtn'); if (!b || !c.length) return;
    const n = c.filter(x => x.classList.contains('wshow')).length;
    b.style.display = '';
    b.innerHTML = (n ? '<span>Hide</span>' : '<span>Answer</span>');
    b.title = n ? 'Hide the answers' : 'Show the answers in the boxes';
  }
  API.show = k => { const c = cellsOf(cur()); if (c[k]) { on(c[k], true); label(); return true; } return false; };
  API.hide = () => { cellsOf(cur()).forEach(x => on(x, false)); label(); };
  // the boxes Show answer works on: the problem in focus, or every box of the whole slide (Tim, 26 Dec)
  const scope = () => { if (P.popOpen && P.popOpen()) return []; const c = cellsOf(cur()), M = window.AwsajMagic && window.AwsajMagic.ans, k = M && M.one ? M.one() : -1; return c[k] ? [c[k]] : c; };
  // Show answer toggles (Tim, 6 Dec): the answers, then hidden again: every box's on the whole slide, or only the box in focus
  // (Tim, 26 Dec). False when the slide is no Warm-up. The button and the A key both use it
  API.toggle = () => {
    if (!API.ready || P.nav.mode && P.nav.mode() !== 'slides') return false; const c = scope(); if (!c.length) return false;
    const any = c.some(x => x.classList.contains('wshow')); c.forEach(x => on(x, !any)); label(); return true;
  };
  API.state = () => scope().map(x => x.classList.contains('wshow'));
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav && P.slides) && tries++ < 300) return setTimeout(wait, 50);
    if (!P || !P.slides) return;
    setup();
    // the Answer button on a Warm-up slide: the next problem's answer, in its box (before the player's own handler)
    const b = document.getElementById('ansBtn');
    if (b) b.addEventListener('click', e => {
      if (!API.toggle()) return;
      e.stopImmediatePropagation(); e.preventDefault();
    }, true);
    // a new slide: the boxes start hidden again; the button reads "Answer 1 of 4"
    const mo = new MutationObserver(() => { P.slides.forEach(s => { if (!s.classList.contains('on')) s.querySelectorAll('.wshow').forEach(x => on(x, false)); }); label(); });
    P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
    label();
    API.ready = true;
    // Answer in each box's corner button (probmenu.js): that box's answer, shown or hidden
    const wk = Object.keys((window.LESSON || {}).guideProblems || {}).filter(k => /^warm-\d+$/.test(k)).sort((a, b) => a.split('-')[1] - b.split('-')[1]);
    let t2 = 0;
    (function menus() {
      const PM = window.AwsajProbMenu;
      if (!(PM && PM.ready) && t2++ < 300) return setTimeout(menus, 50);
      if (!PM) return;
      P.slides.forEach(s => cellsOf(s).forEach((c, k) => {
        const el = PM.get(c, wk.length === cellsOf(s).length ? wk[k] : 'warm-' + k, 'cell');
        PM.add(el, 'answer', () => { on(c, !c.classList.contains('wshow')); label(); }, { tip: 'Show or hide the answer to this warm-up problem' });
      }));
    })();
  })();
})();
