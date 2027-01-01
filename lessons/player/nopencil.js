/* ✋ No-pencil way (lessons/_kit/handoff/team/NOPENCIL.md, Tim 28 Nov): every PK problem can also be answered without
   writing: point, tap, hold up fingers or a card, build, sort, match or say. Loaded by player.js (classic and A+).
   - Data: each problem's note carries <div class="gnopencil" data-np='{mode, prompt, choices, answer, answers, steps, at,
     pairs, groups, frame, correct_when, tool, card, pics, key}'> ("answers": several right tiles, all to find; "steps": one
     tile row per blank, in turn, each {prompt, choices, answer, card}; "at": one place on the picture, or a list of places
     when 2 or more are right, all to find, with "answers" the same list) (lessons.set_nopencil). A point with no choices
     and no "at" is teacher-observed: no key, the adult taps Right or Try again. Nothing else is read; nothing is stored or sent.
   - Guide: each note's div becomes a "✋ No-pencil way" strip, placed just before the Visual / concrete support card:
     mode, the child's prompt, "Correct when" for the adult, Open (the tool, pre-loaded), On the board, Answer cards.
   - Board: ✋ in the bar (classic) or the header (A+) on every slide with a No-pencil way. It shows the problem as
     tap-to-answer: big number / word / picture tiles (point, tap, hold up), the problem's own picture with tap zones
     (point, "at"), drag cards to their match or group (match, sort; tap a card then its place works too), the sentence
     frame (say), or opens the tool pre-loaded (build). A right answer gets a gentle ✓. No score is kept. */
