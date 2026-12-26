/* Word problems in English and Arabic (Tim, 26 Dec 2026, "Hear it and see the Arabic"): two buttons on a word problem.
   English: the computer's own voice reads the problem. Arabic: a saved recording (most computers have no Arabic voice), and the
   Arabic words show under the problem; a second tap stops the sound and takes them away.
   On slides the buttons are in the title bar, after the part's name: the corners of a slide often hold the answer line. In the PDF view they are beside the page, for the picked problem, and the
   Arabic words show in a strip at the top or bottom of the screen. Nothing of this prints.
   Data: lessons/papers/<slug>/arabic.json { "<English>": [Arabic, start, length] } and wordproblems/<slug>.bin (the lesson's
   sounds in one file, loaded on the first tap), both made by lessons/_kit/hearit/problems.py. A problem gets its buttons only
   while its English is exactly the English in the data, so a changed problem never shows old Arabic.
   window.AwsajWordProblem: ready (a promise), stop(). */
(function () {
  'use strict';
  const L = window.LESSON, P = window.AwsajPlayer, stage = document.getElementById('stage');
  if (window.AwsajWordProblem || !L || L.paper || !stage || !P) return;
  const me = [...document.scripts].map(s => s.src).find(s => /\/player\/wordproblem\.js/.test(s)) || '', DIR = me.replace(/wordproblem\.js.*$/, '') + 'wordproblems/';
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || L.id;
  const synth = window.speechSynthesis, RATE = 0.75;
  const norm = s => String(s || '').replace(/★/g, '').replace(/\s+/g, ' ').trim();
  let D = {}, pack = null, au = null, url = '', run = 0, onB = null;
  const spk = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>';
  const css = document.createElement('style'); css.id = 'wpCss';
  css.textContent = `
.wp-bs{display:flex;gap:12px;direction:ltr;flex:none}
.wp-pdf{position:fixed;z-index:59;flex-direction:column;gap:10px}
.wp-pdf .wp-b{height:52px;padding:0 14px;font-size:19px;gap:8px;justify-content:center;box-shadow:0 2px 8px rgba(0,0,0,.18)}
.wp-pdf .wp-b svg{width:24px;height:24px}
.bar>.wp-bs{margin:-8px auto -8px 28px}
.wp-b{display:inline-flex;align-items:center;gap:9px;height:54px;padding:0 17px;box-sizing:border-box;border:3px solid #1565C0;border-radius:14px;background:#EAF3FD;color:#0D47A1;font:700 25px/1 Lexend,Andika,Arial,sans-serif;cursor:pointer;touch-action:manipulation;white-space:nowrap}
.wp-b svg{width:28px;height:28px;fill:currentColor;flex:none}
.wp-b.on{background:#F6C96A;border-color:#1A1614;color:#1A1614}
.wp-b:focus-visible{outline:4px solid #1A1614;outline-offset:2px}
.wp-b[hidden],.wp-s,.wp-short .wp-l,.bar.wp-tight>small{display:none}
.wp-b i{font-style:normal}
.wp-short .wp-s{display:inline}
.bar.wp-short>.wp-bs{margin-left:14px;gap:8px}.bar.wp-short .wp-b{padding:0 11px;gap:6px}
.wp-ar{direction:rtl;font:700 .86em/1.5 "Noto Naskh Arabic","Segoe UI",Tahoma,Arial,sans-serif;color:#1E6F66;margin-top:.12em;text-wrap:balance}
.wp-strip{position:fixed;z-index:60;box-sizing:border-box;display:flex;align-items:center;gap:16px;background:#fff;border:4px solid #1E8C80;border-radius:16px;padding:10px 14px 10px 24px;box-shadow:0 6px 22px rgba(0,0,0,.25)}
.wp-strip .wp-ar{flex:1;margin:0;font-size:30px;text-align:center}
.wp-strip button{flex:none;width:48px;height:48px;border:2px solid #1A1614;border-radius:12px;background:#fff;color:#1A1614;font:700 24px/1 Lexend,Arial,sans-serif;cursor:pointer}
@media print{.wp-bs,.wp-ar,.wp-strip{display:none!important}}`;
  document.head.appendChild(css);

  /* ---- the sounds ---- */
  function stop() {
    run++;
    if (au) { au.pause(); au = null; } if (url) { URL.revokeObjectURL(url); url = ''; }
    if (synth) { try { synth.cancel(); } catch (e) { } }
    if (onB) onB.classList.remove('on'); onB = null;
  }
  // an English voice: a natural one first, then one from the US. Some versions of Edge list voices with no name: not those
  function voice() {
    if (!synth) return null;
    const v = synth.getVoices().filter(x => x && x.name && /^en\b/i.test(x.lang || '')), us = x => /^en[-_]US/i.test(x.lang);
    return v.find(x => us(x) && /natural/i.test(x.name)) || v.find(x => us(x) && /google/i.test(x.name)) || v.find(us) || v[0] || null;
  }
  // what the voice says: QR 3 is "3 riyals", 60 dh is "60 dirhams"
  const say = t => t.replace(/QR\s?(\d[\d,.]*\d|\d)/g, (m, n) => n + (n === '1' ? ' riyal' : ' riyals')).replace(/(\d)\s?dh\b/g, '$1 dirhams')
    .replace(/(\d)\s?cm\b/g, '$1 centimeters').replace(/(\d)\s?km\b/g, '$1 kilometers').replace(/(\d)\s?kg\b/g, '$1 kilograms').replace(/(\d)\s?m\b/g, '$1 meters');
  // one sentence at a time: Chrome stops a voice that talks for more than about 14 seconds
  function english(t, b) {
    const v = voice(); if (!v) return;
    begin(b); const me = run, q = say(t).match(/[^.?!]+(?:[.?!](?=\d)[^.?!]*)*[.?!]*/g) || [t]; let i = 0;
    (function next() {
      if (me !== run) return; if (i >= q.length) { stop(); return; }
      const u = new SpeechSynthesisUtterance(q[i++].trim()); u.voice = v; u.lang = v.lang; u.rate = RATE; u.onend = next; u.onerror = () => { if (me === run) stop(); };
      synth.speak(u);
    })();
  }
  async function arabic(r, b) {
    begin(b); const me = run;
    try {
      pack = pack || fetch(DIR + slug + '.bin').then(x => { if (!x.ok) throw new Error(x.status); return x.arrayBuffer(); });
      const buf = await pack; if (me !== run) return;
      url = URL.createObjectURL(new Blob([buf.slice(r[1], r[1] + r[2])], { type: 'audio/webm' }));
      const a = au = new Audio(url); a.onended = a.onerror = () => { if (au === a) stop(); };
      await a.play();
    } catch (e) { pack = au ? pack : null; if (me === run) stop(); }
  }
  function begin(b) { stop(); if (window.AwsajHear) window.AwsajHear.stop(); onB = b; b.classList.add('on'); }

  /* ---- the Arabic words ---- */
  let strip = null, pdf = null, shown = null;                      // shown: the slide's Arabic line now, { el, b }
  function words(t) { const d = document.createElement('div'); d.className = 'wp-ar'; d.lang = 'ar'; d.dir = 'rtl'; d.textContent = t; return d; }
  function hide() {
    if (strip) { strip.remove(); strip = null; }
    if (shown) { const s = shown; shown = null; s.el.remove(); s.b.setAttribute('aria-pressed', 'false'); refit(s.sec); }
    if (pdf) pdf.querySelectorAll('.wp-b').forEach(x => { if (x.dataset.wp === 'ar') x.setAttribute('aria-pressed', 'false'); });
  }
  const refit = sec => { if (sec.classList.contains('on')) P.refit(); };
  // the PDF view's free area: between the pens and the Guide, above the bottom bar
  function area() {
    const r = document.getElementById('sheet').getBoundingClientRect(), g = document.getElementById('guide'), q = g && g.classList.contains('open') ? g.getBoundingClientRect() : null;
    return { l: Math.max(r.left, 76), t: r.top, r: q && q.width && q.left > innerWidth / 2 ? Math.min(r.right, q.left) : r.right, b: Math.min(innerHeight, r.bottom) };
  }
  function showStrip(t) {
    const a = area(), h = pdf && pdf._host && pdf._host(), low = h && (h.top + h.bottom) / 2 > (a.t + a.b) / 2;
    strip = document.createElement('div'); strip.className = 'wp-strip';
    const x = document.createElement('button'); x.type = 'button'; x.textContent = '✕'; x.setAttribute('aria-label', 'Close the Arabic'); x.onclick = () => { stop(); hide(); };
    strip.append(x, words(t)); document.body.appendChild(strip);
    strip.style.left = a.l + 12 + 'px'; strip.style.width = Math.max(320, a.r - a.l - 36 - (pdf ? pdf.offsetWidth : 0)) + 'px';
    if (low) strip.style.top = a.t + 12 + 'px'; else strip.style.bottom = innerHeight - a.b + 12 + 'px';      // away from the problem
  }

  /* ---- the buttons ---- */
  function tap(b) {
    const t = b.dataset.t, r = D[t]; if (!r) return;
    if (b.dataset.wp === 'en') { if (b === onB) stop(); else english(t, b); return; }
    const open = b.getAttribute('aria-pressed') === 'true'; stop(); hide(); if (open) return;
    b.setAttribute('aria-pressed', 'true');
    const sec = b.closest('section');
    if (sec) { const el = words(r[0]); sec.querySelector('.prompt').appendChild(el); shown = { el, b, sec }; refit(sec); } else showStrip(r[0]);
    arabic(r, b);
  }
  function pair(t) {
    const d = document.createElement('div'); d.className = 'wp-bs';
    [['en', 'English', 'Hear the problem in English'], ['ar', 'العربية', 'Hear and see the problem in Arabic']].forEach(([k, w, tip]) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'wp-b'; b.dataset.wp = k; b.dataset.t = t; b.title = tip; b.setAttribute('aria-label', tip);
      b.innerHTML = spk + '<i class="wp-l"></i><i class="wp-s"></i>'; b.children[1].textContent = w; b.children[2].textContent = k === 'ar' ? 'ع' : 'EN'; if (k === 'ar') b.setAttribute('aria-pressed', 'false'); else b.hidden = !voice();
      d.appendChild(b); });
    return d;
  }
  // the problem's words, without what this file or the menus added
  function wordsOf(p) { const c = p.cloneNode(true); c.querySelectorAll('.wp-ar,svg,style,script,.pm').forEach(x => x.remove()); return norm(c.textContent); }
  function slides() {
    stage.querySelectorAll('section').forEach(s => {
      if (s.querySelector('.wp-bs')) return;
      const ps = s.querySelectorAll('.prompt'); if (ps.length !== 1) return;
      const t = wordsOf(ps[0]); const bar = s.querySelector(':scope > .bar'), nm = bar && bar.querySelector(':scope > span'); if (D[t] && nm) nm.after(pair(t));
    });
  }
  // a title bar that also holds the Make it, See it, Write it row: the lesson's name goes first, then the buttons get short names
  function bars() {
    const b = stage.querySelector('section.on > .bar:has(> .wp-bs)'); if (!b) return;
    const over = () => { const q = b.getBoundingClientRect(), e = [...b.children].filter(x => x.offsetWidth); return b.scrollWidth > b.clientWidth + 1 || e.some(x => x.getBoundingClientRect().right > q.right + 1); };
    for (const c of ['wp-tight', 'wp-short']) if (!b.classList.contains(c) && over()) b.classList.add(c);
  }
  // the PDF view: one pair of buttons for the problem that is picked (the yellow ring), beside the page, the same size at any zoom
  const longest = () => Object.keys(D).sort((a, b) => b.length - a.length);
  function page() {
    const c = P.nav && P.nav.mode && P.nav.mode() === 'sheet' && P.currentProblem ? P.currentProblem() : null; let t = '', host = null, f = null;
    if (c) for (const x of document.querySelectorAll('.hpage iframe.hframe')) {
      const d = x.contentDocument, h = d && [...d.querySelectorAll('[data-q]')].find(y => y.dataset.q === c.key); if (!h) continue;
      const k = h.cloneNode(true); k.querySelectorAll('svg,style,script').forEach(y => y.remove()); const w = norm(k.textContent);
      t = longest().find(y => w.includes(y)) || ''; host = h; f = x; break;
    }
    if (pdf && pdf._t !== t) { pdf.remove(); pdf = null; }
    if (!t) return;
    if (!pdf) { pdf = pair(t); pdf.classList.add('wp-pdf'); pdf._t = t; document.body.appendChild(pdf);
      pdf._host = () => { const fr = f.getBoundingClientRect(), k = fr.height / (f.offsetHeight || 1), q = host.getBoundingClientRect(); return { top: fr.top + q.top * k, bottom: fr.top + q.bottom * k }; }; }
    const a = area(); pdf.style.left = a.r - pdf.offsetWidth - 12 + 'px'; pdf.style.top = (a.t + a.b - pdf.offsetHeight) / 2 + 'px';
  }
  // a tap is only for the button: the slide does not move on and no problem is picked
  const mine = e => e.target && e.target.closest && e.target.closest('.wp-b');
  ['pointerdown', 'pointerup', 'mousedown', 'mouseup', 'touchstart', 'touchend', 'dblclick'].forEach(t => window.addEventListener(t, e => { if (mine(e)) e.stopPropagation(); }, { capture: true, passive: true }));
  window.addEventListener('click', e => { const b = mine(e); if (!b) return; e.stopPropagation(); e.preventDefault(); tap(b); }, true);
  window.addEventListener('keydown', e => { if (mine(e) && (e.key === ' ' || e.key === 'Enter')) e.stopPropagation(); }, true);
  const enOn = () => { const no = !voice(); document.querySelectorAll('.wp-b[data-wp="en"]').forEach(b => { b.hidden = no; }); };
  if (synth && synth.addEventListener) synth.addEventListener('voiceschanged', enOn);
  window.addEventListener('pagehide', stop); window.addEventListener('resize', () => { if (pdf) page(); });

  const A = window.AwsajWordProblem = { stop: () => { stop(); hide(); } };
  A.ready = fetch(DIR + 'index.json').then(r => (r.ok ? r.json() : [])).then(ix => (ix.includes(slug) ? fetch(DIR + '../../papers/' + slug + '/arabic.json').then(r => (r.ok ? r.json() : {})) : {})).then(d => {
    D = d; if (!Object.keys(D).length) return;
    slides();
    let was = null, t = 0;
    const look = () => { t = 0; const on = stage.querySelector('section.on'), k = (P.nav && P.nav.mode ? P.nav.mode() : '') + (on ? [...stage.children].indexOf(on) : '') + ((P.currentProblem && P.currentProblem()) || {}).key;
      if (was !== null && k !== was) A.stop(); was = k; slides(); page(); enOn(); bars(); };
    new MutationObserver(() => { if (!t) t = setTimeout(look, 120); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
    look();
  }).catch(() => { });
})();
