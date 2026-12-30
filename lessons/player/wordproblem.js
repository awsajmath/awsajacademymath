/* Word problems in English and Arabic (Tim, 26 Dec 2026, "Hear it and see the Arabic"): two buttons on a word problem.
   English: the computer's own voice reads the problem. Arabic: a saved recording (most computers have no Arabic voice), and the
   Arabic words show under the problem; the X beside them, or a second tap, stops the sound and takes them away.
   On slides the buttons are in the title bar, after the part's name: the corners of a slide often hold the answer line. In the PDF view they are beside the page, for the picked problem; when the
   problem is magnified, or its Arabic is open, they are in a bar under it and the page is fitted above the bar. Nothing of this prints.
   Data: lessons/papers/<slug>/arabic.json { "<English>": [Arabic, start, length] } and wordproblems/<slug>.bin (the lesson's
   sounds in one file, loaded on the first tap), both made by lessons/_kit/hearit/problems.py. A problem that tells what someone
   says or thinks ("Is Omar right?") and has no Arabic yet gets the English button alone. A problem gets its buttons only
   while its English is exactly the English in the data, so a changed problem never shows old Arabic.
   window.AwsajWordProblem: ready (a promise), stop(), voice(), read(text, when done), hush(). */
(function () {
  'use strict';
  const L = window.LESSON, P = window.AwsajPlayer, stage = document.getElementById('stage');
  if (window.AwsajWordProblem || !L || L.paper || !stage || !P) return;
  const me = [...document.scripts].map(s => s.src).find(s => /\/player\/wordproblem\.js/.test(s)) || '', DIR = me.replace(/wordproblem\.js.*$/, '') + 'wordproblems/';
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || L.id;
  const synth = window.speechSynthesis, RATE = 0.75;
  // the page has a fraction's two numbers in two boxes (56), the data has 5 6: compare without the spaces
  const bare = s => String(s || '').replace(/[★\s]+/g, '');
  let D = {}, K = {}, pack = null, au = null, url = '', run = 0, onB = null;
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
.wp-b[hidden],.wp-bs[hidden],.wp-s,.wp-short .wp-l,.bar.wp-tight>small{display:none}
.wp-b i{font-style:normal}
.wp-short .wp-s{display:inline}
.bar.wp-short>.wp-bs{margin-left:14px;gap:8px}.bar.wp-short .wp-b{padding:0 11px;gap:6px}
.wp-ar{direction:rtl;font:700 .86em/1.5 "Noto Naskh Arabic","Segoe UI",Tahoma,Arial,sans-serif;color:#1E6F66;margin-top:.12em;text-wrap:balance}
.gside:has(.wp-ar){min-height:max-content!important}   /* words beside a graph: the box counts its whole height, so the slide is fitted with the Arabic in it */
.wp-dock{flex-direction:row;align-items:center;gap:10px}
.wp-dock.open{background:#fff;border:4px solid #1E8C80;border-radius:16px;padding:8px 18px 8px 10px;box-sizing:border-box;box-shadow:0 4px 16px rgba(0,0,0,.2)}
.wp-dock.open .wp-b{box-shadow:none}
.wp-pdf>.wp-ar{flex:1;margin:0;font-size:30px;line-height:1.4;text-align:center}
.wp-x{display:inline-flex;align-items:center;justify-content:center;width:max(1.75em,92px);height:max(1.75em,92px);margin-inline-start:.5em;padding:0;box-sizing:border-box;vertical-align:middle;border:3px solid #1A1614;border-radius:.4em;background:#fff;color:#1A1614;font:inherit;line-height:1;cursor:pointer;touch-action:manipulation}
.wp-x svg{width:.85em;height:.85em;fill:none;stroke:currentColor;stroke-width:3.5;stroke-linecap:round}
.wp-x:focus-visible{outline:4px solid #1E8C80;outline-offset:2px}
.wp-pdf>.wp-x{flex:none;width:52px;height:52px;margin:0;border-radius:14px;font-size:32px}
@media print{.wp-bs,.wp-ar{display:none!important}}`;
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
  // what the voice says: QR 3 is "3 riyals", 60 dh is "60 dirhams", 6 mL is "6 milliliters". A fraction comes from the page as 2 3 8 (2 and 3 eighths) and a decimal as 0 . 8
  const UNIT = { mL: 'milliliter', ml: 'milliliter', L: 'liter', l: 'liter', mm: 'millimeter', cm: 'centimeter', km: 'kilometer', m: 'meter', kg: 'kilogram', g: 'gram', lb: 'pound', h: 'hour', min: 'minute', dh: 'dirham' }, U = '(' + Object.keys(UNIT).join('|') + ')';
  const PART = { 2: 'half', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth', 12: 'twelfth', 100: 'hundredth' };
  const SAY = [[/(\d) \. (\d)/g, '$1.$2'], [/([ap])\.m\.(?=\s+[A-Z]|\s*$)/g, (m, x) => x.toUpperCase() + 'M.'], [/([ap])\.m\./g, (m, x) => x.toUpperCase() + 'M'], [/\bMr\./g, 'Mister'], [/\bMrs\b\.?/g, 'Missus'], [/\bMs\b\.?/g, 'Miss'],
    [new RegExp('(?<![\\d.:,])(?:(\\d+) )?(\\d+) (\\d+)(?![\\d:]|[.,]\\d)(?: ' + U + '\\b)?', 'g'), (m, w, n, d, u) => (!PART[d] ? m : (w ? w + ' and ' : '') + n + ' ' + (n === '1' ? PART[d] : d === '2' ? 'halves' : PART[d] + 's') + (u ? w ? ' ' + UNIT[u] + 's' : ' of a ' + UNIT[u] : ''))],
    [/\bin (?=tall|long|wide)/g, 'inches '], [/(\d) QR (\d+) notes\b/g, '$1 notes of $2 riyals'], [/QR\s?(\d[\d,.]*\d|\d)(?= (?:note|coin))/g, '$1 riyal'], [/(\d)\s?dh(?= (?:note|coin))/g, '$1 dirham'],
    [/QR\s?(\d[\d,.]*\d|\d)/g, (m, n) => n + (n === '1' ? ' riyal' : ' riyals')], [/\bQR\b/g, 'riyals'], [/[−-](?=\d)/g, 'negative '],
    [/(\d) ?cm([²³])/g, (m, n, k) => n + (k === '²' ? ' square' : ' cubic') + ' centimeters'], [/(\d) ?m([²³])/g, (m, n, k) => n + (k === '²' ? ' square' : ' cubic') + ' meters'],
    [new RegExp('\\b([Aa]|[Tt]he) (\\d[\\d,.]*) ?' + U + '(?= [a-z])(?! (?:of|and|in|is|for)\\b)', 'g'), (m, w, n, u) => w + ' ' + n + ' ' + UNIT[u]],
    [new RegExp('(\\d[\\d,.]*) ?' + U + '\\b', 'g'), (m, n, u) => n + ' ' + UNIT[u] + (n === '1' ? '' : 's')], [/\b(in|and) (mL|ml|L|cm|km|m|kg|g|dh)\b/g, (m, w, u) => w + ' ' + UNIT[u] + 's'], [/\b([a-z]) cm\b/g, '$1 centimeters'], [/\ba km\b/g, 'a kilometer'], [/\bfewer km\b/g, 'fewer kilometers'],
    [/ ?°C?/g, m => (/C/.test(m) ? ' degrees Celsius' : ' degrees')], [/%/g, ' percent'], [/ × /g, ' times '], [/ = /g, ' equals '], [/ ≈ /g, ' is about '], [/ − /g, ' minus '], [/ ÷ /g, ' divided by '], [/ < /g, ' is less than '], [/_{2,}|□/g, ' blank '], [/ \+ /g, ' plus '], [/ > /g, ' is more than '], [/ : (?=[a-z\d])/g, ' to ']];
  const say = t => SAY.reduce((x, [a, b]) => x.replace(a, b), t);
  // one sentence at a time: Chrome stops a voice that talks for more than about 14 seconds
  function english(t, b) { if (voice()) { begin(b); read(t, stop); } }
  function read(t, end) {
    const v = voice(); if (!v) return false; const me = run, q = say(t).match(/[^.?!]+(?:[.?!](?=\d)[^.?!]*)*[.?!]*/g) || [t]; let i = 0;
    (function next() {
      if (me !== run) return; if (i >= q.length) { end(); return; }
      const u = new SpeechSynthesisUtterance(q[i++].trim()); u.voice = v; u.lang = v.lang; u.rate = RATE; u.onend = next; u.onerror = () => { if (me === run) end(); };
      synth.speak(u);
    })();
    return true;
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
  let pdf = null, shown = null;                      // shown: the slide's Arabic line now, { el, b }
  function words(t) { const d = document.createElement('div'); d.className = 'wp-ar'; d.lang = 'ar'; d.dir = 'rtl'; d.textContent = t; return d; }
  function closer() {
    const x = document.createElement('button'); x.type = 'button'; x.className = 'wp-x'; x.title = 'Close the Arabic'; x.setAttribute('aria-label', x.title);
    x.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>'; return x;
  }
  function hide() {
    if (shown) { const s = shown; shown = null; s.el.remove(); s.b.setAttribute('aria-pressed', 'false'); refit(s.sec); }
    if (pdf && pdf.classList.contains('open')) { pdf.classList.remove('open'); pdf.querySelectorAll('.wp-ar,.wp-x').forEach(x => x.remove()); pdf.querySelector('[data-wp="ar"]').setAttribute('aria-pressed', 'false'); put(); }
  }
  // a long problem is fitted smaller, and the X with it: keep the X at least 34 pixels on the screen, so a finger can hit it
  function bigX(x, sec) { for (let n = 0; n < 3; n++) { const w = x.getBoundingClientRect().width; if (!w || w >= 32) return; x.style.width = x.style.height = x.offsetWidth * 34 / w + 'px'; refit(sec); } }
  const refit = sec => { if (sec.classList.contains('on')) P.refit(); };
  // the PDF view's free area: between the pens and the Guide, above the bottom bar
  function area() {
    const r = document.getElementById('sheet').getBoundingClientRect(), g = document.getElementById('guide'), q = g && g.classList.contains('open') ? g.getBoundingClientRect() : null;
    return { l: Math.max(r.left, 76), t: r.top, r: q && q.width && q.left > innerWidth / 2 ? Math.min(r.right, q.left) : r.right, b: Math.min(innerHeight, r.bottom) };
  }
  // where the pair goes. The whole page shows: beside the page. A problem is magnified, or its Arabic is open: a bar at the bottom,
  // and the page is fitted above the bar (aplus.js asks AwsajAplus.dock how much room to keep), so the problem is never covered
  const AP = () => window.AwsajAplus || {}, bar = whole => pdf && (pdf.classList.contains('open') || !whole);
  const echo = () => { const e = document.getElementById('stemBanner'); return e && e.offsetHeight ? e.offsetHeight + 8 : 0; };      // the open Class echo sits above the buttons
  function put() {
    if (!pdf) return; const a = area(), d = bar(AP().sheetWhole ? AP().sheetWhole() : true), open = pdf.classList.contains('open');
    pdf.classList.toggle('wp-dock', !!d); pdf.style.width = open ? a.r - a.l - 24 + 'px' : '';
    pdf.style.left = (d ? open ? a.l + 12 : (a.l + a.r - pdf.offsetWidth) / 2 : a.r - pdf.offsetWidth - 12) + 'px';
    pdf.style.top = (d ? a.b - pdf.offsetHeight - 8 : (a.t + a.b - pdf.offsetHeight) / 2) + 'px';
    const k = pdf._t + d + pdf.offsetHeight + '|' + echo(); if (k !== put.k) { put.k = k; if (AP().sheetFit) AP().sheetFit(); if (window.AwsajStems && window.AwsajStems.banner) window.AwsajStems.banner(); }
  }
  function dock(whole) { if (!bar(whole)) return 0; const was = pdf.classList.contains('wp-dock'); pdf.classList.add('wp-dock'); const h = pdf.offsetHeight + 8 + echo(); pdf.classList.toggle('wp-dock', was); return h; }
  function showBar(t) { pdf.append(words(t), closer()); pdf.classList.add('open'); put(); }

  /* ---- the buttons ---- */
  function tap(b) {
    const t = b.dataset.t, r = D[t]; if (!t || (!r && b.dataset.wp !== 'en')) return;
    if (b.dataset.wp === 'en') { if (b === onB) stop(); else english(t, b); return; }
    const open = b.getAttribute('aria-pressed') === 'true'; stop(); hide(); if (open) return;
    b.setAttribute('aria-pressed', 'true');
    const sec = b.closest('section');
    if (sec) { const el = words(r[0]); el.append(closer()); sec.querySelector('.prompt').appendChild(el); shown = { el, b, sec }; refit(sec); bigX(el.lastChild, sec); } else showBar(r[0]);
    arabic(r, b);
  }
  function pair(t) {
    const d = document.createElement('div'); d.className = 'wp-bs';
    [['en', 'English', 'Hear the problem in English'], ['ar', 'العربية', 'Hear and see the problem in Arabic']].forEach(([k, w, tip]) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'wp-b'; b.dataset.wp = k; b.dataset.t = t; b.title = tip; b.setAttribute('aria-label', tip);
      b.innerHTML = spk + '<i class="wp-l"></i><i class="wp-s"></i>'; b.children[1].textContent = w; b.children[2].textContent = k === 'ar' ? 'ع' : 'EN'; if (k === 'ar') b.setAttribute('aria-pressed', 'false'); else b.hidden = !voice();
      if (k === 'ar' && !D[t]) b.hidden = true;
      d.appendChild(b); });
    return d;
  }
  // the problem's English in the data; the words this file or the menus added don't count
  function wordsOf(p) { const c = p.cloneNode(true); c.querySelectorAll('.wp-ar,svg,style,script,.pm').forEach(x => x.remove()); return K[bare(c.textContent)] || ''; }
  // new numbers in the slide (Easier, Same, Harder): the voice reads the new words, and the saved Arabic goes away until the
  // lesson's own problem is back. A fraction's two numbers run together in the page's words, so there the English goes away too
  function same(d, p) {
    const [en, ar] = d.children, t = wordsOf(p), own = !!D[t]; let now = t;
    if (!t) { const c = p.cloneNode(true); c.querySelectorAll('.wp-ar,svg,style,script,.pm').forEach(x => x.remove()); now = c.querySelector('.sfrac,.frac') ? '' : c.textContent.replace(/★/g, ' ').replace(/\s+/g, ' ').trim(); }
    if (en.dataset.t === now && d._own === own) return;
    if (d._own === undefined && own) { d._own = own; return; }
    if (d.contains(onB) || (shown && d.contains(shown.b))) { stop(); hide(); }
    d._own = own; en.dataset.t = now; if (own) ar.dataset.t = now; ar.hidden = !own; en.hidden = !now || !voice(); d.hidden = !own && !now;
  }
  // "Omar says 3 × 4 = 14. Is Omar right?", "True or false?": the English button, read from the slide's own words. There is no saved
  // Arabic for these, so they have no Arabic button. A problem of problems_ar.json keeps both
  const CLAIM = /\b(?:says|said|thinks|writes|wrote|claims|believes)\b|\bIs (?:he|she|[A-Z][a-z]+) (?:right|correct|finished)\b|\bDo you agree\b|\bmistake\b|\b[Tt]rue or [Ff]alse\?? (?:\S+ ){4}/;
  function claims() {
    stage.querySelectorAll('section').forEach(s => { const ps = s.querySelectorAll('.prompt'); if (ps.length !== 1 || wordsOf(ps[0])) return;
      const c = ps[0].cloneNode(true); c.querySelectorAll('.wp-ar,svg,style,script,.pm').forEach(x => x.remove()); const k = bare(c.textContent); if (!CLAIM.test(c.textContent + ' ')) return;
      c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); f.replaceWith(' ' + (n ? n.textContent : '') + ' ' + (d ? d.textContent : '') + ' '); }); c.querySelectorAll('br,p,div').forEach(x => x.after(' '));
      const t = c.textContent.replace(/★/g, ' ').replace(/\s+/g, ' ').replace(/ ([.,?!])/g, '$1').trim(); if (k && t) K[k] = t; });
  }
  function slides() {
    stage.querySelectorAll('section').forEach(s => {
      const ps = s.querySelectorAll('.prompt'), have = s.querySelector('.wp-bs'); if (have) { if (ps.length === 1) same(have, ps[0]); return; }
      if (ps.length !== 1) return;
      const t = wordsOf(ps[0]); const bar = s.querySelector(':scope > .bar'), nm = bar && bar.querySelector(':scope > span'); if (t && nm) nm.after(pair(t));
    });
  }
  // a title bar that also holds the Make it, See it, Write it row: the lesson's name goes first, then the buttons get short names
  function bars() {
    const b = stage.querySelector('section.on > .bar:has(> .wp-bs)'); if (!b) return;
    const over = () => { const q = b.getBoundingClientRect(), e = [...b.children].filter(x => x.offsetWidth); return b.scrollWidth > b.clientWidth + 1 || e.some(x => x.getBoundingClientRect().right > q.right + 1); };
    for (const c of ['wp-tight', 'wp-short']) if (!b.classList.contains(c) && over()) b.classList.add(c);
  }
  // the PDF view: one pair of buttons for the problem that is picked (the yellow ring), beside the page, the same size at any zoom
  function page() {
    const c = P.nav && P.nav.mode && P.nav.mode() === 'sheet' && P.currentProblem ? P.currentProblem() : null; let t = '';
    if (c) for (const x of document.querySelectorAll('.hpage iframe.hframe')) {
      const d = x.contentDocument, h = d && [...d.querySelectorAll('[data-q]')].find(y => y.dataset.q === c.key); if (!h) continue;
      const k = h.cloneNode(true); k.querySelectorAll('svg,style,script').forEach(y => y.remove()); const w = bare(k.textContent), y = Object.keys(K).sort((a, b) => b.length - a.length).find(z => w.includes(z));
      t = y ? K[y] : ''; break;
    }
    if (pdf && pdf._t !== t) { pdf.remove(); pdf = null; if (!t) { put.k = ''; if (AP().sheetFit) AP().sheetFit(); } }
    if (!t) return; if (window.AwsajAplus) window.AwsajAplus.dock = dock;
    if (!pdf) { pdf = pair(t); pdf.classList.add('wp-pdf'); pdf._t = t; document.body.appendChild(pdf); }
    put();
  }
  // a tap is only for the button: the slide does not move on and no problem is picked
  const mine = e => e.target && e.target.closest && e.target.closest('.wp-b,.wp-x');
  ['pointerdown', 'pointerup', 'mousedown', 'mouseup', 'touchstart', 'touchend', 'dblclick'].forEach(t => window.addEventListener(t, e => { if (mine(e)) e.stopPropagation(); }, { capture: true, passive: true }));
  window.addEventListener('click', e => { const b = mine(e); if (!b) return; e.stopPropagation(); e.preventDefault(); if (b.classList.contains('wp-x')) { stop(); hide(); } else tap(b); }, true);
  window.addEventListener('keydown', e => { if (mine(e) && (e.key === ' ' || e.key === 'Enter')) e.stopPropagation(); }, true);
  const enOn = () => { const no = !voice(); document.querySelectorAll('.wp-b[data-wp="en"]').forEach(b => { b.hidden = no || !b.dataset.t; }); };
  if (synth && synth.addEventListener) synth.addEventListener('voiceschanged', enOn);
  window.addEventListener('pagehide', stop); window.addEventListener('resize', () => { if (pdf) page(); });

  const A = window.AwsajWordProblem = { stop: () => { stop(); hide(); }, voice, read: (t, end) => { stop(); return read(t, end); }, hush: () => { if (synth && (synth.speaking || synth.pending)) stop(); } };      // voice, read, hush: for the key word lines (hearit.js)
  A.ready = fetch(DIR + 'index.json').then(r => (r.ok ? r.json() : [])).then(ix => (ix.includes(slug) ? fetch(DIR + '../../papers/' + slug + '/arabic.json').then(r => (r.ok ? r.json() : {})) : {})).then(d => {
    D = d; Object.keys(D).forEach(t => { K[bare(t)] = t; }); claims(); if (!Object.keys(K).length) return;
    slides();
    let was = null, t = 0;
    const look = () => { t = 0; const on = stage.querySelector('section.on'), k = (P.nav && P.nav.mode ? P.nav.mode() : '') + (on ? [...stage.children].indexOf(on) : '') + ((P.currentProblem && P.currentProblem()) || {}).key;
      if (was !== null && k !== was) A.stop(); was = k; slides(); page(); enOn(); bars(); };
    new MutationObserver(() => { if (!t) t = setTimeout(look, 120); }).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
    look();
  }).catch(() => { });
})();
