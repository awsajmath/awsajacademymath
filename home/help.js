/* Help (Tim, 26 Dec: "make sure every area has an interactive help which is easy to understand for teachers" and "a help for
   surfaces and the curriculum itself"; he chose A, a corner button and a side panel, and "the story first, then the map").
   One Help everywhere, in place of the "How this works" buttons:
   - the button: a gold pill beside Feedback on every website page; "Help" in the top bar of the lesson player (coach.js
     #lyHow); a round "?" in the head of each window (SPOTS below).
   - the side panel: "Show me this page" (lights up each part in turn), "How do I..." (short jobs) and "How the curriculum
     works" (six short steps, with the map one tap away).
   - a job is done on the real page: the button to press is lit and can be pressed; pressing it goes to the next step. A job
     that opens another page goes on there (sessionStorage).
   All the words are in home/help-words.js (AREAS, CURR, TOOLS), loaded the first time Help is opened. Nothing is saved
   about anyone. Loaded by lessons/player/sitefb.js (website pages), home/howto.js and lessons/player/player.js (lessons).
   A step of a job: [words, where, 'press' | 'go', any, hint]. `any` is a selector: when the teacher chooses (a grade, a lesson),
   every button it finds can be pressed, while `where` is what is lit. `where` can also hold a function (all) => element.
   API: AwsajHelp.open(areaId?), .show(areaId), .job(areaId, n), .curriculum(step | 'map'), .close(), .here() */
