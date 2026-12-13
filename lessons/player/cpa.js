/* cpa: Make it, See it, Write it (L6; Tim 11-13 Dec; scope /mnt/project-files/large/L6/SCOPE.md and G45_SCOPE.md).
   Every K-5 problem runs Make it (hands-on), then See it (a picture), then Write it (the existing written steps).
   Tim's decisions this file follows:
   - Slides stay as they are. Teacher-led problem slides (Learn, I Do, the first We Do) get one small chip row in the
     green bar: Make it > See it > Write it. A chip opens the Steps at that stage (when the Steps engine can; else at
     the start). NO new slides, NO Concrete switch, NO Skip button.
   - After the first We Do, Make it is one tap-to-open line "Make it if you need to" inside the Steps (mode 'line').
   - Exit ticket: one optional pill "Make it or show it, then write it on paper" (mode 'pill'). No steps on the ticket.
   - Quick facts in Warm-up and Check: See it + Write it only (mode 'quick').
   - K See it = point to the picture (a "Draw ..." visual line becomes "Point to ..."); drawing is a You Do choice.
   Where the words come from: the lesson guide's "Concrete/visual access" card for each problem (window.LESSON.
   guideSlides, details.gsupport): "Concrete (hands-on)" lines are Make it, "Visual" lines are See it. Write it stays
   the Steps' own list (probsteps.js; L5 owns it).
   API (for probsteps.js and guide3.js): window.AwsajCPA = {get(slide, box), forProblem(el), mode(slide), STAGES}.
   get() gives {mode, make: [text], see: [text], mat: [tool keys], tools: {make, see}} or null (no card). */
