/* The Catch-up lesson (Tim, 25 Dec 2026: "Yes, all strands"): about 15 minutes of a lesson for an Intervention group. One Make it
   and See it (an I Do, its Steps opened at Make it), 4 problems, a 2 question check, then "Did the group pass?". When the check
   asks 2 skills (audit, 26 Dec 2026): 2 short examples, one for each skill, then 3 problems, still about 15 minutes. Passed: the
   next catch-up lesson. Not yet: the full lesson. Opened by the strand page (lessons/intervention/catchup.js) at
   #slides&pw=<strand>&catch=<strand>; without catch= in the address this file is not loaded (player.js) and the lesson is unchanged.
   The slides are the lesson's own; which ones: lessons/intervention/catchup.json. The words "Problem 2 of 4" on the title bar and the
   number in the blue circle are drawn by CSS, so a slide's own words do not change (Show answer, Steps and the tools find
   a problem by its words). The lesson parts row (partbar.js) is drawn by bar() here, and Finish lesson (endlesson.js) opens
   finish(). short.js leaves Next and Back alone while this is on. Ticks: catchstore.js.
   API: window.AwsajCatch = { on, steps, bar, finish, close, isOpen, next } */
(function () {
  'use strict';
  if (window.AwsajCatch) return;
  const P = window.AwsajPlayer, HERE = (document.currentScript && document.currentScript.src) || '';
  const STRAND = decodeURIComponent((location.hash.match(/(?:^#|&)catch=([a-z-]+)/) || [])[1] || '');
  const SLUG = (location.pathname.match(/\/lessons\/([^/]+)\/(?:index\.html)?$/) || [])[1] || '';
  if (!P || !P.nav || !STRAND || !SLUG || !HERE) return;
  const DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1), SITE = new URL('../../', DIR).href;
  const C = window.AwsajCatch = { on: true, steps: [] };
  const root = document.documentElement;
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const script = f => new Promise(res => { const s = document.createElement('script'); s.src = DIR + f; s.onload = s.onerror = res; document.body.appendChild(s); });
  { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'catchup.css'; document.head.appendChild(l); }
  let MIN = { see: 5, p: 6, c: 4 };                         // an estimate: 15 minutes in all (2 examples: build())
  const barOf = el => ((el.querySelector('.bar span') || {}).textContent || '').trim();
  const again = () => { try { window.AwsajParts && window.AwsajParts.render && window.AwsajParts.render(); } catch (e) { } try { const A = window.AwsajAplus; A && A.renderPos && A.renderPos(); } catch (e) { } };
  const off = () => { C.on = false; root.classList.remove('cu-on'); P.skip(null); again(); };
  let D = null, learn = -1, at = 0;
  const cur = () => P.nav.cur(), idx = i => C.steps.findIndex(s => s.i === i);

  // slide code (W2) -> slide index, the same rule as short.js classify()
  function slides() {
    const xp = s => /^Extra Practice/i.test(barOf(s)), by = { I: [], W: [], Y: [], X: [], E: [] };
    P.slides.forEach((s, i) => { const sec = s.dataset.sec, b = barOf(s); if (s.dataset.ms) return;
      if (xp(s)) by.X.push(i); else if (sec === 'I Do') by.I.push(i); else if (sec === 'We Do') by.W.push(i); else if (sec === 'Exit') by.E.push(i);
      else if (sec === 'You Do' && !/answers/i.test(b) && !s.querySelector('.ylist')) by.Y.push(i);
      else if (sec === 'Learn' && learn < 0) learn = i; });
    return code => { const L = by[code[0]] || [], i = L[+code.slice(1) - 1]; return i == null ? -1 : i; };
  }
  function build() {
    const l = D.lessons[SLUG]; if (!l) return false;
    const at = slides(), out = [], two = !!l.two, see = l.s || [['I1', 'ido-0']];
    if (see.length > 1) MIN = { see: 6, p: 5, c: 4 };
    see.forEach((x, k) => out.push({ part: 'see', i: at(x[0]), n: k + 1, name: 'Make it and See it' + (see.length > 1 ? ' ' + (k + 1) + ' of ' + see.length : ''), q: x[1] }));
    l.p.forEach((x, k) => out.push({ part: 'p', i: at(x[0]), n: k + 1, name: 'Problem ' + (k + 1) + ' of ' + l.p.length, q: x[1] }));
    l.c.forEach((x, k) => out.push({ part: 'c', i: at(x[0]), n: k + 1, name: two ? 'Check: 2 questions' : 'Check ' + (k + 1) + ' of ' + l.c.length, q: x[1], two }));
    if (out.some(s => s.i < 0)) return false;
    C.steps = out;
    out.forEach(s => { const el = P.slides[s.i]; el.classList.add('cu-s'); el.style.setProperty('--cu', JSON.stringify(s.name));
      if (s.part !== 'see' && !s.two && el.querySelectorAll('.badge').length === 1) { el.style.setProperty('--cuf', getComputedStyle(el.querySelector('.badge')).fontSize); el.classList.add('cu-n1'); el.style.setProperty('--cun', JSON.stringify(String(s.n))); } });
    return true;
  }

  /* ---- Next and Back walk the plan in its own order; from another slide (Key words) they go back to it; after the last: the card */
  function step(d) {
    const k = idx(cur());
    if (k < 0) return C.steps[Math.min(at, C.steps.length - 1)].i;
    if (k + d >= C.steps.length) { setTimeout(finish, 0); return P.slides.length; }   // no such slide: stay here
    if (d > 0 && C.steps[k + d].part === 'see') setTimeout(() => openSteps(C.steps[k + d]), 0);   // the second example: its Steps too
    return k + d < 0 ? -1 : C.steps[k + d].i;
  }

  /* ---- the lesson parts row (partbar.js asks for it): the same boxes as the full lesson's row */
  function bar() {
    if (!C.steps.length) return '';
    const c = cur(), k = idx(c); if (k >= 0) at = k;
    const PT = [['see', 'Make it and See it', '#1F5FA8'], ['p', C.steps.filter(s => s.part === 'p').length + ' problems', '#2E7D32'], ['c', '2 question check', '#4A4F5A']];
    const part = ([id, name, col]) => { const S = C.steps.filter(s => s.part === id); if (!S.length) return ''; const last = C.steps.indexOf(S[S.length - 1]), here = k >= 0 && C.steps[k].part === id;
      return `<div class="pb-part${here ? ' here' : ''}${at > last ? ' done' : ''}" data-part="${S.map(s => s.i).join(' ')}" data-name="${esc(name)}" title="Go to ${esc(name)}, about ${MIN[id]} minutes" style="--pc:${col}"><div class="pb-top"><button type="button" class="pb-name" data-go="${S[0].i}">${esc(name)}</button></div>` +
        `<span class="pb-sub">${MIN[id]} min</span><div class="pb-dots">${S.length > 1 ? S.map(s => { const j = C.steps.indexOf(s); return `<span class="pb-dot${j < at ? ' f' : ''}${j === k ? ' c' : ''}" data-go="${s.i}"></span>`; }).join('') : `<span class="pb-cu">${MIN[id]} min</span>`}</div></div>`; };
    const key = learn < 0 ? '' : `<div class="pb-grp g-time out" role="group" aria-label="If they need it"><span class="pb-chip"><span>If they</span><span>need it</span></span><div class="pb-part${c === learn ? ' here' : ''}" data-part="${learn}" data-name="Key words" title="The Learn slide: the key words and the idea" style="--pc:#1E8C80"><div class="pb-top"><button type="button" class="pb-name" data-go="${learn}">Key words</button></div><span class="pb-sub">Learn</span><div class="pb-dots"><span class="pb-cu">Learn</span></div></div></div>`;
    return `<div class="pb-grp g-core g-cu" role="group" aria-label="Catch-up lesson, about 15 minutes"><span class="pb-chip"><span>Catch-up</span><span>15 min</span></span>${PT.map(part).join('')}</div>${key}` +
      `<a class="pb-act pb-full" href="${esc(fullHref())}" title="Every slide of this lesson">Full&nbsp;lesson</a>`;
  }
  const hash = s => '#slides&pw=' + encodeURIComponent(STRAND) + (s ? '&catch=' + encodeURIComponent(STRAND) : '');
  // ?full=1: the same page with another hash would not load again
  const fullHref = () => SITE + 'lessons/' + SLUG + '/?full=1' + hash(false);
  const pathHref = () => SITE + 'lessons/intervention/' + encodeURIComponent(STRAND) + '/#catchup';

  /* ---- Did the group pass? */
  let card = null;
  const GN = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const isOpen = () => !!(card && !card.hidden), S = () => window.AwsajCatchStore;
  function render() {
    const l = D.lessons[SLUG], st = S().state(STRAND, SLUG), gs = S().groups(STRAND), g = S().group(STRAND), L = S().list(D, STRAND), here = L.find(x => x.slug === SLUG), nx0 = S().next(D, STRAND, SLUG);
    // the last lesson of a grade: its step check comes before the next grade (Ana, 30 Dec 2026)
    const gate = nx0 && here && nx0.grade !== here.grade && S().check(STRAND, here.grade) !== 'p', nx = gate ? null : nx0;
    const t = x => (D.lessons[x] || {}).t || x;
    const pick = gs.length > 1 ? `<div class="cu-gs" role="radiogroup" aria-label="Which group">${gs.map(x => `<button type="button" role="radio" aria-checked="${x.id === g.id}" data-cu-g="${esc(x.id)}">${esc(x.name)}</button>`).join('')}</div>` : '';
    const back = `<a class="cu-back" href="${esc(pathHref())}">Back to the Catch-up path</a>`;
    const tail = st === 'p' ? (nx ? `<a class="cu-big y" href="${esc(SITE + 'lessons/' + nx.slug + '/' + hash(true))}"><small>Go on. The next lesson:</small>${esc(t(nx.slug))}</a>` : `<p class="cu-end">${esc(gate ? `The ${GN[here.grade]} lessons are done. Give the ${GN[here.grade]} step check next. It is on the Catch-up path.` : S().after(D, STRAND, SLUG))}</p>`) + back
      : st === 'n' ? `<a class="cu-big n" href="${esc(fullHref())}"><small>Teach it again with more time:</small>Open the full lesson</a>` + back : back;
    card.innerHTML = `<div class="cu-in" role="dialog" aria-modal="false" aria-labelledby="cuH"><button type="button" class="cu-x" data-cu="close" title="Close: back to the slide (Esc)">Close</button>` +
      `<p class="cu-k">Catch-up · ${esc(l.t)}${g ? ' · ' + esc(g.name) : ''}</p><h2 id="cuH">Did the group pass?</h2><p class="cu-rl">Pass: about <b>8 of every 10</b> students got both check questions right.</p>${pick}` +
      `<div class="cu-2"><button type="button" class="cu-m y" data-cu="p" aria-pressed="${st === 'p'}">Passed</button><button type="button" class="cu-m n" data-cu="n" aria-pressed="${st === 'n'}">Not yet</button></div>${tail}` +
      `<p class="cu-nt">The tick is for the group, saved on this computer only. No student names.</p></div>`;
  }
  function finish() {
    if (!C.on || !D || !S()) return;
    if (!card) { card = document.createElement('div'); card.id = 'cuEnd'; card.className = 'ap-ui'; document.body.appendChild(card);
      card.addEventListener('click', e => { if (e.target === card) return close(); const g = e.target.closest('[data-cu-g]'), b = e.target.closest('[data-cu]');
        if (g) { S().setGroup(STRAND, g.dataset.cuG); return render(); } if (!b) return; if (b.dataset.cu === 'close') return close();
        const v = b.dataset.cu, was = S().state(STRAND, SLUG) === v; S().mark(STRAND, SLUG, was ? '' : v); render(); const f = card.querySelector('.cu-big') || card.querySelector('.cu-m'); if (f) f.focus(); }); }
    render(); card.hidden = false; const f = card.querySelector('.cu-m'); if (f) f.focus({ preventScroll: true });
  }
  function close() { if (card) card.hidden = true; }
  document.addEventListener('keydown', e => { if (!isOpen()) return; if (e.key === 'Escape') { close(); e.preventDefault(); e.stopPropagation(); } else if (/^(Arrow|Page)/.test(e.key) || e.key === ' ' && !e.target.closest('#cuEnd')) e.stopPropagation(); }, true);

  /* ---- start: at Make it and See it, with its Steps open at the Make it stage */
  const opened = new Set();
  function openSteps(s) {
    if (!s || s.part !== 'see' || opened.has(s.i)) return; opened.add(s.i); let n = 0;
    (function wait() { const W = window.AwsajSteps; if ((!W || !W.ready) && n++ < 150) return setTimeout(wait, 100);
      if (W && W.has && W.has(s.q) && cur() === s.i && !isOpen()) try { W.open(s.q); } catch (e) { } })();
  }
  // aplus.js: the words between Back and Next; coach.js: the lesson clock's parts
  const pos = () => { const k = idx(cur()); return k < 0 ? null : [C.steps[k].name, 'Catch-up · ' + (k + 1) + ' of ' + C.steps.length]; };
  const PN = { see: 'Make it', p: 'Problems', c: 'Check' };
  const plan = () => ['see', 'p', 'c'].map(k => ({ name: PN[k], min: MIN[k], on: true })), partNow = () => { const k = idx(cur()); return k < 0 ? null : PN[C.steps[k].part]; };
  Object.assign(C, { pos, plan, partNow, bar, finish, close, isOpen, step });
  Promise.all([fetch(SITE + 'lessons/intervention/catchup.json').then(r => (r.ok ? r.json() : null)).catch(() => null), script('catchstore.js')]).then(([d]) => {
    D = d; if (!D || !D.lessons || !(D.strands || {})[STRAND] || !build()) return off();
    const keep = new Set(C.steps.map(s => s.i)); root.classList.add('cu-on');
    P.skip(i => !keep.has(i), step);
    const reload = (() => { try { return performance.getEntriesByType('navigation')[0].type === 'reload'; } catch (e) { return false; } })();
    if (!reload || !keep.has(cur())) { P.nav.go(C.steps[0].i); openSteps(C.steps[0]); } else at = idx(cur());
    again();
  });
  // another catch-up address in this same tab: load it
  addEventListener('hashchange', () => { if (!/[#&]catch=/.test(location.hash) && C.on && /^#slides/.test(location.hash)) location.reload(); });
})();