(function () {
  'use strict';
  if (window.AwsajHelp) return;
  const me = document.currentScript && document.currentScript.src, BASE = me ? me.replace(/home\/help\.js(\?.*)?$/, '') : '';
  const RUN = 'awsajHelp:run';
  { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = BASE + 'home/help.css'; document.head.appendChild(l); }
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  // the words of a step: escaped, then *word* is bold
  const say = x => esc(x).replace(/\*([^*]+)\*/g, '<b>$1</b>');
  const inPlayer = () => !!(window.AwsajPlayer || document.getElementById('aphdr'));
  let W = null, wait = null;
  function words(then) {
    if (W) return then();
    (wait = wait || []).push(then); if (wait.length > 1) return;
    const s = document.createElement('script'); s.src = BASE + 'home/help-words.js';
    s.onload = () => { W = window.AwsajHelpWords; const q = wait; wait = null; q.forEach(f => f()); };
    s.onerror = () => { wait = null; s.remove(); };
    document.head.appendChild(s);
  }

  /* ---------- finding a part of the page. A selector list; the first one with something on the screen wins. "css :: words"
     also needs the words in it. Open shadow roots (Number Fluency in a lesson) are searched too. */
  const seen = e => { const r = e.getBoundingClientRect(); return r.width > 6 && r.height > 6 && getComputedStyle(e).visibility !== 'hidden' && !e.closest('.ah'); };
  const inView = e => { const r = e.getBoundingClientRect(); return r.bottom > 50 && r.top < innerHeight - 30 && r.right > 0 && r.left < innerWidth; };
  function all(sel) {
    const [css, txt] = sel.split('::').map(s => s.trim()), out = [];
    const roots = [document], nf = document.getElementById('nfRoot'); if (nf && nf.shadowRoot) roots.unshift(nf.shadowRoot);
    roots.forEach(r => { try { out.push(...r.querySelectorAll(css)); } catch (e) { } });
    return out.filter(e => seen(e) && (!txt || (e.innerText || e.getAttribute('aria-label') || '').toLowerCase().includes(txt.toLowerCase())));
  }
  function find(sels) {
    for (const s of [].concat(sels || [])) { if (typeof s === 'function') { const e = s(all); if (e) return e; continue; } const a = all(s); if (a.length) return a.find(inView) || a[0]; }
    return null;
  }

  /* ---------- where the teacher is: every area on the screen now, the one on top first */
  function here() {
    const L = !!inPlayer(), at = crumb();
    return W.AREAS.filter(a => (a.player == null || a.player === L) && (typeof a.on === 'function' ? a.on(find, at) : find(a.on)));
  }
  function crumb() { const c = document.querySelectorAll('.ma-crumbs li'); return c.length ? c[c.length - 1].textContent.trim() : ''; }
  const area = id => W.AREAS.find(a => a.id === id);
  const nameOf = a => (typeof a.name === 'function' ? a.name(W) : a.name);
  const aboutOf = a => (typeof a.about === 'function' ? a.about(W) : a.about);

  /* ---------- the box: one at a time (panel, curriculum, or the light with its card) */
  let box = null, back = null, run = null;
  const zoom = () => (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) * (parseFloat(getComputedStyle(document.body).zoom) || 1);
  function put(cls, html, label) {
    if (box) box.remove();
    box = document.createElement('div'); box.className = 'ah ' + cls;
    if (label) { box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', label); }
    box.innerHTML = html; document.body.appendChild(box); document.dispatchEvent(new CustomEvent('awsaj-help')); return box;   // a running Number Fluency round waits (numfluency.js)
  }
  function close(keep) {
    if (box) { box.remove(); box = null; }
    if (run) { clearTimeout(run.t); clearInterval(run.w); run = null; }
    try { sessionStorage.removeItem(RUN); } catch (e) { }
    if (!keep && back && back.isConnected) { try { back.focus({ preventScroll: true }); } catch (e) { } }
    if (!keep) back = null;
  }
  const head = (t, s) => `<div class="ah-h"><span class="ah-q" aria-hidden="true">?</span><span class="ah-t"><b>${esc(t)}</b><small>${esc(s)}</small></span><button type="button" class="ah-x" data-ah="close" aria-label="Close Help">×</button></div>`;

  /* ---------- the side panel */
  function open(id, from) {
    back = from || document.activeElement;
    words(() => {
      close(true);
      const H = here(), a = (id && area(id)) || H[0] || area('site'), more = H.filter(x => x !== a).slice(0, 5);
      put('ah-panel', `<div class="ah-dim" data-ah="close"></div><aside class="ah-side">${head('Help', 'You are on: ' + nameOf(a))}<div class="ah-b">` +
        `<p class="ah-about">${say(aboutOf(a))}</p>` +
        `<button type="button" class="ah-big" data-ah="show"><span>Show me this ${a.kind || 'page'}<small>${a.see.length} short step${a.see.length === 1 ? '' : 's'}. It lights up each part.</small></span><i aria-hidden="true">›</i></button>` +
        (a.jobs && a.jobs.length ? `<div class="ah-cap">How do I…</div>` + a.jobs.map((j, i) => `<button type="button" class="ah-job" data-ah="job" data-n="${i}">${esc(j[0])}</button>`).join('') : '') +
        (more.length ? `<div class="ah-cap">Also on this screen</div><div class="ah-more">${more.map(x => `<button type="button" data-ah="area" data-id="${x.id}">${esc(nameOf(x))}</button>`).join('')}</div>` : '') +
        `<div class="ah-cap ah-end">The big picture</div><button type="button" class="ah-cur" data-ah="curr"><span>How the curriculum works<small>Pathways, domains, units, lessons, assessments, groups</small></span><i aria-hidden="true">›</i></button>` +
        `<a class="ah-lk" href="${BASE}guides.html">3 guides to read or print</a></div></aside>`, 'Help');
      box.dataset.area = a.id; box.querySelector('.ah-big').focus({ preventScroll: true });
    });
  }

  /* ---------- the light: run = { a, steps: [{t, d, sel, press, wait}], i, job } */
  function show(id) { words(() => { const a = area(id) || here()[0]; start({ a, kind: 'show', name: nameOf(a), steps: a.see.map(s => ({ t: s[0], d: s[1], sel: s[2] })) }); }); }
  function job(id, n, i) {
    words(() => { const a = area(id), j = a && a.jobs[n]; if (!j) return;
      start({ a, kind: 'job', n, name: j[0], steps: (typeof j[1] === 'function' ? j[1](find) : j[1]).map(s => ({ t: j[0], d: s[0], sel: s[1], press: s[2] === 'press' || s[2] === 'go', go: s[2] === 'go', any: s[3] || '', hint: s[4] || '' })) }, i); });
  }
  function start(r, i) {
    close(true); run = r; r.i = i || 0; r.el = null;
    put('ah-run', '<div class="ah-hole" hidden></div><div class="ah-card" role="dialog" aria-live="polite"></div>');
    draw();
  }
  function draw() {
    const s = run.steps[run.i], n = run.steps.length, last = run.i === n - 1, r = run, i = run.i;
    clearTimeout(r.t); clearInterval(r.w);
    r.el = find(s.sel); r.tries = 0;
    // a part that is still opening (a page, a window): look again for a few seconds
    if (!r.el && s.sel) r.w = setInterval(() => { if (run !== r || r.i !== i || ++r.tries > 24) return clearInterval(r.w); const e = find(s.sel); if (e) { clearInterval(r.w); r.el = e; bring(); r.press(); place(); } }, 250);
    const card = box.querySelector('.ah-card');
    card.innerHTML = head(r.kind === 'job' ? r.name + '?' : s.t, r.kind === 'job' ? 'How do I…' : r.name) + `<div class="ah-b"><p>${say(s.d)}</p><div class="ah-try" hidden></div>` +
      `<div class="ah-f"><span>Step ${i + 1} of ${n}</span><button type="button" data-ah="back"${i ? '' : ' disabled'}>‹ Back</button><button type="button" class="k" data-ah="next">${last ? 'Done' : 'Next ›'}</button></div>` +
      `<button type="button" class="ah-lk" data-ah="menu">All help</button></div>`;
    r.press = () => { const p = card.querySelector('.ah-try'); p.hidden = !(s.press && r.el); p.textContent = s.hint || 'Press the lit button. Go ahead, try it.'; };
    r.press(); bring(); place();
    card.querySelector('[data-ah=next]').focus({ preventScroll: true });
  }
  function bring() {
    const e = run.el; if (!e) return; let r = e.getBoundingClientRect(); const bar = barH();
    if (r.top < bar + 8 || r.bottom > innerHeight - 20) { try { e.scrollIntoView({ block: r.height > innerHeight * .5 ? 'start' : 'center', inline: 'nearest', behavior: 'instant' }); } catch (x) { }
      r = e.getBoundingClientRect(); if (r.top < bar + 8 && !e.closest('#maTop')) scrollBy({ top: r.top - bar - 16, behavior: 'instant' }); }
  }
  function barH() { const b = document.getElementById('maTop') || document.getElementById('nfTop') || document.getElementById('gTop'); return b && !inPlayer() ? Math.max(0, b.getBoundingClientRect().bottom) : 0; }
  function place() {
    if (!run || !box) return;
    if (run.el && !run.el.isConnected) run.el = find(run.steps[run.i].sel);
    const e = run.el, hole = box.querySelector('.ah-hole'), card = box.querySelector('.ah-card'), z = zoom(), vw = innerWidth / z, vh = innerHeight / z;
    card.style.width = Math.min(440, vw - 24) + 'px'; card.style.maxHeight = vh - 24 + 'px';
    const cw = card.offsetWidth, ch = card.offsetHeight;
    box.dataset.found = e ? 1 : 0; box.classList.toggle('ah-none', !e); hole.hidden = !e;
    if (!e) { card.style.left = (vw - cw) / 2 + 'px'; card.style.top = Math.max(12, (vh - ch) / 2) + 'px'; return; }
    const q = e.getBoundingClientRect(), p = 6, L = Math.max(4, q.left / z - p), T = Math.max(4, q.top / z - p), R = Math.min(vw - 4, q.right / z + p), B = Math.min(vh - 4, q.bottom / z + p);
    Object.assign(hole.style, { left: L + 'px', top: T + 'px', width: Math.max(16, R - L) + 'px', height: Math.max(16, B - T) + 'px' });
    // the card goes where it covers least of the lit part: below, above, right, left, else a corner
    const mx = Math.max(12, Math.min(vw - cw - 12, (L + R) / 2 - cw / 2)), my = Math.max(12, Math.min(vh - ch - 12, (T + B) / 2 - ch / 2));
    let x, y;
    if (vh - B >= ch + 26) { x = mx; y = B + 14; } else if (T >= ch + 26) { x = mx; y = T - ch - 14; }
    else if (vw - R >= cw + 26) { x = R + 14; y = my; } else if (L >= cw + 26) { x = L - cw - 14; y = my; }
    else { x = Math.max(12, R - cw - 18); y = Math.max(12, B - ch - 18); }
    card.style.left = x + 'px'; card.style.top = y + 'px';
  }
  function step(d) {
    const j = run.i + d; if (j < 0) return;
    if (j >= run.steps.length) return close();
    run.i = j; run.did = null; draw();
  }
  // while the light is on, only Help and the lit button can be pressed; pressing the lit button does it, then goes on
  // A press made by the page's own code goes through: many buttons (Next, Show answer) press an older, hidden button.
  // A tab works on pointerup and may send no click of its own: a press that began and ended on the lit button counts.
  let began = null;
  // the lit button was pressed: it does its own job first, then Help goes on (or closes after the last step)
  function done(s) {
    const r = run, i = r.i, last = i === r.steps.length - 1; if (r.did === i) return; r.did = i;
    if (s.go && !last) { try { sessionStorage.setItem(RUN, JSON.stringify({ a: r.a.id, n: r.n, i: i + 1, t: Date.now() })); } catch (x) { } }
    r.t = setTimeout(() => { if (run === r && r.i === i) { if (last) close(true); else step(1); } }, last ? 80 : 350);
  }
  const inside = (e, r) => e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom;
  function guard(e) {
    const path = e.composedPath ? e.composedPath() : [e.target], ask = path.find(x => x.dataset && x.dataset.help != null);
    if (run && !e.isTrusted && !path.includes(box) && !ask) return;
    // a press in Help, or on a Help button, is for Help only: a menu or a window under it stays open
    if ((box && path.includes(box)) || (ask && !run)) { if (e.type === 'pointerup') return; e.stopImmediatePropagation(); if (e.type === 'click') pressed(e, ask); return; }
    if (!run || !box) return;
    const s = run.steps[run.i], at = run.el && (s.any ? path.find(x => x.matches && x.matches(s.any)) : path.includes(run.el) && run.el), on = !!at;      // any: every button of the row can be pressed (all the grades), not only the lit one
    if (e.type === 'pointerdown') began = on ? { r: at.getBoundingClientRect() } : null;
    const hit = on || (/^(pointerup|click)$/.test(e.type) && !!began && inside(e, began.r));
    if (e.type === 'pointerup') { if (hit && began && s.press) done(s); return; }
    if (hit && s.press) {
      if (e.type === 'click') done(s);
      return;
    }
    e.preventDefault(); e.stopPropagation(); if (e.stopImmediatePropagation) e.stopImmediatePropagation();
    if (e.type === 'click') { const c = box.querySelector('.ah-card'); c.classList.remove('nudge'); void c.offsetWidth; c.classList.add('nudge'); }
  }
  ['pointerdown', 'mousedown', 'touchstart', 'pointerup', 'click'].forEach(t => window.addEventListener(t, guard, { capture: true, passive: false }));

  /* ---------- how the curriculum works: the story (6 steps), and the map */
  let cur = 0;
  function curriculum(k) {
    if (!back) back = document.activeElement;
    words(() => {
      close(true); const C = W.CURR;
      if (k === 'map') return map(null);
      cur = Math.max(0, Math.min(C.story.length - 1, k | 0)); const s = C.story[cur], n = C.story.length;
      put('ah-page', `<div class="ah-pg"><div class="ah-ph"><h1>How the curriculum works</h1><button type="button" class="ah-w" data-ah="map">See it all on one map</button><button type="button" class="ah-x" data-ah="close" aria-label="Close Help">×</button></div>` +
        `<ol class="ah-dots">${C.story.map((x, i) => `<li><button type="button" data-ah="story" data-n="${i}" class="${i === cur ? 'now' : i < cur ? 'done' : ''}"${i === cur ? ' aria-current="step"' : ''}><i>${i < cur ? '✓' : i + 1}</i>${esc(x.tab)}</button></li>`).join('')}</ol>` +
        `<section class="ah-story"><div><span class="ah-num">${cur + 1}</span><h2>${esc(s.t)}</h2>${s.d.map(p => `<p>${say(p)}</p>`).join('')}</div><div class="ah-rows">${s.rows.map(r => `<div style="background:${r[0]}"><b>${esc(r[1])}</b><span>${esc(r[2])}</span></div>`).join('')}</div></section>` +
        `<div class="ah-f"><span>Step ${cur + 1} of ${n}</span>${s.go ? `<button type="button" data-ah="go" data-n="${cur}">${esc(s.go[0])}</button>` : ''}<button type="button" data-ah="story" data-n="${cur - 1}"${cur ? '' : ' disabled'}>‹ Back</button>` +
        `<button type="button" class="k" data-ah="${cur === n - 1 ? 'map' : 'story'}" data-n="${cur + 1}">${cur === n - 1 ? 'See the map ›' : 'Next ›'}</button></div></div>`, 'How the curriculum works');
      box.querySelector('.ah-f .k').focus({ preventScroll: true });
    });
  }
  const dark = c => c === '#2E7D32' || c === '#6A4C93';   // the lesson parts: white words
  function map(id) {
    const C = W.CURR, cells = C.map.flatMap(r => r[2]), on = cells.find(c => c.id === id) || null;
    const pg = box && box.querySelector('.ah-pgm'), y = pg ? pg.closest('.ah-page').scrollTop : 0;   // a tap keeps its place on a small screen
    put('ah-page', `<div class="ah-pg ah-pgm"><div class="ah-ph"><h1>How the curriculum works</h1><span>Tap any box to learn about it.</span><button type="button" class="ah-w" data-ah="story" data-n="0">Step by step</button><button type="button" class="ah-x" data-ah="close" aria-label="Close Help">×</button></div>` +
      `<div class="ah-map">${C.map.map((r, i) => `<div class="ah-mr ${r[1]}"><div class="ah-ml"><i>${i + 1}</i>${esc(r[0])}</div>${r[2].map(c => `<button type="button" data-ah="cell" data-id="${c.id}" aria-pressed="${c === on}" class="${(c === on ? 'on ' : '') + (c.req ? 'req ' : '') + (dark(c.c) ? 'dk' : '')}" style="--c:${c.c}">${c.n ? `<i>${c.n}</i>` : ''}<span>${c.req != null ? `<em>${c.req ? 'Required' : 'Suggested'}</em>` : ''}<b>${esc(c.t)}</b>${c.s ? `<small>${esc(c.s)}</small>` : ''}</span></button>`).join('')}</div>`).join('')}</div>` +
      `<div class="ah-say" aria-live="polite">${on ? `<b class="${on.req || dark(on.c) ? 'dk' : ''}" style="background:${on.req ? '#B3261E' : on.c}">${esc(on.t)}</b><p>${say(on.d)}</p>${on.go ? `<button type="button" class="k" data-ah="cellgo" data-id="${on.id}">${esc(on.go[0])}</button>` : ''}` : '<p>Start at the top. Each row goes inside the row above it.</p>'}</div></div>`, 'Map of the curriculum');
    if (y) box.querySelector('.ah-pgm').closest('.ah-page').scrollTop = y;
    const f = box.querySelector(on ? '.ah-map .on' : '.ah-map button'); if (f) f.focus({ preventScroll: true });
  }
  // open a page: 'home', { route } of the home app, or an address from the site's root
  function go(to) {
    close(true);
    if (typeof to === 'object') { try { localStorage.setItem('awsaj_route', JSON.stringify(to.route)); sessionStorage.setItem('awsajSeen', '1'); } catch (e) { } location.href = BASE + 'index.html'; }
    else if (to === 'lesson') { if (inPlayer()) return show(document.documentElement.classList.contains('cu-on') ? 'catchlesson' : 'lesson'); try { sessionStorage.setItem(RUN, JSON.stringify({ a: 'lesson', show: 1, t: Date.now() })); } catch (e) { } location.href = BASE + W.CURR.sample; }
    else location.href = BASE + to;
  }

  /* ---------- presses and keys in Help */
  function pressed(e, ask) {
    if (ask) { e.preventDefault(); return open(ask.dataset.help || null, ask); }
    const b = e.target.closest('[data-ah]'); if (!b) return;
    const k = b.dataset.ah, id = box.dataset.area; e.preventDefault();
    if (k === 'close') close(); else if (k === 'show') show(id); else if (k === 'job') job(id, +b.dataset.n); else if (k === 'area') open(b.dataset.id, back);
    else if (k === 'next') step(1); else if (k === 'back') step(-1); else if (k === 'menu') open(run.a.id, back);
    else if (k === 'curr') curriculum(0); else if (k === 'story') curriculum(+b.dataset.n); else if (k === 'map') curriculum('map');
    else if (k === 'cell') map(b.dataset.id); else if (k === 'go') go(W.CURR.story[+b.dataset.n].go[1]);
    else if (k === 'cellgo') go(W.CURR.map.flatMap(r => r[2]).find(c => c.id === b.dataset.id).go[1]);
  }
  window.addEventListener('keydown', e => {
    if (!box) return;
    const typing = /INPUT|TEXTAREA|SELECT/.test((document.activeElement || {}).tagName || '') && !box.contains(document.activeElement);
    const page = box.classList.contains('ah-page') && box.querySelector('.ah-story');
    if (e.key === 'Escape') close();
    else if (typing) return;
    else if (e.key === 'ArrowRight' && (run || page)) { if (run) step(1); else curriculum(cur + 1); }
    else if (e.key === 'ArrowLeft' && (run || page)) { if (run) step(-1); else curriculum(cur - 1); }
    else if (e.key === 'Tab') {
      const f = [...box.querySelectorAll('button:not([disabled]),a[href]')]; if (run && run.el && run.steps[run.i].press) f.push(...(run.steps[run.i].any ? all(run.steps[run.i].any) : [run.el]));
      const i = f.indexOf(document.activeElement); (f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length] || f[0]).focus();
    } else if (box.contains(document.activeElement) || !run) { if (!/^(Shift|Control|Alt|Meta)$/.test(e.key)) e.stopImmediatePropagation(); return; }
    else return;
    e.preventDefault(); e.stopImmediatePropagation();
  }, true);
  addEventListener('resize', place); addEventListener('scroll', place, true);

  /* ---------- the buttons: the pill on a website page, and a round "?" in the head of each window */
  const SPOTS = [
    ['.prp-h > .prp-x', 'print'], ['.asg-h > .asg-x', 'assign'], ['.wkr-x', 'weekready'],
    ['.rh > .rx', 'resources'], ['.nph > .npx', 'print-lesson'], ['#stPanel .st-h > [data-st-act="setup"]', 'stations'],
    ['.ps-layer .ps-x', 'steps'], ['.fe-grp > .fe-x', 'groupend'], ['.fe-x[data-fe="close"]', 'finish'], ['#cuEnd .cu-x', 'catchend'], ['.sh-h > [data-x]', 'settings-lesson'], ['.np-top > .np-x', 'nowriting'],
    ['.hm2-sbar > .mono', 'setup'], ['#maSetup .hm-x', 'settings'], ['.sp-h > .sp-x', 'standard'], ['.ch-h > .ch-x', 'challenge'], ['.gp-h > .gp-x', 'grouplesson'], ['.mr-h > .mr-x', 'moreresources'],
    ['.pwl-ph > .pwl-x', 'lessonlinks'], ['.tm-h > [data-tm="close"]', 'corrections'], ['.wwb-n > .wwb-x', 'whereweare'], ['.bd-top > .bd-pages', 'board'], ['.shh > .sx', 'lesson']];
  function spots() {
    SPOTS.forEach(([sel, id]) => document.querySelectorAll(sel).forEach(x => {
      if (x.parentElement.querySelector(':scope > .ah-qb')) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'ah-qb'; b.dataset.help = id; b.textContent = '?'; b.title = 'Help: how to use this window'; b.setAttribute('aria-label', 'Help with this window');
      x.before(b);
    }));
  }
  function mount() {
    if (/[?&]printpop=1/.test(location.search) || /[?&]print=/.test(location.search)) return;
    let q = 0; new MutationObserver(() => { if (!q) q = requestAnimationFrame(() => { q = 0; spots(); }); }).observe(document.body, { childList: true, subtree: true }); spots();
    let up = null; try { up = parent !== window && parent.AwsajHelp; } catch (e) { }   // a page of ours inside another: the button is on the outer page
    const pill = () => {
      if (up || document.getElementById('awHelpBtn')) return;
      const b = document.createElement('button'); b.type = 'button'; b.id = 'awHelpBtn'; b.dataset.help = ''; b.title = 'Help: see how this page works, or how to do a job'; b.innerHTML = '<span aria-hidden="true">?</span>Help';
      document.body.appendChild(b);
      const beside = () => { const f = document.getElementById('sfbBtn'); if (f) b.style.right = f.offsetWidth + 24 + 'px'; };
      beside(); setTimeout(() => { beside(); const f = document.getElementById('sfbBtn'); if (f && window.ResizeObserver) new ResizeObserver(beside).observe(f); }, 800); addEventListener('load', beside);   // Feedback gets wider when a note waits addEventListener('resize', beside);
    };
    // a lesson has Help in its top bar (coach.js #lyHow); the older layouts of the player have no such bar: the button, above their bars
    if (!inPlayer()) pill(); else setTimeout(() => { if (!document.getElementById('lyHow')) { document.documentElement.classList.add('ah-low'); pill(); } }, 3500);
    let r = null; try { r = JSON.parse(sessionStorage.getItem(RUN) || 'null'); sessionStorage.removeItem(RUN); } catch (e) { }
    if (r && Date.now() - r.t < 30000) { let n = 0; const t = setInterval(() => { const ok = !inPlayer() || (window.AwsajLayoutMap && window.AwsajLayoutMap.ready) || n > 25; if (!ok && n++ < 60) return; clearInterval(t); if (window.AwsajTour && window.AwsajTour.stop) window.AwsajTour.stop(); if (r.show) show(r.a); else job(r.a, r.n, r.i); }, 200); }
  }
  window.AwsajHelp = { open, show, job, curriculum, close: () => close(), here: () => (W ? here().map(a => a.id) : []), words, find };
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);
})();
