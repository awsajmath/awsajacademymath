/* Hear it (Tim, 25 Dec): a sound button beside each key word, one for English and one for Arabic, on the "Let's learn" slide
   and in the Support tab's Key words. The sounds are saved files (wordcards/audio/*.mp3), so they are the same on every
   device. wordcards/audio.json says which file goes with which word: { en: { "side": "en-side" }, ar: { "ضلع": "ar-side" } }.
   A word with no file gets no button. How the files are made: lessons/_kit/hearit/README.md.
   The buttons have no words and no svg inside, so a slide's own words and pictures do not change (Show answer, Steps and the
   tools find a problem by them).
   window.AwsajHear: ready (a promise), has(lang, word), play(lang, word), stop(). */
(function () {
  'use strict';
  const L = window.LESSON, stage = document.getElementById('stage');
  if (window.AwsajHear || !L || L.paper || !stage) return;
  const me = [...document.scripts].map(s => s.src).find(s => /\/player\/hearit\.js/.test(s)) || '', DIR = me.replace(/hearit\.js.*$/, '') + 'wordcards/';
  const key = s => String(s || '').replace(/\s+/g, ' ').trim();
  let D = { en: {}, ar: {} }, au = null, onB = null;
  const css = document.createElement('style'); css.id = 'hearCss';
  const icon = c => `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H2v6h4l5 4z" fill="${c}"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.6 5.4a9.4 9.4 0 0 1 0 13.2"/></svg>`)}")`;
  css.textContent = `
.hear-b{display:inline-block;box-sizing:border-box;flex:none;width:52px;height:52px;padding:0;border:2px solid #1565C0;border-radius:12px;background:#EAF3FD ${icon('#1565C0')} center/62% no-repeat;vertical-align:middle;cursor:pointer;touch-action:manipulation}
.hear-b.on{background-color:#F6C96A;border-color:#1A1614;background-image:${icon('#1A1614')}}
.hear-b:focus-visible{outline:4px solid #1A1614;outline-offset:2px}
.chip>b:has(+.hear-b){margin-right:8px}
.chip>.hear-b{margin:0 4px 0 0}
.chip .arw>.hear-b{margin:0 10px 0 0}
.gkwl .hear-b{width:44px;height:44px;align-self:center}
.chip:has(>.hear-b){text-wrap:balance}
.hear-br{display:none}
/* words in a row over the picture: the word and its button on one line, the meaning under them */
body.fill .fillin.fillearn.learntop .chip>b:first-child:has(+.hear-b){display:inline-block;margin:0 8px 6px 0;vertical-align:middle}
.learntop .chip>.hear-b{margin:0 0 6px}
.learntop .chip>.hear-br{display:block;height:0}
@media print{.hear-b{display:none!important}}`;
  document.head.appendChild(css);
  function stop() { if (au) { au.pause(); au = null; } if (onB) onB.classList.remove('on'); onB = null; }
  function play(lang, word, b) {
    stop(); const f = (D[lang] || {})[key(word)]; if (!f) return false;
    const a = au = new Audio(DIR + 'audio/' + f + '.mp3'); if (lang === 'en') a.playbackRate = 0.75;   // Tim, 26 Dec: words at .75; the Arabic files are already that slow
    if (b) { onB = b; b.classList.add('on'); }
    a.onended = a.onerror = () => { if (au === a) stop(); };
    const p = a.play(); if (p && p.catch) p.catch(() => { if (au === a) stop(); });
    return true;
  }
  const A = window.AwsajHear = { has: (l, w) => !!(D[l] || {})[key(w)], play, stop };
  function button(lang, word) {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'hear-b'; b.dataset.hear = lang; b.dataset.word = key(word);
    b.setAttribute('aria-label', `Hear ${lang === 'ar' ? 'the Arabic word' : 'the word'} ${key(word)}`); return b;
  }
  function slides() {
    stage.querySelectorAll('section[data-sec="Learn"] .chip').forEach(c => {
      if (c.querySelector('.hear-b')) return;
      const w = c.querySelector(':scope > b'), ar = c.querySelector('.arw [lang="ar"]');
      if (w && A.has('en', w.textContent)) { const br = document.createElement('span'); br.className = 'hear-br'; w.after(button('en', w.textContent), br);
        const m = br.nextSibling; if (m && m.nodeType === 3) m.data = m.data.replace(/^(\s*=) /, '$1\u00a0'); }   // the = stays with the meaning, never alone at the end of a line
      if (ar && A.has('ar', ar.textContent)) ar.before(button('ar', ar.textContent));
    });
  }
  function lists() {
    document.querySelectorAll('.gkwl li').forEach(li => {
      if (li.querySelector('.hear-b')) return;
      const w = li.querySelector('.kwen'), ar = li.querySelector('.kwar');
      if (w && A.has('en', w.textContent)) w.after(button('en', w.textContent));
      if (ar && A.has('ar', ar.textContent)) ar.after(button('ar', ar.textContent));
    });
  }
  // a tap plays the word and nothing else: the slide does not move on and no problem is picked
  const mine = e => e.target && e.target.closest && e.target.closest('.hear-b');
  ['pointerdown', 'pointerup', 'mousedown', 'mouseup', 'touchstart', 'touchend', 'dblclick'].forEach(t => window.addEventListener(t, e => { if (mine(e)) e.stopPropagation(); }, { capture: true, passive: true }));
  window.addEventListener('click', e => { const b = mine(e); if (!b) return; e.stopPropagation(); e.preventDefault();
    if (b === onB) stop(); else play(b.dataset.hear, b.dataset.word, b); }, true);
  window.addEventListener('keydown', e => { if (mine(e) && (e.key === ' ' || e.key === 'Enter')) e.stopPropagation(); }, true);
  A.ready = fetch(DIR + 'audio.json').then(r => (r.ok ? r.json() : D)).then(d => {
    D = d; slides(); lists();
    // a Learn slide that is already open is laid out again, so its picture keeps clear of the wider lines
    const on = stage.querySelector('section.on[data-sec="Learn"]'), nav = window.AwsajPlayer && window.AwsajPlayer.nav;
    if (on && nav && nav.mode() === 'slides') nav.go(nav.cur());
    let t = 0; new MutationObserver(m => { if (!t && m.some(x => x.addedNodes.length)) t = setTimeout(() => { t = 0; lists(); }, 120); })
      .observe(document.body, { childList: true, subtree: true });
  }).catch(() => { });
})();
