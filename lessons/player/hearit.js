/* Hear it (Tim, 25 Dec): a sound button beside each key word, one for English and one for Arabic, on the "Let's learn" slide
   and in the Support tab's Key words. The sounds are saved files (wordcards/audio/*.mp3), so they are the same on every
   device. wordcards/audio.json says which file goes with which word: { en: { "side": "en-side" }, ar: { "ضلع": "ar-side" } }.
   A word with no file gets no button. How the files are made: lessons/_kit/hearit/README.md.
   The buttons have no words and no svg inside, so a slide's own words and pictures do not change (Show answer, Steps and the
   tools find a problem by them).
   Every line of the key word box (Tim, 26 Dec 2026): after the word comes what it means, and the Rule and the Say it line have an
   English and an Arabic button too. English lines are read by the computer's own voice (wordproblem.js picks it; no voice, no
   button). Arabic lines are saved recordings, and their words show in a bar with an X. Data: lines/index.json { lesson: pack },
   lines/<pack>.json and .bin, made by lessons/_kit/hearit/lines.py. A line has its Arabic only while its English is the same.
   window.AwsajHear: ready (a promise), has(lang, word), play(lang, word), stop(), key(element) = a line's key. */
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
.hear-p.hear-ln>.hear-b{height:var(--bh)}
/* the Rule and the Say it line on the slide: the two buttons after the last word */
.hear-l{display:inline-flex;gap:8px;margin-left:14px;vertical-align:middle;white-space:nowrap}
.hear-l>.hear-b{width:auto;height:44px;padding:0 10px 0 42px;background-position:7px center;background-size:30px;color:#0D47A1;font:700 22px/1 Lexend,Arial,sans-serif}
.hear-l>.hear-b.on{color:#1A1614}
.hear-l>.hear-b::after{content:attr(data-l)}
.hear-b[hidden]{display:none!important}
.hear-bar{position:fixed;z-index:59;display:flex;align-items:center;gap:16px;box-sizing:border-box;padding:8px 10px 8px 18px;background:#fff;border:4px solid #1E8C80;border-radius:16px;box-shadow:0 4px 16px rgba(0,0,0,.2)}
.hear-bar>div{flex:1;direction:rtl;text-align:center;font:700 30px/1.4 "Noto Naskh Arabic","Segoe UI",Tahoma,Arial,sans-serif;color:#1E6F66;text-wrap:balance}
.hear-bar>button{flex:none;width:52px;height:52px;padding:0;border:3px solid #1A1614;border-radius:14px;background:#fff;color:#1A1614;cursor:pointer;touch-action:manipulation}
.hear-bar svg{display:block;width:28px;height:28px;margin:auto;fill:none;stroke:currentColor;stroke-width:3.5;stroke-linecap:round}
.hear-bar>button:focus-visible{outline:4px solid #1E8C80;outline-offset:2px}
@media print{.hear-b,.hear-pg,.hear-bar{display:none!important}}`;
  document.head.appendChild(css);
  let N = {}, url = '', run = 0, bar = null, barB = null;      // N: this lesson's lines
  const packs = {};
  const VO = () => window.AwsajWordProblem || {}, LDIR = me.replace(/hearit\.js.*$/, '') + 'lines/', slug = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || L.id;
  function stop() { run++; if (au) { au.pause(); au = null; } if (url) { URL.revokeObjectURL(url); url = ''; } if (VO().hush) VO().hush(); if (onB) onB.classList.remove('on'); onB = null; }
  function play(lang, word, b) {
    stop(); const f = (D[lang] || {})[key(word)]; if (!f) return false;
    const a = au = new Audio(DIR + 'audio/' + f + '.mp3'); if (lang === 'en') a.playbackRate = 0.75;   // Tim, 26 Dec: words at .75; the Arabic files are already that slow
    if (b) { onB = b; b.classList.add('on'); }
    const l = b && b._line, me = run, end = () => { if (me !== run) return; if (l) line(lang, l, b, me); else stop(); };      // the word, then what it means
    a.onended = a.onerror = end;
    const p = a.play(); if (p && p.catch) p.catch(end);
    return true;
  }
  /* ---- the lines: what a word means, the Rule, the Say it ---- */
  async function line(lang, l, b, me) {
    if (lang === 'en') { if (!VO().read || !VO().read(l[3], () => { if (me === run) stop(); })) stop(); return; }
    let from = '';
    try {
      from = l[5] || N._pack; packs[from] = packs[from] || fetch(LDIR + from + '.bin').then(x => { if (!x.ok) throw new Error(x.status); return x.arrayBuffer(); });
      const buf = await packs[from]; if (me !== run) return;
      url = URL.createObjectURL(new Blob([buf.slice(l[1], l[1] + l[2])], { type: 'audio/webm' }));
      const a = au = new Audio(url); a.onended = a.onerror = () => { if (au === a) stop(); };
      await a.play();
    } catch (e) { if (me === run) { if (!au) delete packs[from]; stop(); } }
  }
  // the key of a line: its English with no spaces, capitals or last full stop, a blank is one _ (key() in lines.py is the same)
  function lineKey(el) {
    const c = el.cloneNode(true); c.querySelectorAll('.sbox,.jbox,.gapbox,.blank').forEach(x => x.replaceWith('_')); c.querySelectorAll('svg,style,script,.arw,.hear-b,.hear-l,.hear-br').forEach(x => x.remove());
    if (el.classList.contains('chip')) { const w = c.querySelector('b'); if (w) w.remove(); c.textContent = c.textContent.replace(/^\s*=\s*/, ''); }
    return c.textContent.replace(/[\u0600-\u06ff][\s\S]*$/, '').replace(/[\s★]+/g, '').replace(/_+/g, '_').toLowerCase().replace(/\.+$/, '');
  }
  const lineOf = el => N[lineKey(el)];
  // the Arabic words in a bar with an X: on a slide over its title, in the PDF view at the bottom
  function hide() { if (bar) bar.remove(); bar = null; if (barB) barB.setAttribute('aria-pressed', 'false'); barB = null; }
  function show(t, b) {
    hide(); barB = b; b.setAttribute('aria-pressed', 'true');
    bar = document.createElement('div'); bar.className = 'hear-bar'; const w = document.createElement('div'), x = document.createElement('button');
    w.lang = 'ar'; w.dir = 'rtl'; w.textContent = t; x.type = 'button'; x.title = 'Close the Arabic'; x.setAttribute('aria-label', x.title);
    x.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>';
    bar.append(w, x); document.body.append(bar); put();
  }
  function put() {
    if (!bar) return; const sec = barB.closest('section'), w = bar.firstChild, s = bar.style;
    if (sec) {
      const q = sec.getBoundingClientRect(), g = sec.querySelector(':scope > .bar'), k = g && g.getBoundingClientRect(), low = k ? k.bottom : q.top + q.height * .13, top = stage.parentElement.getBoundingClientRect().top;
      s.left = q.left + 'px'; s.width = q.width + 'px';
      let f = 30; do w.style.fontSize = f + 'px'; while (bar.offsetHeight > low - top - 4 && --f > 19);      // it covers the title and nothing under it
      s.top = Math.max(top + 2, low - bar.offsetHeight) + 'px';
    } else {
      const r = document.getElementById('sheet').getBoundingClientRect(), g = document.getElementById('guide'), q = g && g.classList.contains('open') ? g.getBoundingClientRect() : null;
      const l = Math.max(r.left, 76), e = q && q.width && q.left > innerWidth / 2 ? Math.min(r.right, q.left) : r.right;
      s.left = l + 12 + 'px'; s.width = e - l - 24 + 'px'; let f = 30; do w.style.fontSize = f + 'px'; while (bar.offsetHeight > innerHeight * .22 && --f > 21);
      s.top = Math.min(innerHeight, r.bottom) - bar.offsetHeight - 8 + 'px';
    }
  }
  let mute = null;
  const voiced = () => !!(VO().voice && VO().voice()), voices = () => { const no = !voiced(); document.querySelectorAll('.hear-b[data-line="en"]').forEach(b => { b.hidden = no; });
    if (no !== mute) { mute = no; document.querySelectorAll('.hear-pg').forEach(x => { x.remove(); }); pages(); } };      // with one button there is room for its whole name
  function tap(b) {
    if (b === onB) { stop(); hide(); return; }
    const lang = b.dataset.hear || b.dataset.line, l = b._line; hide();
    if (lang === 'ar' && l) show(b.dataset.word ? b.dataset.word + ': ' + l[0] : l[0], b);
    if (b.dataset.word) { play(lang, b.dataset.word, b); return; }
    stop(); onB = b; b.classList.add('on'); line(lang, l, b, run);
  }
  const NAME = { en: 'English', ar: 'العربية' };
  function lineButton(lang, l, what) {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'hear-b'; b.dataset.line = lang; b._line = l; b.dataset.l = NAME[lang];
    b.setAttribute('aria-label', `Hear the ${what} in ${lang === 'ar' ? 'Arabic' : 'English'}`); if (lang === 'en') b.hidden = !voiced(); else b.setAttribute('aria-pressed', 'false'); return b;
  }
  const A = window.AwsajHear = { has: (l, w) => !!(D[l] || {})[key(w)], play, stop, key: lineKey };
  function button(lang, word) {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'hear-b'; b.dataset.hear = lang; b.dataset.word = key(word);
    b.setAttribute('aria-label', `Hear ${lang === 'ar' ? 'the Arabic word' : 'the word'} ${key(word)}`); return b;
  }
  function slides() {
    stage.querySelectorAll('section[data-sec="Learn"] .chip').forEach(c => {
      if (c.querySelector('.hear-b')) return;
      const w = c.querySelector(':scope > b'), ar = c.querySelector('.arw [lang="ar"]'), l = lineOf(c);
      if (w && A.has('en', w.textContent)) { const br = document.createElement('span'); br.className = 'hear-br'; w.after(button('en', w.textContent), br);
        const m = br.nextSibling; if (m && m.nodeType === 3) m.data = m.data.replace(/^(\s*=) /, '$1\u00a0'); }   // the = stays with the meaning, never alone at the end of a line
      if (ar && A.has('ar', ar.textContent)) ar.before(button('ar', ar.textContent));
      c.querySelectorAll('.hear-b').forEach(b => { b._line = l; });
    });
    stage.querySelectorAll('section[data-sec="Learn"] :is(.rule,.say)').forEach(c => {
      if (c.querySelector('.hear-l')) return; const l = lineOf(c); if (!l) return;
      const p = document.createElement('span'), what = c.classList.contains('rule') ? 'Rule' : 'Say it'; p.className = 'hear-l'; p.append(lineButton('en', l, what), lineButton('ar', l, what)); c.append(p);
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
      if (lay) lay.remove(); d.querySelectorAll('.hk,.hkl').forEach(c => c.classList.remove('hk', 'hkl'));
      lay = document.createElement('div'); lay.className = 'hear-pg'; lay._d = d;
      const W = f.offsetWidth, H = f.offsetHeight, st = d.createElement('style');
      st.textContent = '@media screen{.chip.hk{box-sizing:border-box;padding-right:var(--hear-r)!important;font-size:calc(var(--hear-fs) * var(--hear-k))!important}.hkl{font-size:calc(var(--hear-fs) * var(--hear-k))!important}}'; d.head.append(st);      // the printed page stays as it was
      const words = box.querySelector('.words'), h = words && words.offsetHeight, rows = [];
      const TRY = [[198, 1, 0], [116, 1, 1], [80, 1, 2], [44, 1, 3], [44, .92, 3], [44, .85, 3], [44, .78, 3], [80, .92, 2], [80, .85, 2], [80, .78, 2]];      // [px of the 794 px wide page, size of the words, look of the buttons]
      const set = (c, k) => { c.style.setProperty('--hear-r', TRY[k][0] + 'px'); c.style.setProperty('--hear-k', TRY[k][1]); };
      if (words) words.querySelectorAll('.chip').forEach(c => {
        const w = c.querySelector(':scope > b'), ar = c.querySelector('.arw [lang="ar"]'), en = w && A.has('en', w.textContent), a = ar && A.has('ar', ar.textContent);
        if (en || a) { c.style.setProperty('--hear-fs', getComputedStyle(c).fontSize); rows.push([c, 0, en && w, a && ar, lineOf(c)]); }
      });
      rows.forEach(r => r[0].classList.add('hk'));
      const fit = low => TRY.findIndex((_, i) => { rows.forEach(r => set(r[0], i)); return words.offsetHeight <= h && (TRY[i][2] !== 3 || rows.every(r => r[0].offsetHeight > low)); });
      let k = fit(54); if (k < 0) k = fit(0);      // the same for the whole box, then each line takes the largest that still fits
      if (k < 0) rows.splice(0).forEach(r => r[0].classList.remove('hk'));
      rows.forEach(r => { let i = 0; while (i < k && (set(r[0], i), words.offsetHeight > h || TRY[i][2] === 3)) i++; set(r[0], i); r[1] = TRY[i][2]; });
      rows.forEach(([c, size, w, ar, l]) => {
        const r = c.getBoundingClientRect(), p = document.createElement('div'); p.className = 'hear-p hear-s' + size;
        p.style.setProperty('--bh', Math.min(3.8, (size === 3 ? (r.height - 9) / 2 : r.height - 6) / W * 100) + 'cqw');      // inside the line's box, also one above the other
        p.style.right = (W - r.right + 8) / W * 100 + '%'; p.style.top = (r.top + r.height / 2) / H * 100 + '%';
        [['en', w, ['English', 'EN', '', '']], ['ar', ar, ['العربية', 'ع', '', '']]].forEach(([g, x, n]) => { if (x) { const b = button(g, x.textContent); b.dataset.l = n[size]; b._line = l; p.append(b); } });
        lay.append(p);
      });
      // the Rule and the Say it: the pair goes after the last word; shorter names, then smaller words, where the last line has no room
      if (words) words.querySelectorAll('.rule,.stem').forEach(c => {
        const l = lineOf(c); if (!l) return; const fs = parseFloat(getComputedStyle(c).fontSize), right = c.getBoundingClientRect().right, q = box.getBoundingClientRect(), wide = voiced() ? [196, 122, 74] : [104, 66, 44];
        const end = at => (at.m > q.bottom - 44 ? Math.min(right, q.right - 38) : right);      // the page's feedback button sits in the corner of the box
        const last = () => { const g = d.createRange(); g.selectNodeContents(c); const q = [...g.getClientRects()].filter(r => r.width > 1), z = q[q.length - 1]; return z && { r: Math.max(...q.filter(r => r.bottom > z.top + 3).map(r => r.right)), m: (z.top + z.bottom) / 2, h: z.height }; };
        let at = null, size = 0;
        find: for (const k of [1, .96, .92, .88, .84, .8]) {
          if (k < 1) { c.style.setProperty('--hear-fs', fs + 'px'); c.style.setProperty('--hear-k', k); c.classList.add('hkl'); if (words.offsetHeight > h) continue; }
          for (size = 0; size < 3; size++) { at = last(); if (at && at.r + wide[size] < end(at)) break find; } at = null;
        }
        if (!at) { c.classList.remove('hkl'); return; }
        const p = document.createElement('div'), what = c.classList.contains('rule') ? 'Rule' : 'Say it'; p.className = 'hear-p hear-ln hear-s' + size;
        p.style.setProperty('--bh', Math.min(3.8, Math.max(2.9, at.h / W * 100)) + 'cqw'); p.style.left = (at.r + 10) / W * 100 + '%'; p.style.top = at.m / H * 100 + '%';
        ['en', 'ar'].forEach(x => { const b = lineButton(x, l, what); b.dataset.l = { en: ['English', 'EN', ''], ar: ['العربية', 'ع', ''] }[x][size]; p.append(b); });
        lay.append(p);
      });
      pg.append(lay);
    });
  }
  // a tap plays the word and nothing else: the slide does not move on and no problem is picked
  const P = () => window.AwsajPlayer && window.AwsajPlayer.nav;
  const mine = e => e.target && e.target.closest && e.target.closest('.hear-b,.hear-bar');
  ['pointerdown', 'pointerup', 'mousedown', 'mouseup', 'touchstart', 'touchend', 'dblclick'].forEach(t => window.addEventListener(t, e => { if (mine(e)) e.stopPropagation(); }, { capture: true, passive: true }));
  window.addEventListener('click', e => { const b = mine(e); if (!b) return; e.stopPropagation(); e.preventDefault();
    if (b.classList.contains('hear-bar')) { if (e.target.closest('button')) { stop(); hide(); } } else tap(b); }, true);
  window.addEventListener('keydown', e => { if (mine(e) && (e.key === ' ' || e.key === 'Enter')) e.stopPropagation(); }, true);
  const get = f => fetch(f).then(r => (r.ok ? r.json() : {})).catch(() => ({}));
  A.ready = Promise.all([fetch(DIR + 'audio.json').then(r => (r.ok ? r.json() : D)), get(LDIR + 'index.json').then(x => (x[slug] ? get(LDIR + x[slug] + '.json').then(q => Object.assign(q, { _pack: x[slug] })) : {}))]).then(([d, q]) => {
    D = d; N = q; mute = !voiced(); slides(); lists(); pages();
    document.addEventListener('load', e => { if (e.target.classList && e.target.classList.contains('hframe')) pages(); }, true);
    // a Learn slide that is already open is laid out again, so its picture keeps clear of the wider lines
    const on = stage.querySelector('section.on[data-sec="Learn"]'), nav = window.AwsajPlayer && window.AwsajPlayer.nav;
    if (on && nav && nav.mode() === 'slides') nav.go(nav.cur());
    let t = 0; new MutationObserver(m => { if (!t && m.some(x => x.addedNodes.length)) t = setTimeout(() => { t = 0; lists(); pages(); }, 120); })
      .observe(document.body, { childList: true, subtree: true });
    // the slide or the view changes: the sound stops and the bar goes
    const now = () => (P() && P().mode ? P().mode() : '') + [...stage.children].indexOf(stage.querySelector('section.on')); let was = now();
    new MutationObserver(() => { const n = now(); if (n !== was) { was = n; stop(); hide(); } }).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['class'] });
    window.addEventListener('resize', put); window.addEventListener('pagehide', stop); voices();
    if (window.speechSynthesis && speechSynthesis.addEventListener) speechSynthesis.addEventListener('voiceschanged', voices); setTimeout(voices, 1500);
  }).catch(() => { });
})();
