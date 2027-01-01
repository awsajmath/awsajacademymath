/* Word cards (Tim, 25 Dec: "highlighted key words throughout the lessons that bring up the cards", "the cards can be printed").
   A key word on a slide is highlighted; a tap opens its card: a picture that moves, the word in English and Arabic, what it
   means. A lesson's key words are the ones on its own Let's learn slide; the cards are in wordcards/words.json (one card a word,
   and "by": the names each card goes by); the pictures in wordcards/flat.js (flat ones and the 2-D ones that print) and
   wordcards/solid.min.js (the 3D models, loaded when the first card with one opens). lessons/_kit/wordcards/build_cards.js builds them.
   The limit, so slides stay clear: only the lesson's own key words (3 at most), only the first time a word is on the slide, not
   on Warm-up, Where we are, Check, Exit, Advanced Practice, Homework or answers slides, and not in choices, answers or the title bar, and
   not a word whose card could give the slide's answer (heldOn).
   A slide's own words are NOT changed (Show answer, Steps and the tools find a problem by its words): the highlights are
   buttons in a layer of their own (#kwLayer), laid over the words.
     AwsajWords.ready          a promise: true when this lesson has cards
     AwsajWords.open(id, ids)  opens a card; Back and Next go through ids (the lesson's words when left out)
     AwsajWords.on             the words highlighted on the slide now, [{id, text}]
   Also used by wordwall.html (the cards of a unit, to look at and to print). */
