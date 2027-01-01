/* Feedback on every panel of the lesson player (Tim, 14 Dec: "make sure all problems, tools, and areas of the website
   have feedback buttons"; mockup handoff/feedback-everywhere/sheet1.png, Tim chose "build as shown").
   A small "Feedback" button next to the close button of each panel that had none: Resources, Print, Contents, Stations
   timer, Lesson timer and its Plan, Board, Settings, Short lesson, No writing access. It opens the player's own Feedback
   box (player.js openFb) with { part: '<panel name>' }: the scope is "General", named after the panel, and the note
   carries "Part: <panel name>". Problems, tools, slides and the magic pen already have their own buttons (player.js,
   probmenu.js, tk.js). Panels re-draw their insides often (the timers every second), so a MutationObserver puts the
   button back whenever it is missing. The Feedback box (#fbm) is raised over these panels so it is never hidden under one. Loaded by player.js; it changes no other file's markup. */
(function () {
  'use strict';
  if (window.AwsajPanelFb) return;
  window.AwsajPanelFb = true;
  const ME = (document.currentScript && document.currentScript.src) || new URL('../player/panelfb.js', location.href).href;
  /* A page we make to print, in a tab of its own (practice pages, Number Fluency sheets, the lesson's print document): it gets the
     Feedback pill too (Tim, 26 Dec: "new pdf pages have the feedback button"). On the screen only, never on the paper. */
  window.AwsajDocFb = w => { try { if (!w || w.closed || w.frameElement) return; const s = w.document.createElement('script'); s.src = new URL('sitefb.js', ME).href; s.dataset.page = 'Page to print'; w.document.body.appendChild(s); } catch (e) { } };
  const FBI = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none"><path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/></svg>';   // Lucide message-square (ISC)
  const css = document.createElement('style');
  css.textContent = `.pfb2{display:inline-flex;align-items:center;gap:5px;min-height:40px;min-width:40px;justify-content:center;padding:0 12px;border-radius:20px;box-sizing:border-box;border:1.5px solid currentColor;
background:transparent;color:inherit;font:600 14px Lexend,Andika,system-ui,sans-serif;line-height:1;cursor:pointer;flex:none;opacity:.85;white-space:nowrap;vertical-align:middle;margin:0 6px}
.pfb2:hover,.pfb2:focus-visible{opacity:1}.pfb2 span{pointer-events:none}
.rh .pfb2{margin-left:auto}.rh:has(.pfb2){display:flex;align-items:center}.rh:has(.pfb2) .rx{margin-left:0}
.nph .pfb2{margin-left:auto}
#coachPop > .pfb2,#coachPlan .cp-h .pfb2{margin:8px 0 0}
.bd-top > .pfb2{height:40px;flex-shrink:0}
#stPanel .pfb2{padding:0;margin:0}#stPanel .pfb2 span{display:none}   /* a narrow header: the bubble alone, its tip says what it is */
#fbm{z-index:2147483600!important}
#cuEnd .pfb2{position:absolute;top:14px;right:104px;margin:0;min-height:44px}#twoStop .pfb2{margin:16px 0 0}.wco .pfb2{border:2px solid #1A1614;height:52px;font-size:17px;padding:0 16px;opacity:1}.sp-h .pfb2{margin-left:auto}
.ps-layer .pfb2{color:#1565C0;border-color:#1565C0;background:#fff;opacity:1;min-height:44px}
.fe-x + .pfb2,.pfb2 + .fe-x{margin-left:6px}
@media print{.pfb2{display:none!important}}`;
  document.head.appendChild(css);

  /* where each button goes: [anchor selector, how (before / after / append), the panel's name (text or a function)] */
  const SPOTS = [
    ['.rh > .rx', 'before', 'Resources'],
    ['#stPanel .st-h > [data-st-act="setup"]', 'before', a => (a.parentElement.querySelector('b') || {}).textContent || 'Stations timer'],
    ['.nph > .npx', 'before', a => ((a.parentElement.querySelector(':scope > b') || {}).textContent || '').trim() || 'Print'],
    ['.bd-top > .bd-pages', 'after', 'Board'],
    ['#coachPop > .cpo-f', 'after', 'Lesson timer'],
    ['#coachPlan .cp-h', 'append', 'Lesson timer plan'],
    ['.sh-h > [data-x]', 'before', 'Settings'],
    ['.shh > .sx', 'before', 'Short lesson'],
    ['.np-top > .np-x', 'before', 'No writing access'],
    // Tim, 22 Dec: "every card, surface and tool": the Steps window (See it / Write it / Know it) and the End of lesson card.
    // The Steps button is put here, not in probsteps.js, so the Steps code itself is not touched.
    ['.ps-layer .ps-over', 'before', 'Steps'],
    ['.fe-x[data-fe="close"]', 'before', 'End of lesson'],
    // Tim, 26 Dec: "make sure all new surfaces have the feedback button"
    ['.tm-h > [data-tm="close"]', 'before', 'Exit ticket corrections'],
    ['.wco > .ft', 'append', a => 'Word card · ' + ((a.parentElement.querySelector('.en') || {}).textContent || '')],
    ['#cuEnd .cu-x', 'before', 'Catch-up lesson'],
    ['#twoStop .ts-b', 'after', '1 or 2 days: Stop here today'],
    ['.wwb-n > .wwb-x', 'before', 'Where we are'],
    ['.asg-h > .asg-x', 'before', a => ((a.parentElement.querySelector('#asgT') || {}).textContent || 'Assign').trim()],
    ['.sp-h > .sp-x', 'before', a => 'Standard ' + ((a.parentElement.querySelector('.sp-c') || {}).textContent || '')],
    ['.aw-hwh > .aw-hwx', 'before', 'How this works']
  ];
  function mk(part) {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'pfb2'; b.dataset.part = part;
    b.title = 'Feedback on ' + part + ': tell us what is wrong or what you need';
    b.setAttribute('aria-label', 'Feedback on ' + part);
    b.innerHTML = FBI + '<span>Feedback</span>';
    return b;
  }
  function place() {
    for (const [sel, how, name] of SPOTS) {
      document.querySelectorAll(sel).forEach(a => {
        const host = how === 'append' ? a : a.parentElement;
        if (!host || host.querySelector(':scope > .pfb2')) return;
        const part = typeof name === 'function' ? name(a) : name, b = mk(part);
        if (how === 'before') a.before(b); else if (how === 'after') a.after(b); else a.appendChild(b);
      });
    }
  }
  /* the Steps window: which stage and step is showing, and its problem, so the note says exactly where */
  const STAGE = { make: 'Make it', see: 'See it', write: 'Write it', know: 'Know it' };
  function stepsCtx(b) {
    const S = window.AwsajSteps, st = S && S.state ? S.state() : {}, lay = b.closest('.ps-layer');
    // the words the teacher sees: the stage and the window's own "Step 1 of 6"
    const seen = lay ? (lay.textContent.match(/Step \d+ of \d+/) || [''])[0] : '';
    const where = st.open ? (STAGE[st.stage] || 'Write it') + (seen ? ', ' + seen.replace(/^Step/, 'step') : '') : '';
    const lab = lay && lay.querySelector('.ps-head .ps-t small'), q = lay && lay.querySelector('.ps-q');
    const problem = st.problem ? { key: st.problem, label: (lab && lab.textContent.trim()) || 'This problem',
      text: q ? q.textContent.replace(/\s+/g, ' ').trim().slice(0, 240) : '' } : undefined;
    return { part: 'Steps' + (where ? ' · ' + where : ''), problem };
  }
  // typing in the Feedback box is only for the box: a window under it (word cards, Catch-up ...) does not act on the keys
  window.addEventListener('keydown', e => { const m = document.getElementById('fbm'); if (!m || !m.classList.contains('open')) return;
    if (e.key === 'Escape') { e.preventDefault(); window.AwsajPlayer.feedbackClose(); } e.stopImmediatePropagation(); }, true);
  let t = 0;
  new MutationObserver(() => { if (!t) t = requestAnimationFrame(() => { t = 0; place(); }); }).observe(document.body, { childList: true, subtree: true });
  place();
  // one listener for all of them; capture, so a panel's own click handler (close on an outside tap) never sees it first
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('.pfb2'); if (!b) return;
    e.preventDefault(); e.stopPropagation();
    const P = window.AwsajPlayer; if (!P || !P.feedback) return;
    if (b.dataset.part === 'Steps') return P.feedback(stepsCtx(b));
    P.feedback({ part: b.dataset.part });
  }, true);
})();