(function () {
  'use strict';
  if (window.AwsajNopencil) return;
  const L = window.LESSON || {}, GP = L.guideProblems || {};
  const NP = {};
  const parse = s => { try { return JSON.parse(s); } catch (e) { return null; } };
  Object.keys(GP).forEach(k => {
    const m = /<div class="gnopencil" data-np="([^"]*)"/.exec(GP[k].html || '');
    if (!m) return;
    const t = document.createElement('textarea'); t.innerHTML = m[1];
    const e = parse(t.value); if (e) { e.key = e.key || k; e.label = GP[k].label || k; NP[k] = e; }
  });
  const API = window.AwsajNopencil = { NP, open: openBoard, close: closeBoard };
  if (!Object.keys(NP).length) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  if (DIR && !document.querySelector('link[data-np]')) {
    const ln = document.createElement('link'); ln.rel = 'stylesheet'; ln.href = DIR + 'nopencil.css'; ln.dataset.np = '1'; document.head.appendChild(ln);
  }
  const $ = (s, r = document) => r.querySelector(s);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const P = () => window.AwsajPlayer || {};
  const LU = n => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';   // Lucide (vendor/lucide.js); ✋ stays: it names the feature
  const same = (a, b) => String(a).toLowerCase() === String(b).toLowerCase();
  const MODES = { point: ['👉', 'Point'], tap: ['👆', 'Tap'], hold_up: ['✋', 'Hold up'], build: ['🧱', 'Build'], sort: ['🗂', 'Sort'], match: ['🔗', 'Match'], say: ['💬', 'Say'] };
  const CARDS = L.cards || null;
  const COLORS = { red: '#d33', blue: '#2f6fd1', yellow: '#f2c300', green: '#3f9b3a', orange: '#f08a24', purple: '#7b4bb7', pink: '#e85d9a' };
  const toolName = k => { const T = (P().TOOLS || {})[k]; return T ? T[0] : k; };

  function openTool(cfg) {
    const T = (P().TOOLS || {})[cfg && cfg.k]; if (!T) return false;
    document.querySelectorAll(`.panel[data-tool="${cfg.k}"]`).forEach(p => p.remove());     // a fresh window with this problem's setup
    try { T[1](cfg); } catch (e) { console.warn('nopencil tool', e); return false; }
    return true;
  }

  /* ---------------------------------------------------------------- guide strip */
  function strip(e) {
    const d = document.createElement('div'); d.className = 'np-strip'; d.dataset.key = e.key || ''; d._np = e;
    const [ic, word] = MODES[e.mode] || ['✋', e.mode];
    const ch = e.steps ? `<span class="np-ch">${e.steps.map((t, i) => `<i>${i + 1}. ${esc(t.answer)}</i>`).join('')}</span>`
      : e.choices && e.mode !== 'point' ? `<span class="np-ch">${e.choices.map(c => `<i${e.answers && e.answers.some(a => same(a, c)) ? ' class="np-a"' : ''}>${esc(c)}</i>`).join('')}</span>` : '';
    const word2 = e.steps ? `${word} · ${e.steps.length} steps` : e.answers ? `${word} · ${e.answers.length} answers` : word;
    d.innerHTML = `<div class="np-sh"><b>✋ No writing access</b><span class="np-m">${ic} ${esc(word2)}</span></div>
      <p class="np-sp">“${esc(e.prompt)}”${ch}</p>${e.frame ? `<p class="np-fr">Frame: “${esc(e.frame)}”</p>` : ''}
      <p class="np-cw"><b>Correct when:</b> ${esc(e.correct_when)}</p>
      <div class="np-sb">${e.tool ? `<button class="np-open" type="button">${LU('toolbox')} Open ${esc(toolName(e.tool.k))}</button>` : ''}<button class="np-board" type="button">✋ On the board</button>${CARDS ? `<a class="np-cards" href="${esc(CARDS)}" target="_blank" rel="noopener">${LU('printer')} Answer cards</a>` : ''}</div>`;
    const ob = d.querySelector('.np-open'); if (ob) ob.onclick = () => openTool(e.tool);
    d.querySelector('.np-board').onclick = () => openBoard(e.twins ? twin(e) : e.key);
    return d;
  }
  // Problems can share the same words and answer ("Point to the picture" · 9): the strip belongs to the one on this slide.
  function twin(e) {
    const t = e.twins || [], c = P().currentProblem && P().currentProblem();
    if (c && t.includes(c.key)) return c.key;
    const here = slideItems().find(i => t.includes(i.key));
    return here ? here.key : e.key || t[0] || '';
  }
  function fillStrips(root) {
    document.querySelectorAll('.np-strip').forEach(s => { if (!s._np) s.remove(); });     // copies made by a guide re-render
    (root || document).querySelectorAll('.gnopencil').forEach(el => {
      if (el._strip && el._strip.isConnected) return;     // (a guide re-render may keep this node but drop its strip)
      const e = parse(el.dataset.np || ''); if (!e) return;
      if (!e.key) { e.twins = Object.keys(NP).filter(k => NP[k].prompt === e.prompt && NP[k].correct_when === e.correct_when); e.key = twin(e); }
      const s = strip(e); el._strip = s;
      // next to (not inside) the problem's Visual / concrete support card
      let a = el.parentElement, sup = null;
      for (let i = 0; i < 8 && a; i++, a = a.parentElement) {
        const ss = a.querySelectorAll('details.gsupport'), n = a.querySelectorAll('.gnopencil, .np-strip').length;
        if (n > 1) break;
        if (ss.length === 1) { sup = ss[0]; break; }
      }
      if (sup && !sup.contains(el)) sup.parentNode.insertBefore(s, sup); else el.parentNode.insertBefore(s, el);
      el.hidden = true;
    });
  }
  let pend = 0;
  new MutationObserver(() => { if (!pend) pend = requestAnimationFrame(() => { pend = 0; fillStrips(); }); })
    .observe(document.body, { childList: true, subtree: true });
  fillStrips();

  /* ---------------------------------------------------------------- which problems are on this slide */
  function slideItems() {
    const N = P().nav; if (!N) return [];
    if (N.mode && N.mode() === 'sheet') { const c = P().currentProblem && P().currentProblem(); return c && NP[c.key] ? [{ key: c.key }] : []; }
    const cur = N.cur(), out = [];
    ((window.AwsajNav || {}).toc || []).forEach(pt => (pt.items || []).forEach(it => {
      if (it.slide === cur && it.key && NP[it.key] && !out.find(o => o.key === it.key)) out.push(it);
    }));
    return out;
  }
  function itemOf(key) {
    let f = null; ((window.AwsajNav || {}).toc || []).forEach(pt => (pt.items || []).forEach(it => { if (!f && it.key === key) f = it; })); return f;
  }
  // the problem's box on its slide (a line of the You Do answers has the words only: its own slide also has the picture)
  function hostOf(key) {
    const it = itemOf(key), sl = (P().slides || [])[it ? it.slide : -1];
    if (!sl) return null;
    const host = it.pick != null ? sl.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell')[it.pick] || sl : sl;
    if (host.closest('.ylist')) { const m = document.querySelector('#stage section .pm[data-q="' + key + '"]'); if (m && m.parentElement && !m.closest('.ylist')) return m.parentElement; }
    return host;
  }
  function visualOf(key) {
    const host = hostOf(key); if (!host) return null;
    // (the slide's own buttons hold icons too: those are never the problem's picture)
    const v = [...host.querySelectorAll('.vis, .wvis, .cvis, .evis, .avis, .pvis, .ymini')].find(x => x.querySelector('svg, img')) || [...host.querySelectorAll('svg, img')].find(x => !x.closest('button, .bar, .pm, .answer') && !x.classList.contains('lu'));
    if (!v) return null;
    const c = v.cloneNode(true); [c, ...c.querySelectorAll('svg, img, div')].forEach(x => ['zoom', 'width', 'height'].forEach(k => x.style.removeProperty(k)));      // the slide's own zoom does not fit this window (4 cards to point at were cut off at the sides)
    return c;
  }
  // the window covers the slide, so it shows the problem's own words; an answer box shows as an empty box, never with its answer
  function wordsOf(e) {
    const host = hostOf(e.key); if (!host) return null;
    const pick = host.querySelector('.wtxt, .ctxt, .etxt, .atxt, .yq, .q') ? [host.querySelector('.wtxt, .ctxt, .etxt, .atxt, .yq, .q')] : [...host.querySelectorAll('.prompt, .frame')].slice(0, 2);
    const t = pick.map(x => { const c = x.cloneNode(true); c.querySelectorAll('svg, style, button, .pm, .answer, .badge, .st').forEach(y => y.remove()); c.querySelectorAll('.jbox, .sbox, .kd, .ans').forEach(y => { if (c.contains(y)) y.replaceWith(' \u25A1 '); });
      c.querySelectorAll('.sfrac, .fr, .frac').forEach(f => { const q = [...f.children].map(y => y.textContent.trim()); if (q.length > 1) f.replaceWith(' ' + q[0] + '/' + q[q.length - 1] + ' '); }); return c.textContent; }).join(' ').replace(/[\u2605\s]+/g, ' ').trim();
    if (!t || same(t, e.prompt)) return null;
    const p = document.createElement('p'); p.className = 'np-qw'; p.textContent = t; return p;
  }

  /* ---------------------------------------------------------------- bar buttons */
  function buttons() {
    const bar = $('#bar');
    if (bar && !$('#npBtn')) {
      const b = document.createElement('button'); b.id = 'npBtn'; b.type = 'button'; b.title = 'No writing access: answer this problem on the board (W)'; b.textContent = '✋';
      b.onclick = () => openBoard(); const g = $('#slideBtns'); bar.insertBefore(b, g || null);
      if (CARDS && !$('#npCardsBtn')) {
        const a = document.createElement('a'); a.id = 'npCardsBtn'; a.href = CARDS; a.target = '_blank'; a.rel = 'noopener'; a.title = 'No writing access cards to print';
        a.innerHTML = `<button type="button">✋${LU('printer')} Cards</button>`; const xp = $('#xpBtn'); bar.insertBefore(a, xp ? xp.nextSibling : null);
      }
    }
    const hdr = $('#aphdr');
    if (hdr && !$('#apNp')) {
      const b = document.createElement('button'); b.className = 'ap-btn'; b.id = 'apNp'; b.type = 'button'; b.title = 'No writing access: answer this problem on the board (W)';
      b.innerHTML = '<span class="np-hand" aria-hidden="true">✋</span><span class="bl">No writing access</span>'; b.onclick = () => openBoard();
      hdr.insertBefore(b, $('#apLesson') || null);
    }
    const on = slideItems().length > 0;
    [$('#npBtn'), $('#apNp')].forEach(b => { if (b) { b.hidden = !on; b.disabled = !on; } });
    // A+ Lesson menu: "Answer cards" under Whole lesson
    const pr = $('.ap-mm[data-cmd="print"]');
    if (CARDS && pr && !pr.parentNode.querySelector('.np-mm')) {
      const a = document.createElement('a'); a.className = 'ap-mm np-mm'; a.href = CARDS; a.target = '_blank'; a.rel = 'noopener'; a.setAttribute('role', 'menuitem');
      a.innerHTML = '<span class="np-hand" aria-hidden="true">✋</span><span>No writing access cards<small>print, cut, hold up</small></span>';
      pr.parentNode.insertBefore(a, pr.nextSibling);
    }
  }
  setInterval(buttons, 400); buttons();
  document.addEventListener('keydown', ev => {
    if (ev.key !== 'w' && ev.key !== 'W' || ev.ctrlKey || ev.metaKey || ev.altKey || /INPUT|TEXTAREA|SELECT/.test((ev.target || {}).tagName || '')) return;
    if ($('#npOv')) { closeBoard(); ev.preventDefault(); return; }
    if (slideItems().length) { openBoard(); ev.preventDefault(); }
  });

  /* ---------------------------------------------------------------- the board */
  let ov = null, banner = null;
  function closeBoard() { if (ov) { ov.remove(); ov = null; } }
  function openBoard(key) {
    const items = slideItems();
    if (!key) {
      const c = P().currentProblem && P().currentProblem();
      key = c && NP[c.key] && items.find(i => i.key === c.key) ? c.key : (items[0] || {}).key;
    }
    const e = NP[key]; if (!e) return;
    closeBoard();
    if (e.mode === 'build') return build(e);
    ov = document.createElement('div'); ov.id = 'npOv'; ov.className = 'np-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-label', 'No writing access');
    const tabs = items.length > 1 ? items.map((it, i) => `<button type="button" class="np-tab${it.key === key ? ' on' : ''}" data-k="${esc(it.key)}" title="${esc(NP[it.key].label)}">${i + 1}</button>`).join('') : '';
    const [ic] = MODES[e.mode] || ['✋'];
    ov.innerHTML = `<div class="np-box"><div class="np-top"><b>✋ No writing access</b><span class="np-lbl">${esc(e.label || '')}</span><span class="np-tabs">${tabs}</span><button type="button" class="np-x" aria-label="Close" title="Close (Esc)">${LU('x')}</button></div>
      <div class="np-q"><span class="np-ic">${ic}</span>${esc(e.prompt)}</div><div class="np-body"></div>
      <div class="np-ok" aria-live="polite"></div>
      <details class="np-adult"><summary>For the adult</summary><p><b>Correct when:</b> ${esc(e.correct_when)}</p></details></div>`;
    document.body.appendChild(ov);
    ov.querySelector('.np-x').onclick = closeBoard;
    ov.addEventListener('pointerdown', ev => { if (ev.target === ov) closeBoard(); });
    ov.querySelectorAll('.np-tab').forEach(b => b.onclick = () => openBoard(b.dataset.k));
    const body = ov.querySelector('.np-body');
    ({ point, tap: tiles, hold_up: tiles, say, match: dragMode, sort: dragMode })[e.mode](e, body);
  }
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape' && ov) closeBoard(); });

  function good(el) {
    const ok = ov && ov.querySelector('.np-ok'); if (!ok) return;
    ok.innerHTML = '<span class="np-tick">✓</span>'; ok.classList.remove('show'); void ok.offsetWidth; ok.classList.add('show');
    if (el) el.classList.add('np-right');
  }
  function nope(el) { if (!el) return; el.classList.remove('np-shake'); void el.offsetWidth; el.classList.add('np-shake'); }

  function face(c, e) {                         // what a tile shows: a number (with dots), yes / no, a picture, a color, a word
    const pics = e.pics || {};
    if (typeof c === 'number') {
      const dots = c > 0 && c <= 10 ? `<span class="np-dots">${Array.from({ length: 10 }, (_, i) => `<i class="${i < c ? 'f' : ''}"></i>`).join('')}</span>` : '';
      return `<b class="np-n">${c}</b>${dots}`;
    }
    if (e.card === 'yesno') return `<b class="np-yn">${c === 'yes' ? '👍' : '👎'}</b><span class="np-w">${esc(c)}</span>`;
    if (pics[c]) return `<span class="np-pic">${pics[c]}</span><span class="np-w">${esc(c)}</span>`;
    if (COLORS[c]) return `<span class="np-sw" style="background:${COLORS[c]}"></span><span class="np-w">${esc(c)}</span>`;
    return `<span class="np-w np-big">${esc(c)}</span>`;
  }
  function tiles(e, body) {
    if (e.steps && e.steps.length) return stepped(e, body);
    // the window covers the slide, so the problem's picture stands above the answers; without one its words do
    const v = visualOf(e.key), w = v ? null : wordsOf(e);
    if (w) body.appendChild(w);
    if (v) { const pv = document.createElement('div'); pv.className = 'np-pic np-ref'; pv.appendChild(v); body.appendChild(pv); }
    const row = document.createElement('div'); row.className = 'np-tiles';
    (e.choices || []).forEach(c => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'np-tile'; b.dataset.v = c; b.innerHTML = face(c, e);
      b.onclick = () => {
        if (!e.answers) return same(c, e.answer) ? good(b) : nope(b);
        if (!e.answers.some(a => same(a, c))) return nope(b);
        b.classList.add('np-right');
        const n = row.querySelectorAll('.np-tile.np-right').length;
        cnt.textContent = `${n} of ${e.answers.length} found`;
        if (n >= e.answers.length) good();
      };
      row.appendChild(b);
    });
    body.appendChild(row);
    const cnt = document.createElement('div'); cnt.className = 'np-cnt';
    if (e.answers) { cnt.textContent = `Find ${e.answers.length}.`; body.appendChild(cnt); }
  }
  // several blanks: one tile row per blank, in turn (tap 1, 2, 3 to choose a blank)
  function stepped(e, body) {
    const v = visualOf(e.key);
    if (v) { const pv = document.createElement('div'); pv.className = 'np-pic np-ref np-small'; pv.appendChild(v); body.appendChild(pv); }
    const nav = document.createElement('div'); nav.className = 'np-steps';
    const q = document.createElement('div'); q.className = 'np-stepq';
    const host = document.createElement('div');
    body.appendChild(nav); body.appendChild(q); body.appendChild(host);
    const done = new Set(); let i = 0, tm = 0;
    const show = k => {
      clearTimeout(tm); i = k;
      nav.innerHTML = e.steps.map((t, j) => `<button type="button" class="np-sbtn${j === i ? ' on' : ''}${done.has(j) ? ' ok' : ''}" data-j="${j}">${j + 1}</button>`).join('');
      nav.querySelectorAll('.np-sbtn').forEach(b => b.onclick = () => show(+b.dataset.j));
      const t = e.steps[i];
      q.textContent = `${i + 1} of ${e.steps.length}: ${t.prompt}`;
      host.innerHTML = '';
      const row = document.createElement('div'); row.className = 'np-tiles';
      t.choices.forEach(c => {
        const b = document.createElement('button'); b.type = 'button'; b.className = 'np-tile'; b.dataset.v = c; b.innerHTML = face(c, Object.assign({}, e, t));
        b.onclick = () => {
          if (!same(c, t.answer)) return nope(b);
          b.classList.add('np-right'); done.add(i);
          if (done.size >= e.steps.length) { good(); show(i); return; }
          const nx = e.steps.findIndex((_, j) => !done.has(j));
          tm = setTimeout(() => { if (ov && ov.contains(host)) show(nx); }, 700);
        };
        row.appendChild(b);
      });
      host.appendChild(row);
    };
    show(0);
  }
  function adultCheck(body, word) {
    const r = document.createElement('div'); r.className = 'np-adultrow';
    r.innerHTML = `<span>The child ${word}. Adult:</span><button type="button" class="np-yes">${LU('check')} Right</button><button type="button" class="np-again">Try again</button>`;
    r.querySelector('.np-yes').onclick = () => good(); r.querySelector('.np-again').onclick = () => { const ok = ov.querySelector('.np-ok'); ok.innerHTML = ''; ok.classList.remove('show'); };
    body.appendChild(r);
  }
  function point(e, body) {
    if (e.choices && e.at == null) return tiles(e, body);
    const v = visualOf(e.key);
    const wrap = document.createElement('div'); wrap.className = 'np-zwrap';
    const w = v ? null : wordsOf(e);
    if (v || w) wrap.appendChild(v || w); else wrap.innerHTML = '<p class="np-nopic">Point to the answer on the page.</p>';
    body.appendChild(wrap);
    if (e.at == null || !v) return adultCheck(body, 'points to the answer');
    requestAnimationFrame(() => requestAnimationFrame(() => zones(e, wrap, v)));
  }
  // tap zones over the problem's own picture: its pictures are found as columns (or rows) of drawn shapes
  function clusters(root, axis) {
    const R = root.getBoundingClientRect(), Lx = axis === 'x' ? R.width : R.height, iv = [];
    root.querySelectorAll('path, rect, circle, ellipse, polygon, polyline, line, text, image, use, img').forEach(el => {
      const r = el.getBoundingClientRect(); if (!r.width && !r.height) return;
      const a = axis === 'x' ? [r.left - R.left, r.right - R.left] : [r.top - R.top, r.bottom - R.top];
      if (a[1] - a[0] > 0.6 * Lx) return; iv.push(a);
    });
    iv.sort((p, q) => p[0] - q[0]);
    const out = [], gap = Lx * 0.02;
    iv.forEach(a => { const l = out[out.length - 1]; if (l && a[0] <= l[1] + gap) l[1] = Math.max(l[1], a[1]); else out.push([a[0], a[1]]); });
    return { list: out.filter(c => c[1] - c[0] > Lx * 0.04), len: Lx };
  }
  function zones(e, wrap, v) {
    // "at" is one place, or a list of places when 2 or more parts of the picture are right (all to find, like "answers")
    const ats = Array.isArray(e.at) ? e.at : [e.at], many = ats.length > 1;
    const axis = ats.some(a => a === 'top' || a === 'bottom') ? 'y' : 'x';
    let { list, len } = clusters(v, axis);
    const want1 = (a, c) => a === 'left' || a === 'top' ? 0 : a === 'right' || a === 'bottom' ? c - 1 : a === 'middle' ? (c % 2 ? (c - 1) / 2 : -1) : (typeof a === 'number' && a <= c ? a - 1 : -1);
    const want = c => ats.map(a => want1(a, c));
    // "left" / "right" / "top" / "bottom" over a picture of two groups of objects: one zone per group, split at the widest gap
    if (!many && /^(left|right|top|bottom)$/.test(e.at) && list.length > 2) {
      const gaps = list.slice(1).map((c, i) => c[0] - list[i][1]), g = Math.max(...gaps), gi = gaps.indexOf(g), med = gaps.slice().sort((p, q) => p - q)[gaps.length >> 1];
      if (g >= 2 * med && g > 8) list = [[list[0][0], list[gi][1]], [list[gi + 1][0], list[list.length - 1][1]]];
    }
    let t = want(list.length);
    if (list.length < 2 || t.some(x => x < 0) || new Set(t).size < t.length) {   // equal parts when the picture's own pieces cannot be found
      const nums = ats.filter(a => typeof a === 'number');
      const n = Math.max(ats.includes('middle') || many ? 3 : 2, ...nums);
      list = Array.from({ length: n }, (_, i) => [i * len / n, (i + 1) * len / n]); t = want(n);
    }
    // zones may not overlap: each one stops halfway to its neighbour; too close for a 90 px tap each, the adult checks instead
    const mids = list.map(c => (c[0] + c[1]) / 2);
    if (mids.some((m, i) => i && m - mids[i - 1] < 90)) return adultCheck(wrap.parentNode, 'points to the answer');
    const W = wrap.getBoundingClientRect(), R = v.getBoundingClientRect();
    const off = axis === 'x' ? R.left - W.left : R.top - W.top;
    const cnt = document.createElement('div'); cnt.className = 'np-cnt';
    if (many) { cnt.textContent = `Find ${t.length}.`; wrap.parentNode.appendChild(cnt); }
    const found = new Set();
    list.forEach((c, i) => {
      const z = document.createElement('button'); z.type = 'button'; z.className = 'np-zone'; z.dataset.i = i; z.dataset.ok = t.includes(i) ? '1' : '0';
      z.setAttribute('aria-label', 'Picture ' + (i + 1));
      let lo = c[0] - 8, hi = c[1] + 8;
      if (hi - lo < 96) { lo = (c[0] + c[1]) / 2 - 48; hi = lo + 96; }
      if (i) lo = Math.max(lo, (list[i - 1][1] + c[0]) / 2);
      if (i < list.length - 1) hi = Math.min(hi, (c[1] + list[i + 1][0]) / 2);
      const mid = (lo + hi) / 2, w = hi - lo;
      if (axis === 'x') Object.assign(z.style, { left: (off + mid - w / 2) + 'px', width: w + 'px', top: (R.top - W.top) + 'px', height: Math.max(96, R.height) + 'px' });
      else Object.assign(z.style, { top: (off + mid - w / 2) + 'px', height: w + 'px', left: (R.left - W.left) + 'px', width: Math.max(96, R.width) + 'px' });
      z.onclick = () => {
        if (!t.includes(i)) return nope(z);
        if (!many) return good(z);
        z.classList.add('np-right'); found.add(i);
        cnt.textContent = `${found.size} of ${t.length} found`;
        if (found.size >= t.length) good();
      };
      wrap.appendChild(z);
    });
  }
  function say(e, body) {
    const v = visualOf(e.key);
    if (v) { const pv = document.createElement('div'); pv.className = 'np-pic np-ref'; pv.appendChild(v); body.appendChild(pv); }
    else { const w = wordsOf(e); if (w) body.appendChild(w); }
    const f = document.createElement('div'); f.className = 'np-frame';
    f.innerHTML = esc(e.frame || '').replace(/_{3,}/g, '<span class="np-gap"></span>');
    body.appendChild(f);
    adultCheck(body, 'says it (or points while you say it)');
  }
  function build(e) {
    const ok = e.tool && openTool(e.tool);
    if (banner) banner.remove();
    banner = document.createElement('div'); banner.id = 'npBanner'; banner.className = 'np-banner';
    banner.innerHTML = `<span class="np-ic">🧱</span><b>${esc(e.prompt)}</b>${ok ? '' : '<small>Use real counters or cubes.</small>'}<button type="button" class="np-yes" title="Adult: it is right" aria-label="Adult: it is right">${LU('check')}</button><button type="button" class="np-x" aria-label="Close">${LU('x')}</button>`;
    document.body.appendChild(banner);
    banner.querySelector('.np-x').onclick = () => { banner.remove(); banner = null; };
    banner.querySelector('.np-yes').onclick = () => { banner.classList.add('np-done'); banner.querySelector('.np-yes').innerHTML = LU('check') + ' Yes!'; };
  }
  // match / sort: drag each card to its place (or tap a card, then tap its place)
  function dragMode(e, body) {
    const things = [], places = [];
    if (e.mode === 'match') (e.pairs || []).forEach(([a, b]) => { things.push({ v: a, to: b }); if (!places.includes(b)) places.push(b); });
    else Object.entries(e.groups || {}).forEach(([g, list]) => { places.push(g); list.forEach(x => things.push({ v: x, to: g })); });
    const shuffled = things.slice().sort((a, b) => (String(a.v).length * 7 + String(a.v).charCodeAt(0)) % 5 - (String(b.v).length * 7 + String(b.v).charCodeAt(0)) % 5);
    const pl = e.mode === 'match' ? places.slice().reverse() : places;
    const area = document.createElement('div'); area.className = 'np-drag np-' + e.mode;
    area.innerHTML = `<div class="np-things"></div><div class="np-places"></div>`;
    body.appendChild(area);
    const T = area.querySelector('.np-things'), Pl = area.querySelector('.np-places');
    let sel = null, left = things.length;
    shuffled.forEach(t => {
      const c = document.createElement('button'); c.type = 'button'; c.className = 'np-card'; c.innerHTML = face(t.v, e); c._t = t; T.appendChild(c);
      c.onclick = () => { if (c.classList.contains('np-in') || c._dragged) return; if (sel) sel.classList.remove('np-sel'); sel = sel === c ? null : c; if (sel) sel.classList.add('np-sel'); };
      c.addEventListener('pointerdown', ev => startDrag(ev, c));
    });
    pl.forEach(p => {
      const d = document.createElement('div'); d.className = 'np-place'; d.dataset.v = p;
      d.innerHTML = `<div class="np-ph">${e.mode === 'match' ? face(p, e) : `<span class="np-w np-big">${esc(p)}</span>`}</div><div class="np-slot"></div>`;
      d.onclick = () => { if (sel) { drop(sel, d); } };
      Pl.appendChild(d);
    });
    function drop(c, d) {
      if (!d || c.classList.contains('np-in')) return;
      if (same(c._t.to, d.dataset.v)) {
        c.classList.remove('np-sel'); c.classList.add('np-in'); d.querySelector('.np-slot').appendChild(c); sel = null;
        if (--left === 0) good();
      } else { nope(c); nope(d); }
    }
    function startDrag(ev, c) {
      if (c.classList.contains('np-in')) return;
      const r = c.getBoundingClientRect(), dx = ev.clientX - r.left, dy = ev.clientY - r.top, x0 = ev.clientX, y0 = ev.clientY;
      let moved = false, ghost = null;
      const mv = m => {
        if (!moved && Math.hypot(m.clientX - x0, m.clientY - y0) < 8) return;
        if (!moved) { moved = true; ghost = c.cloneNode(true); ghost.classList.add('np-ghost'); Object.assign(ghost.style, { width: r.width + 'px', height: r.height + 'px' }); document.body.appendChild(ghost); c.style.opacity = '.35'; }
        ghost.style.left = (m.clientX - dx) + 'px'; ghost.style.top = (m.clientY - dy) + 'px';
      };
      const up = u => {
        window.removeEventListener('pointermove', mv); window.removeEventListener('pointerup', up);
        if (!moved) return;
        ghost.remove(); c.style.opacity = '';
        const under = document.elementFromPoint(u.clientX, u.clientY);
        const d = under && under.closest('.np-place');
        if (d && area.contains(d)) drop(c, d); else nope(c);
        c._dragged = true; setTimeout(() => { c._dragged = false; }, 0);
      };
      window.addEventListener('pointermove', mv); window.addEventListener('pointerup', up);
    }
  }
})();