(function () {
  'use strict';
  if (window.AwsajCPA) return;
  const L = window.LESSON || {};
  const GRADE = String(L.grade || '').toUpperCase();
  const ON = /^(K|G[1-5])$/.test(GRADE);
  const STAGES = [
    { k: 'make', label: 'Make it', tag: 'hands-on', letter: 'M' },
    { k: 'see', label: 'See it', tag: 'picture', letter: 'S' },
    { k: 'write', label: 'Write it', tag: 'numbers', letter: 'W' }];
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const txt = h => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent.replace(/\s+/g, ' ').trim(); };
  const json = s => { try { return JSON.parse(s); } catch (e) { return null; } };

  let P = null, slides = [];

  /* ---------------------------------------------------------------- the card, read once per slide */
  const cache = {};
  function boxes(i) {               // one entry per problem box on slide i (a warm-up slide has 4)
    if (cache[i]) return cache[i];
    const raw = (L.guideSlides || [])[i] || '';
    const d = document.createElement('div'); d.innerHTML = raw;
    const gq = [...d.querySelectorAll(':scope > .gq')];
    const parts = gq.length ? gq : (d.querySelector('h4') ? [d] : []);
    return (cache[i] = parts.map(readCard));
  }
  function lines(sup, role) {       // the <ol> after the h5 whose words match role
    const h = [...sup.querySelectorAll('h5')].find(x => role.test(x.textContent)); if (!h) return [];
    let n = h.nextElementSibling; while (n && n.tagName !== 'OL' && n.tagName !== 'UL' && n.tagName !== 'P' && n.tagName !== 'H5') n = n.nextElementSibling;
    if (!n || n.tagName === 'H5') return [];
    return (n.tagName === 'P' ? [n] : [...n.children]).map(li => txt(li.innerHTML)).filter(Boolean);
  }
  function tool(sup, role) { const e = sup.querySelector(`.gstool[data-role="${role}"]`); return e ? json(e.dataset.best) || [] : []; }
  function readCard(el) {
    const sup = el.querySelector('details.gsupport');
    const head = (el.querySelector('.gqh') || {}).textContent || '';
    if (!sup) return { head, make: [], see: [], mat: [], tools: { make: [], see: [] } };
    const tm = tool(sup, 'concrete'), ts = tool(sup, 'visual');
    return { head, make: lines(sup, /concrete|hands-on/i), see: lines(sup, /^\s*visual/i), mat: tm.map(t => t.k).filter(Boolean), tools: { make: tm, see: ts } };
  }

  /* ---------------------------------------------------------------- which mode a slide is in */
  function secOf(i) { const s = slides[i]; return s ? s.dataset.sec || '' : ''; }
  function firstWeDo() { return slides.findIndex(s => s.dataset.sec === 'We Do'); }
  function mode(i) {
    const sec = secOf(i);
    if (sec === 'Warm-up' || sec === 'Check') return 'quick';
    if (sec === 'Exit') return 'pill';
    if (sec === 'Learn' || sec === 'I Do' || (sec === 'We Do' && i === firstWeDo())) return 'full';
    if (sec === 'We Do' || sec === 'You Do') return 'line';
    return '';
  }
  // K: See it is pointing at the picture on the slide, not drawing it (Tim, 13 Dec)
  function kSee(t) {
    return t.replace(/^Draw (a |an |the )?/i, 'Point to the ')
      .replace(/^Make a drawing of /i, 'Point to ').replace(/^Sketch (a |an |the )?/i, 'Point to the ');
  }
  function get(i, box) {
    if (!ON) return null;
    const m = mode(i); if (!m) return null;
    const b = boxes(i)[box || 0]; if (!b || !(b.make.length || b.see.length)) return null;
    const see = GRADE === 'K' ? b.see.map(kSee) : b.see.slice();
    return { mode: m, head: b.head, make: m === 'quick' ? [] : b.make.slice(), see, mat: b.mat.slice(), tools: b.tools };
  }
  function forProblem(el) {          // the slide and box of a problem element on a slide
    const sec = el && el.closest && el.closest('section'); if (!sec) return null;
    const i = slides.indexOf(sec); if (i < 0) return null;
    const cells = [...sec.querySelectorAll('.wcell, .ccell, .ecell, .cell')];
    const c = el.closest('.wcell, .ccell, .ecell, .cell'), k = c ? Math.max(0, cells.indexOf(c)) : 0;
    return get(i, k);
  }

  /* ---------------------------------------------------------------- slide layer */
  function stepsItem(sec) {          // the Steps engine's problem on this slide (its first one)
    const S = window.AwsajSteps; if (!S || !S.list) return null;
    try { return S.list().find(x => { const it = S._item ? S._item(x.q) : null; return it && it.el && sec.contains(it.el); }) || null; } catch (e) { return null; }
  }
  function openAt(sec, stage) {
    const S = window.AwsajSteps, it = stepsItem(sec);
    if (S && it) { S.open(it.q, { stage }); return; }
    try { P.nav.toast('No steps for this problem yet.'); } catch (e) { }
  }
  function chips(sec, i) {
    const bar = sec.querySelector(':scope > .bar'); if (!bar || bar.querySelector('.cpa-chips')) return;
    const c = get(i, 0); if (!c) return;
    const row = document.createElement('div'); row.className = 'cpa-chips'; row.setAttribute('role', 'group'); row.setAttribute('aria-label', 'Make it, See it, Write it');
    row.innerHTML = STAGES.filter(s => s.k !== 'make' || c.make.length).map((s, n) =>
      `${n ? '<i class="cpa-sep" aria-hidden="true">›</i>' : ''}<button type="button" class="cpa-chip cpa-${s.k}" data-stage="${s.k}"><b>${s.letter}</b>${esc(s.label)}</button>`).join('');
    row.addEventListener('click', e => { const b = e.target.closest('.cpa-chip'); if (!b) return; e.stopPropagation(); openAt(sec, b.dataset.stage); });
    const small = bar.querySelector(':scope > small'); bar.insertBefore(row, small || null);
  }
  function pill(sec, i) {
    if (sec.querySelector('.cpa-pill')) return;
    if (!boxes(i).some(b => b.make.length || b.see.length)) return;
    const p = document.createElement('div'); p.className = 'cpa-pill';
    p.textContent = 'Make it or show it, then write it on paper';
    const tick = sec.querySelector(':scope > .tick');
    if (tick) { tick.classList.add('cpa-tickrow'); tick.appendChild(p); } else sec.appendChild(p);
  }
  function decorate() {
    slides.forEach((sec, i) => { const m = mode(i); if (m === 'full') chips(sec, i); else if (m === 'pill') pill(sec, i); });
  }

  window.AwsajCPA = { get, forProblem, mode: i => mode(i), boxes: i => boxes(i), STAGES, on: ON };

  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav) && tries++ < 300) return setTimeout(wait, 50);
    slides = P.slides && P.slides.length ? [...P.slides] : [...document.querySelectorAll('section[data-sec]')];
    if (ON) decorate();
  })();
})();