(function () {
  'use strict';
  if (window.AwsajWords) return;
  const me = [...document.scripts].map(s => s.src).find(s => /\/player\/wordcards\.js/.test(s)) || '', DIR = me.replace(/wordcards\.js.*$/, '');
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\/[^/]*$/) || [])[1] || '';
  const still = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const el = (t, c, h) => { const e = document.createElement(t); if (c) e.className = c; if (h != null) e.innerHTML = h; return e; };
  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  const loads = {}, script = f => loads[f] || (loads[f] = new Promise(res => { const s = el('script'); s.src = DIR + f; s.onload = () => res(true); s.onerror = () => { delete loads[f]; res(false); }; document.head.appendChild(s); }));
  const SPK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5L6 9H3v6h3l5 4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18.5 6.5a8 8 0 0 1 0 11"/></svg>';
  const SOLID = new Set(['vertex', 'face', 'edge', 'flat', 'curved', 'shape3d', 'solid']);   // the pictures that solid.min.js has
  let D = null, mine = [], chips = {};
  // the recorded words (wordcards/audio.json, made for hearit.js): {en: {word: file}, ar: {word: file}}. No recording, no sound button
  let sounds = null; const loadSounds = () => sounds || (sounds = fetch(DIR + 'wordcards/audio.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})).then(j => { const en = {}; for (const k in j.en) en[name(k)] = j.en[k]; return { en, ar: j.ar }; }));
  const name = t => t.replace(/['`]/g, '’').replace(/\s+/g, ' ').trim().toLowerCase();   // the same as in build_cards.js
  // the card of a word on Let's learn; txt (its meaning and Arabic) tells which one when a word has 2 meanings
  function pick(w, txt) { const l = D.by[name(w)]; return l ? (l.find(x => x[1] && new RegExp(x[1], 'i').test(txt)) || l.find(x => !x[1]) || l[0])[0] : null; }
  const names = id => [name(D.words[id].w), ...Object.keys(D.by).filter(a => D.by[a][0][0] === id)];
  const A = window.AwsajWords = { ready: null, on: [], open, close, picture, word: id => D && D.words[id], data: () => D };

  /* ---- a picture: {el, dur, at(t), play(), stop()}. A device with no WebGL gets the flat picture */
  async function picture(pic, px) {
    await script('wordcards/flat.js'); const P = window.AwsajWordPics; if (!P) return null;
    let S = null; if (SOLID.has(pic) && await script('wordcards/solid.min.js')) { S = window.AwsajWordModels; try { if (!S.ready()) S = null; } catch (e) { S = null; } }
    const box = el('div', 'wc-pic'), under = el('div', 'lay'); box.append(under);
    let cv = null, raf = 0, turn = 0;
    if (S) { cv = el('canvas', 'lay'); cv.width = px * 2; cv.height = px * 1.25; box.append(cv); }
    const flat = !S && SOLID.has(pic), dur = S ? S.dur(pic) : flat ? 0 : P.FLAT[pic].dur;
    const at = t => { if (S) { const o = S.overlay(pic, t); under.innerHTML = o ? P.svg(o) : ''; S.draw(pic, cv, t, turn); } else under.innerHTML = P.svg(flat ? P.paper(pic) : P.FLAT[pic].draw(t)); };
    const stop = () => { cancelAnimationFrame(raf); raf = 0; };
    const play = () => { stop(); turn = 0; if (still() || !dur) return at(dur); at(0); const t0 = performance.now();
      const f = n => { const t = Math.min(dur, Math.max(0, (n - t0) / 1000)); at(t); raf = t < dur ? requestAnimationFrame(f) : 0; }; raf = requestAnimationFrame(f); };
    const turns = !!S && S.canTurn(pic);
    if (turns) { box.classList.add('turns'); let x0 = null, k0 = 0;
      box.addEventListener('pointerdown', e => { x0 = e.clientX; k0 = turn; try { box.setPointerCapture(e.pointerId); } catch (x) { } });
      box.addEventListener('pointermove', e => { if (x0 === null) return; stop(); turn = k0 + (e.clientX - x0) * .6; at(dur); });
      ['pointerup', 'pointercancel'].forEach(n => box.addEventListener(n, () => { x0 = null; })); }
    return { el: box, dur, at, play, stop, turns };
  }

  /* ---- the open card */
  let dlg = null, cur = null, from = null, snd = null, n = 0;
  const hush = () => { if (snd) snd.pause(); snd = null; if (window.AwsajHear) window.AwsajHear.stop(); };   // one word at a time, the slide's own sound buttons too
  async function open(id, ids) {
    const w = D && D.words[id]; if (!w) return;
    const list = ids && ids.length ? ids : mine.includes(id) ? mine : [id], i = list.indexOf(id), k = ++n;
    if (!dlg) { from = document.activeElement; dlg = el('div', 'wcw'); dlg.addEventListener('click', e => { if (e.target === dlg) close(); }); document.body.appendChild(dlg); }
    // the player's own touch, pen and key handlers stay out of an open card
    if (cur) cur.stop(); cur = null; hush();
    const S = await loadSounds(); if (k !== n || !dlg) return;
    const file = { en: S.en[names(id).find(a => S.en[a])], ar: (S.ar || {})[w.ar] };
    const c = el('div', 'wco'); c.setAttribute('role', 'dialog'); c.setAttribute('aria-modal', 'true'); c.setAttribute('aria-label', w.w);
    const spk = (l, name) => file[l] ? `<button type="button" class="spk" data-l="${l}" aria-label="Hear it in ${name}">${SPK}</button>` : '';
    const many = list.length > 1;
    c.innerHTML = `<button type="button" class="x" aria-label="Close">×</button><div class="ph"><div class="wc-pic"></div></div>
      <div class="wd"><div class="ln"><span class="en">${esc(w.w)}</span>${spk('en', 'English')}</div>
      <div class="ln"><span class="wc-ar${w.ar.length > 18 ? ' long' : ''}" lang="ar" dir="rtl">${esc(w.ar)}</span>${spk('ar', 'Arabic')}</div><div class="tr">${esc(w.tr)}</div>
      <div class="m">${esc(w.m)}</div><div class="say">“${esc(w.say)}”</div></div>
      <div class="ft">${many ? '<button type="button" class="pv">‹ Back</button>' : ''}<button type="button" class="again">Play again</button>${many ? '<button type="button" class="nx">Next ›</button>' : ''}${mine.length  ? '<button type="button" class="pr">Print cards</button>' : ''}</div>`;
    const q = s => c.querySelector(s), on = (s, f) => { const b = q(s); if (b) b.addEventListener('click', f); };
    on('.x', close); on('.again', () => cur && cur.play());
    on('.pv', () => open(list[(i + list.length - 1) % list.length], list)); on('.nx', () => open(list[(i + 1) % list.length], list));
    on('.pr', () => window.open(DIR + 'wordwall.html?lesson=' + encodeURIComponent(slug) + '&words=' + mine.join(','), '_blank'));
    c.querySelectorAll('.spk').forEach(b => b.addEventListener('click', () => { hush(); snd = new Audio(DIR + `wordcards/audio/${file[b.dataset.l]}.mp3`); snd.play().catch(() => { }); }));
    dlg.replaceChildren(c); q('.again').focus({ preventScroll: true });
    const p = await picture(w.pic, 800); if (k !== n || !dlg || !p) return;
    cur = p; q('.ph').replaceChildren(p.el); if (p.turns) q('.ph').append(el('div', 'tip', 'Drag to turn it')); q('.again').hidden = !p.dur; p.play();
  }
  function close() { n++; if (cur) cur.stop(); cur = null; hush(); if (dlg) dlg.remove(); dlg = null; if (from && from.isConnected) from.focus({ preventScroll: true }); from = null; }
  A.current = () => cur;
  window.addEventListener('keydown', e => { if (!dlg || document.querySelector('#fbm.open, #sfbM.open')) return; const b = { ArrowLeft: '.pv', ArrowRight: '.nx' }[e.key];
    if (e.key === 'Tab') { const f = [...dlg.querySelectorAll('button:not([hidden])')], a = f.indexOf(document.activeElement); e.preventDefault(); f[(a + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus(); }
    else if (e.key === 'Escape') { e.preventDefault(); close(); } else if (b) { e.preventDefault(); const x = dlg.querySelector(b); if (x) x.click(); }
    e.stopImmediatePropagation(); }, true);

  /* ---- the highlights on the slide */
  const NO_SEC = /^(Title|Warm-up|Where we are|Check|Exit|Homework)$/, NO_IN = 'svg,style,script,button,.bar,.answer,.badge,.choices,.choice,.opt,.sch,.spick,.jbox,.sbox,.pm,.talkf,[hidden]';
  const flat = s => s.replace(/\s+/g, ' ').trim();
  function off(sec) {
    if (NO_SEC.test(sec.dataset.sec) || /^Advanced/.test(sec.dataset.sec)) return true;
    const b = sec.querySelector('.bar'), t = b ? flat(b.textContent) : ''; return /answers\b/i.test((b && b.querySelector('span') || b || {}).textContent || '') || /^Advanced/i.test(t);
  }
  const rx = (id, f) => new RegExp('(?<![\\w-])(?:' + D.words[id].forms.slice().sort((a, b) => b.length - a.length).join('|') + ')(?![\\w-])', f);
  const nums = t => (t.replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:\.\d+)?/g) || []).filter(n => +n >= 3);
  // The words whose cards could give this slide's answer. Held back: a word in the choices; a word in the answer, unless the question
  // already says it ("How many edges?" "12 edges") with no "or" ("odd or even?"); a word the student must spot or draw ("Circle the acute
  // angle") or judge ("70 is odd. True or False?"); a card with a number that is in the answer, or in a True or False question; a slide
  // named in skip.json. Let's learn teaches the words, so it holds none back
  const SPOT = /\b(?:circle|draw|color|shade|trace|which|match|sort|is (?:it|this)|are (?:these|they))\b[^.?!]{0,32}$/i, JUDGE = /\b(?:is|are)\b[^.?!]{0,24}$/i;
  function heldOn(sec) {
    if (!sec || sec.dataset.sec === 'Learn') return () => false;
    const say = q => [...sec.querySelectorAll(q)].map(a => flat(a.textContent)).join(' '), txt = flat(sec.textContent), told = say('.answer'), opts = say('.sch,.choice,.opt'), ans = told + ' ' + opts, ask = say('.prompt'), tf = /\btrue\b.*\bfalse\b|\byes\b.*\bno\b/i.test(ans + ask), or = / or /i.test(ask.replace(/\b(?:true or false|yes or no|right or wrong)\b/gi, '')), n = new Set(nums(ans + (tf ? ' ' + txt : '')));
    return id => { const w = D.words[id]; if ((D.skip[id] || []).some(s => txt.includes(s)) || nums(w.m + ' ' + w.say).some(x => n.has(x))) return true;
      if (!w.forms.length) return false; const r = rx(id, 'i'), at = [...ask.matchAll(rx(id, 'gi'))].map(m => ask.slice(0, m.index));
      return r.test(opts) || (r.test(told) && (or || !at.length)) || at.some(t => SPOT.test(t) || (tf && JUDGE.test(t))); };
  }
  function find(sec) {   // [{id, range}]: the first place of each word
    const out = [], learn = sec.dataset.sec === 'Learn', held = heldOn(sec), walk = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT, { acceptNode: t => t.parentElement.closest(NO_IN) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT }), nodes = [];
    if (learn) { for (const id of mine) { const r = document.createRange(); r.selectNodeContents(chips[id]); if (sec.contains(chips[id]) && r.getBoundingClientRect().width) out.push({ id, range: r, text: chips[id].textContent }); } return out; }   // the word in its own box
    while (walk.nextNode()) if (walk.currentNode.data.trim()) nodes.push(walk.currentNode);
    const long = id => Math.max(...D.words[id].forms.map(f => f.length));   // "right angle" before "angle", and never one over the other
    for (const id of mine.filter(i => D.words[i].forms.length && !held(i)).sort((x, y) => long(y) - long(x))) {
      const re = rx(id, 'gi'); let hit = null;
      for (const t of nodes) { for (const m of t.data.matchAll(re)) {
        if (out.some(o => o.t === t && m.index < o.to && m.index + m[0].length > o.at)) continue; const r = document.createRange(); r.setStart(t, m.index); r.setEnd(t, m.index + m[0].length);
        if (r.getBoundingClientRect().width) { hit = { id, range: r, text: m[0], t, at: m.index, to: m.index + m[0].length }; break; } } if (hit) break; }
      if (hit) out.push(hit); if (out.length === 3) break;
    }
    return out;
  }
  function start(stage) {
    const lay = el('div'); lay.id = 'kwLayer'; stage.appendChild(lay); let due = 0, sig = '';
    const draw = () => { due = 0;
      const sec = [...stage.children].find(s => s.tagName === 'SECTION' && s.classList.contains('on')), sr = stage.getBoundingClientRect(), k = sr.width / (stage.offsetWidth || 1);
      const seen = sec && k && !document.body.classList.contains('popopen') && getComputedStyle(sec).visibility !== 'hidden' && sec.getBoundingClientRect().width > 0 && !off(sec);
      const L = seen ? find(sec) : []; A.on = L.map(x => ({ id: x.id, text: x.text })); lay.hidden = !L.length;
      const rects = L.flatMap(x => [...x.range.getClientRects()].filter(r => r.width > 1).map((r, j) => ({ id: x.id, j, x: (r.left - sr.left) / k, y: (r.top - sr.top) / k, w: r.width / k, h: r.height / k })));
      const s = JSON.stringify(rects.map(r => [r.id, r.j, Math.round(r.x), Math.round(r.y), Math.round(r.w), Math.round(r.h)])); if (s === sig) return; sig = s;
      const had = document.activeElement && lay.contains(document.activeElement) ? document.activeElement.dataset.id : '';
      lay.replaceChildren(...rects.map(r => { const b = el('button'); b.type = 'button'; b.dataset.id = r.id; b.setAttribute('aria-label', 'Word card: ' + D.words[r.id].w); if (r.j) b.tabIndex = -1;
        const p = r.h * .1; b.style.cssText = `left:${r.x - 5}px;top:${r.y + p}px;width:${r.w + 10}px;height:${r.h - p}px`; return b; }));
      if (had) { const b = lay.querySelector(`[data-id="${had}"]`); if (b) b.focus({ preventScroll: true }); } };
    const ask = () => { if (!due) due = requestAnimationFrame(draw); };
    lay.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; e.preventDefault(); e.stopPropagation();
      const held = heldOn(stage.querySelector(':scope > section.on')); open(b.dataset.id, mine.filter(id => !held(id))); });   // Next does not reach a held word either
    ['pointerdown', 'pointerup', 'mousedown', 'touchstart', 'dblclick'].forEach(v => lay.addEventListener(v, e => e.stopPropagation(), { passive: true }));
    new MutationObserver(ms => { if (ms.some(m => !lay.contains(m.target) && !(m.target === stage && m.type === 'childList' && [...m.addedNodes, ...m.removedNodes].every(x => x === lay)))) ask(); }).observe(stage, { subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ['class', 'style', 'hidden'] });
    new MutationObserver(ask).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    addEventListener('resize', ask); stage.addEventListener('transitionend', ask); if (document.fonts) { document.fonts.ready.then(ask); }
    A.redraw = draw; draw();
  }
  A.ready = (DIR ? fetch(DIR + 'wordcards/words.json').then(r => (r.ok ? r.json() : null)).catch(() => null) : Promise.resolve(null)).then(d => {
    D = d; const L = window.LESSON, stage = document.getElementById('stage'); if (!d) return false;
    if (stage) stage.querySelectorAll('section[data-sec="Learn"] .chip').forEach(c => { const b = c.querySelector('b'), id = b && pick(b.textContent, c.textContent); if (id && !chips[id]) { chips[id] = b; mine.push(id); } });
    if (mine.length && L && !L.paper) start(stage);
    return !!mine.length || !!document.getElementById('wordwall');
  });
})();
