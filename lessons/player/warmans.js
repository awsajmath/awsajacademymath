/* Warm-up answers after each problem (Tim, 5 Dec, night, "Warm-ups: answer after each problem"): on a lesson's Warm-up
   slide (the 4 boxes, .w4grid .wcell), each box's corner button (Answer) shows that problem's answer in its own box (its
   answer digits fill in red, the answer under it). Show answer (the player's Answer button) toggles (Tim, 6 Dec): every
   box's answer, then Hide hides them. The answers come from the lesson's "Warm-up answers" slide (the next
   slide, .acell .aval, in the same order), which stays for a teacher who wants them all at once.
   window.AwsajWarmAns = {show(cellIndex), hide(), state()} (the problem corner menu's Answer uses show). */
(function () {
  'use strict';
  if (window.AwsajWarmAns) return;
  const API = window.AwsajWarmAns = { ready: false };
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let P = null, tries = 0;
  const CSS = '.wcell.wshow .jbox .kd.ans{visibility:visible!important}.wcell .wansv{display:none}' +
    '.wcell.wshow .wansv{display:block;width:fit-content!important;min-width:0!important;flex:none!important;max-width:60%;position:absolute;left:auto;right:12px;bottom:10px;z-index:3;background:#fff5f5;border:3px solid #C62828;color:#C62828;border-radius:12px;padding:2px 16px;font:700 34px/1.15 Lexend,Andika,sans-serif;text-align:center}' +
    '@media print{.wcell .wansv{display:none!important}}';
  function setup() {
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    P.slides.forEach((s, i) => {
      if (s.dataset.sec !== 'Warm-up' || !s.querySelector('.w4grid .wcell')) return;
      const nx = P.slides[i + 1], cells = [...s.querySelectorAll('.w4grid .wcell')];
      const ans = nx && nx.dataset.sec === 'Warm-up' && nx.querySelector('.acell .aval') ? [...nx.querySelectorAll('.acell')].map(a => ((a.querySelector('.aval') || {}).textContent || '').replace(/^\s*=\s*/, '').trim()) : [];
      if (ans.length !== cells.length) return;
      cells.forEach((c, k) => { if (c.querySelector('.wansv') || c.querySelector('.kd.ans')) return;      /* the answer boxes fill in: no answer line too */ const v = document.createElement('div'); v.className = 'wansv'; v.innerHTML = esc(ans[k]); c.appendChild(v); });
      s.dataset.wans = cells.length;
    });
  }
  const cur = () => P.slides[P.nav.cur()];
  const cellsOf = s => s && s.dataset.wans ? [...s.querySelectorAll('.w4grid .wcell')] : [];
  function label() {
    const s = cur(), c = cellsOf(s), b = document.getElementById('ansBtn'); if (!b || !c.length) return;
    const n = c.filter(x => x.classList.contains('wshow')).length;
    b.style.display = '';
    b.innerHTML = (n ? '<span>Hide</span>' : '<span>Answer</span>');
    b.title = n ? 'Hide the answers' : 'Show the answers in the boxes';
  }
  API.show = k => { const c = cellsOf(cur()); if (c[k]) { c[k].classList.add('wshow'); label(); return true; } return false; };
  API.hide = () => { cellsOf(cur()).forEach(x => x.classList.remove('wshow')); label(); };
  API.state = () => cellsOf(cur()).map(x => x.classList.contains('wshow'));
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav && P.slides) && tries++ < 300) return setTimeout(wait, 50);
    if (!P || !P.slides) return;
    setup();
    // the Answer button on a Warm-up slide: the next problem's answer, in its box (before the player's own handler)
    const b = document.getElementById('ansBtn');
    if (b) b.addEventListener('click', e => {
      const c = cellsOf(cur()); if (!c.length) return;
      e.stopImmediatePropagation(); e.preventDefault();
      // Show answer toggles (Tim, 6 Dec): every box's answer, then hidden again (one box: its corner button's Answer)
      const any = c.some(x => x.classList.contains('wshow'));
      c.forEach(x => x.classList.toggle('wshow', !any));
      label();
    }, true);
    // a new slide: the boxes start hidden again; the button reads "Answer 1 of 4"
    const mo = new MutationObserver(() => { P.slides.forEach(s => { if (!s.classList.contains('on')) s.querySelectorAll('.wshow').forEach(x => x.classList.remove('wshow')); }); label(); });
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
        PM.add(el, 'answer', () => { c.classList.toggle('wshow'); label(); }, { tip: 'Show or hide the answer to this warm-up problem' });
      }));
    })();
  })();
})();
