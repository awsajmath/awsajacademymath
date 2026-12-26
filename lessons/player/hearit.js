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
/* the PDF view (Tim, 26 Dec): an English and an Arabic button on every key word line of the page. They lie over the page and grow with it */
.hear-pg{position:absolute;inset:0;container-type:inline-size;pointer-events:none;z-index:3}
.hear-p{position:absolute;display:flex;gap:.7cqw;transform:translateY(-50%)}
.hear-p>.hear-b{pointer-events:auto;width:auto;height:3.8cqw;padding:0 1cqw 0 3.5cqw;border-width:max(1px,.2cqw);border-radius:.8cqw;background-position:.7cqw center;background-size:2.4cqw;color:#0D47A1;font:700 1.9cqw/1 Lexend,Arial,sans-serif;white-space:nowrap}
.hear-p>.hear-b.on{color:#1A1614}
.hear-p>.hear-b::after{content:attr(data-l)}
.hear-p.hear-s1>.hear-b{padding:0 .6cqw 0 3.1cqw;background-position:.4cqw center}
.hear-p.hear-s2>.hear-b,.hear-p.hear-s3>.hear-b{padding:0;width:var(--bh);height:var(--bh);background-position:center;background-size:66%}
.hear-p.hear-s3{flex-direction:column;gap:.4cqw}
@media print{.hear-b,.hear-pg{display:none!important}}`;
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
  // the PDF view: the Learn box of the student sheet. Each line gives up some of its right side, so its words stay clear of the pair;
  // where the box would get taller the line gives up less, and the buttons get short names (EN, ع) or none
  function pages() {
    document.querySelectorAll('.hpage iframe.hframe').forEach(f => {
      const d = f.contentDocument, pg = f.parentElement, box = d && d.readyState === 'complete' && d.querySelector('[data-q="learn"]'); if (!box || !f.offsetWidth) return;
      let lay = pg.querySelector(':scope > .hear-pg'); if (lay && lay._d === d) return;
      if (d.fonts.status !== 'loaded') { d.fonts.ready.then(pages); return; }      // the words' own letters first: another font is wider
      if (lay) lay.remove();
      lay = document.createElement('div'); lay.className = 'hear-pg'; lay._d = d;
      const W = f.offsetWidth, H = f.offsetHeight, st = d.createElement('style');
      st.textContent = '@media screen{.chip.hk{box-sizing:border-box;padding-right:var(--hear-r)!important;font-size:calc(var(--hear-fs) * var(--hear-k))!important}}'; d.head.append(st);      // the printed page stays as it was
      const words = box.querySelector('.words'), h = words && words.offsetHeight, rows = [];
      const TRY = [[198, 1, 0], [116, 1, 1], [80, 1, 2], [44, 1, 3], [44, .92, 3], [44, .85, 3], [44, .78, 3], [80, .92, 2], [80, .85, 2], [80, .78, 2]];      // [px of the 794 px wide page, size of the words, look of the buttons]
      const set = (c, k) => { c.style.setProperty('--hear-r', TRY[k][0] + 'px'); c.style.setProperty('--hear-k', TRY[k][1]); };
      if (words) words.querySelectorAll('.chip').forEach(c => {
        const w = c.querySelector(':scope > b'), ar = c.querySelector('.arw [lang="ar"]'), en = w && A.has('en', w.textContent), a = ar && A.has('ar', ar.textContent);
        if (en || a) { c.style.setProperty('--hear-fs', getComputedStyle(c).fontSize); rows.push([c, 0, en && w, a && ar]); }
      });
      rows.forEach(r => r[0].classList.add('hk'));
      const fit = low => TRY.findIndex((_, i) => { rows.forEach(r => set(r[0], i)); return words.offsetHeight <= h && (TRY[i][2] !== 3 || rows.every(r => r[0].offsetHeight > low)); });
      let k = fit(54); if (k < 0) k = fit(0);      // the same for the whole box, then each line takes the largest that still fits
      if (k < 0) rows.splice(0).forEach(r => r[0].classList.remove('hk'));
      rows.forEach(r => { let i = 0; while (i < k && (set(r[0], i), words.offsetHeight > h || TRY[i][2] === 3)) i++; set(r[0], i); r[1] = TRY[i][2]; });
      rows.forEach(([c, size, w, ar]) => {
        const r = c.getBoundingClientRect(), p = document.createElement('div'); p.className = 'hear-p hear-s' + size;
        p.style.setProperty('--bh', Math.min(3.8, (size === 3 ? (r.height - 9) / 2 : r.height - 6) / W * 100) + 'cqw');      // inside the line's box, also one above the other
        p.style.right = (W - r.right + 8) / W * 100 + '%'; p.style.top = (r.top + r.height / 2) / H * 100 + '%';
        [['en', w, ['English', 'EN', '', '']], ['ar', ar, ['العربية', 'ع', '', '']]].forEach(([l, x, n]) => { if (x) { const b = button(l, x.textContent); b.dataset.l = n[size]; p.append(b); } });
        lay.append(p);
      });
      pg.append(lay);
    });
  }
  // a tap plays the word and nothing else: the slide does not move on and no problem is picked
  const mine = e => e.target && e.target.closest && e.target.closest('.hear-b');
  ['pointerdown', 'pointerup', 'mousedown', 'mouseup', 'touchstart', 'touchend', 'dblclick'].forEach(t => window.addEventListener(t, e => { if (mine(e)) e.stopPropagation(); }, { capture: true, passive: true }));
  window.addEventListener('click', e => { const b = mine(e); if (!b) return; e.stopPropagation(); e.preventDefault();
    if (b === onB) stop(); else play(b.dataset.hear, b.dataset.word, b); }, true);
  window.addEventListener('keydown', e => { if (mine(e) && (e.key === ' ' || e.key === 'Enter')) e.stopPropagation(); }, true);
  A.ready = fetch(DIR + 'audio.json').then(r => (r.ok ? r.json() : D)).then(d => {
    D = d; slides(); lists(); pages();
    document.addEventListener('load', e => { if (e.target.classList && e.target.classList.contains('hframe')) pages(); }, true);
    // a Learn slide that is already open is laid out again, so its picture keeps clear of the wider lines
    const on = stage.querySelector('section.on[data-sec="Learn"]'), nav = window.AwsajPlayer && window.AwsajPlayer.nav;
    if (on && nav && nav.mode() === 'slides') nav.go(nav.cur());
    let t = 0; new MutationObserver(m => { if (!t && m.some(x => x.addedNodes.length)) t = setTimeout(() => { t = 0; lists(); pages(); }, 120); })
      .observe(document.body, { childList: true, subtree: true });
  }).catch(() => { });
})();
