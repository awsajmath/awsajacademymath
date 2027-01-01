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
  const ON = /^(K|G[1-5])$/.test(GRADE) && !window.AWSAJ_CPA_OFF;   // AWSAJ_CPA_OFF: the Steps tests of the Write it engine alone
  const STAGES = [
    { k: 'make', label: 'Make it', tag: 'hands-on', letter: 'M' },
    { k: 'see', label: 'See it', tag: 'picture', letter: 'S' },
    { k: 'write', label: 'Write it', tag: 'numbers', letter: 'W' },
    { k: 'know', label: 'Know it', tag: 'say it', letter: 'K' }];   // Know it (Ana, 13 Dec): the class echo and the answer
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const txt = h => { const d = document.createElement('div'); d.innerHTML = h; return d.textContent.replace(/\s+/g, ' ').trim(); };
  const json = s => { try { return JSON.parse(s); } catch (e) { return null; } };

  let P = null, slides = [];

  /* ---------------------------------------------------------------- the card, read once per slide */
  const cache = {};
  function boxes(i) {               // one entry per problem box on slide i (a warm-up slide has 4)
    if (cache[i]) return cache[i];
    // an assessment question's slide holds the plain test note until its Show me is pressed (lessons/paper/paper.js): read its own card
    const gp = L.paper && L.paper.help && slides[i] && (L.guideProblems || {})[slides[i].dataset.q];
    const raw = (gp && gp.html) || (L.guideSlides || [])[i] || '';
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
    // the guide's own lines (Introduce, Teaching point, How to do it): the problem types read the numbers there (cpa_types.js)
    const tp = [...el.querySelectorAll('h4')].filter(h => /^(Introduce|Teaching point|How to do it)/.test(h.textContent)).map(h => { const n = h.nextElementSibling; return n ? txt(n.innerHTML) : ''; }).join(' ');
    if (!sup) return { head, tp, make: [], see: [], mat: [], tools: { make: [], see: [] } };
    const tm = tool(sup, 'concrete'), ts = tool(sup, 'visual');
    return { head, tp, make: lines(sup, /concrete|hands-on/i), see: lines(sup, /^\s*visual/i), mat: tm.map(t => t.k).filter(Boolean), tools: { make: tm, see: ts } };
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
    if (sec === 'Question' && L.paper && L.paper.help) return 'full';   // an assessment question with help on (lessons/paper/paper.js)
    return '';
  }
  // K: See it is pointing at the picture on the slide, not drawing it (Tim, 13 Dec)
  function kSee(t) {
    return t.replace(/^Draw (a |an |the )?/i, 'Point to the ')
      .replace(/^Make a drawing of /i, 'Point to ').replace(/^Sketch (a |an |the )?/i, 'Point to the ');
  }
  function get(i, box, own) {   // own: the problem's own card, when the slide holds several problems but one guide note
    if (!ON) return null;
    const m = mode(i); if (!m) return null;
    const b = own || boxes(i)[box || 0]; if (!b || !(b.make.length || b.see.length)) return null;
    const see = GRADE === 'K' ? b.see.map(kSee) : b.see.slice();
    return { mode: m, head: b.head, tp: b.tp || '', make: m === 'quick' ? [] : b.make.slice(), see, mat: b.mat.slice(), tools: b.tools, grade: GRADE };
  }
  function forProblem(el) {          // the slide and box of a problem element on a slide
    const sec = el && el.closest && el.closest('section'); if (!sec) return null;
    const i = slides.indexOf(sec); if (i < 0) return null;
    const cells = [...sec.querySelectorAll('.wcell, .ccell, .ecell, .cell')];
    const c = el.closest('.wcell, .ccell, .ecell, .cell'), k = c ? Math.max(0, cells.indexOf(c)) : 0;
    return get(i, k, c ? null : ownCard(el));
  }
  // a You Do list shows 3 or 4 problems on one slide and its guide note is the first one's: each problem's own note is in guideProblems
  const own = {};
  function ownCard(el) {
    const S = window.AwsajSteps; if (el.tagName !== 'LI' || !S || !S.list) return null;
    const x = S.list().find(y => { const it = S._item(y.q); return it && it.el === el; }), q = x && x.q, g = q && (L.guideProblems || {})[q]; if (!g || !g.html) return null;
    if (!(q in own)) { const d = document.createElement('div'); d.innerHTML = g.html; own[q] = readCard(d); }
    return own[q].make.length || own[q].see.length ? own[q] : null;
  }

  /* ---------------------------------------------------------------- slide layer */
  function stepsItem(sec) {          // the Steps engine's problem on this slide (its first one)
    const S = window.AwsajSteps; if (!S || !S.list) return null;
    try { return S.list().find(x => { const it = S._item ? S._item(x.q) : null; return it && it.el && sec.contains(it.el); }) || null; } catch (e) { return null; }
  }
  function openAt(sec, stage) {
    const S = window.AwsajSteps, it = stepsItem(sec);
    if (S && it) { if (stage === 'know') { S.open(it.q, { stage: 'write' }); if (S._know) S._know(); return; } S.open(it.q, { stage }); return; }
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


  /* ---------------------------------------------------------------- the Steps: Make it and See it before Write it
     probsteps.js calls pre(el) when a problem's Steps open, paintPre(st) for a Make it / See it step and paintWrite(st)
     after each Write it step. st.pre = {lines: [{stage, text}], fold: [Make it lines kept behind the line]}, st.pi = the
     Make it / See it step shown (-1 on Write it). Pictures: the problem's own slide picture for now; each problem type
     gets its own Make it and See it pictures (pic hook) as the types are built. */
  const TAG = { make: ['MAKE IT', 'hands-on'], see: ['SEE IT', 'picture'], write: ['WRITE IT', 'numbers'], know: ['KNOW IT', 'say it'] };
  const tagH = k => `<span class="cpa-tag cpa-t-${k}"><b>${TAG[k][0]}</b><i>${TAG[k][1]}</i></span>`;
  // a mixed review day (LESSON.review): the picture of each written step was made for that problem, so it wins over the type's own
  const rvKeep = el => { const G = window.AwsajGaps, K = (window.LESSON || {}).review && G && G.data && (G.data(el) || {}).keep; return !!K && K.some(k => k && typeof k === 'object'); };
  function pre(el) {
    const c = ON ? forProblem(el) : null; if (!c || c.mode === 'pill' || rvKeep(el) && window.AwsajCPATypes && !window.AwsajCPATypes.forProblem(el, { mode: c.mode, grade: c.grade, card: { tp: c.tp, make: c.make, see: c.see } })) {   // an exit ticket: Write it only. One with its own pictures (first, steps-write) keeps them beside the written steps
      const G = window.AwsajGaps, kp = G && G.data && (G.data(el) || {}).keep;
      if (kp) { const t = window.AwsajCPATypes ? window.AwsajCPATypes.forProblem(el, {}) : null, f = s => x => ({ stage: s, text: x.text, pic: x.pic, fall: x.fall, write: x.write, always: x.always }), see = t ? t.see.map(f('see')) : [];
        if (!see.some(x => x.pic)) see.push({ stage: 'see', text: '', pic: () => '' }); keepList(el, t ? t.make.map(f('make')) : [], see, t && t.type); return { lines: [], fold: [], hold: see, mode: 'pill', type: t && t.type }; }
      if (!(window.AwsajGaps && AwsajGaps.first && AwsajGaps.first(el))) return null; const ty = window.AwsajCPATypes && window.AwsajCPATypes.forProblem(el, {});
      return ty ? { lines: [], fold: [], hold: ty.see.map(x => ({ stage: 'see', text: x.text, pic: x.pic, write: x.write, always: x.always })), mode: 'pill', type: ty.type } : null; }
    // a problem type's own Make it and See it steps and pictures (cpa_types.js), else the card's lines
    const ty = window.AwsajCPATypes ? window.AwsajCPATypes.forProblem(el, { mode: c.mode, grade: c.grade, card: { tp: c.tp, make: c.make, see: c.see } }) : null;
    if (!ty && window.AwsajNewNums && AwsajNewNums.write && (AwsajNewNums.write(el.awsajQ) || {}).keep) { const hold = [{ stage: 'see', text: '', pic: () => '' }]; keepList(el, [], hold, null); return { lines: [], fold: [], hold, mode: 'pill', type: null }; }      // new numbers in the slide: the kit's picture for each step
    const make = (ty ? ty.make : c.make.map(text => ({ text }))).map(x => ({ stage: 'make', text: x.text, pic: x.pic, fall: x.fall })),
      see = (ty ? ty.see : c.see.map(text => ({ text }))).map(x => ({ stage: 'see', text: x.text, pic: x.pic, fall: x.fall, write: x.write, always: x.always }));
    // a problem with a picture for each written step only (an exit ticket of a lesson, asked on an assessment): the written steps with those pictures
    if (ty && !make.length && !see.length) { const hold = [{ stage: 'see', text: '', pic: () => '' }]; keepList(el, make, hold, ty.type); return { lines: [], fold: [], hold, mode: 'pill', type: ty.type }; }
    if (ty) keepList(el, make, see, ty.type);
    // no type, but a picture made for each written step: those pictures (Compare decimals drew 3.04 as two counters, 3 and 4)
    const mine = ty ? [] : ownWrite(el);
    if (c.mode === 'quick') return { lines: see, fold: [], mine, mode: c.mode, type: ty && ty.type };
    if (c.mode === 'line' && !(ty && ty.full)) return { lines: see, fold: make, mine, mode: c.mode, type: ty && ty.type };   // after the first We Do: "Make it if you need to" (a type can ask for full mode: number-line-position K-G3)
    return { lines: make.concat(see), fold: [], mine, mode: c.mode, type: ty && ty.type };
  }
  // a problem of no type with its own picture for each written step: one See it entry that only draws those (keepPic)
  function ownWrite(el) {
    const G = window.AwsajGaps, K = G && G.data && (G.data(el) || {}).keep; if (!K || !K.some(k => k && typeof k === 'object')) return [];
    const x = [{ stage: 'see', text: '', pic: () => '' }]; keepList(el, [], x, null); return x[0].always === 'all' ? x : [];
  }
  // keep (steps-write, 23 Dec): a typed problem whose Write it picture is not what the written step says names the picture of each written step:
  // a See it picture (its place, from 0), a Make it picture ("m0") or its own picture spec; -1 leaves the type's own. A type that draws its written steps itself wins
  const ownAsk = el => { const A = ((window.LESSON || {}).paper || {}).asks, q = el && el.awsajQ; return !!(A && A[q] && A[q].own); };
  function keepList(el, make, see, type) {
    const G = window.AwsajGaps, d = G && G.data ? G.data(el) : null, K = d && d.keep; if (!d) return;
    // the problem's own pictures (type gaps-g4-g5) have none for the written steps, or an assessment question with its own numbers has its own: these win
    const win = K && K.length === (d.steps || []).length && (type === 'gaps-g4-g5' ? !(d.pic && (d.pic.write || d.pic.w)) : rvKeep(el) || ownAsk(el) && K.some(k => k && typeof k === 'object')); if (!win && see.some(x => x.always === 'all')) return;
    const own = k => { const f = G.steps([['', k]])[0].pic; return () => { if (G.card) G.card(el); return f(); }; };
    [[make, d.makePics], [see, d.seePics]].forEach(([L, P]) => { if (P && P.length === L.length) L.forEach((x, i) => { if (P[i] !== -1) x.pic = own(P[i]); }); });   // its own pictures for the Make it / See it steps (one spec per step, -1: the type's own)
    if (!K) return;
    const last = see.filter(x => x.pic).pop(); if (!last) return;
    const P = K.map(k => { try { const x = k === -1 ? null : typeof k === 'number' ? see[k] : typeof k === 'string' ? make[+k.slice(1)] : { pic: own(k) }; return x && (x.pic || x.fall) ? (x.pic || x.fall)() : ''; } catch (e) { console.warn('cpa keep', e); return ''; } });
    const w0 = last.always === 'all' ? last.write : null; last.always = 'all'; last.write = (said, now, o) => (o.all.length === P.length ? P[o.k] : '') || (w0 ? w0(said, now, o) : '');
  }
  function foldBtn(st, show) {
    const box = st.box; box.querySelectorAll('.cpa-fold').forEach(x => x.remove());
    if (!st.pre.fold.length) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'cpa-fold';
    b.innerHTML = '<span aria-hidden="true">›</span> <b>Make it if you need to</b> <small>(tap to open)</small>';
    b.onclick = e => { e.stopPropagation(); st.pre.lines = st.pre.fold.concat(st.pre.lines); st.pre.fold = []; st.pi = 0; paintPre(st, show); };
    const big = box.querySelector('.ps-big'); if (big) big.insertBefore(b, big.firstChild);
  }
  function progH(i, N) { return N > 1 ? `<span>Step ${i + 1} of ${N}</span><span class="ps-bar">${Array.from({ length: N }, (_, j) => `<i class="${j <= i ? 'ps-on' : ''}"></i>`).join('')}</span>` : ''; }
  function cardPicShown(box) {   // the Steps box already shows the slide's picture (multi-part look): no second copy
    const c = box.querySelector('.ps-cardpic'); if (!c || !c.querySelector('svg, img')) return false;
    const r = c.getBoundingClientRect(); return r.width > 60 && r.height > 60;
  }
  // the slide's picture keeps the slide's own zoom: made smaller when it runs past the step's picture side (a cube cut at the bottom)
  function fitOwn(host) {
    const v = host.querySelector('.cpa-pic > .pvis'); if (!v || !v.style.zoom) return;
    const H = host.getBoundingClientRect(), D = [v, ...v.querySelectorAll('svg, img')].map(e => e.getBoundingClientRect()), h = Math.max(...D.map(r => r.bottom)) - Math.min(...D.map(r => r.top));
    if (H.height > 40 && h > H.height) v.style.zoom = v.style.zoom * H.height / h * 0.97;
  }
  // a step's own picture grows its edge round a word that would be cut there ("counterclockwise", a jump's number at the top).
  // Not for gaps-g4-g5: its pictures are cropped on purpose, and a word cut off there belongs to the part left out
  function fitWords(host, type) {
    if (type === 'gaps-g4-g5') return;
    host.querySelectorAll('.cpa-own > svg').forEach(v => {
      const b = v.viewBox && v.viewBox.baseVal, m = v.getScreenCTM(); if (!b || !b.width || !m) return;
      const inv = m.inverse(); let x0 = b.x, y0 = b.y, x1 = b.x + b.width, y1 = b.y + b.height;
      v.querySelectorAll('text').forEach(t => {
        if (!t.textContent.trim() || t.closest('defs, clipPath, mask') || t.ownerSVGElement !== v) return;
        const r = t.getBoundingClientRect(); if (!r.width) return;
        const p = new DOMPoint(r.left, r.top).matrixTransform(inv), q = new DOMPoint(r.right, r.bottom).matrixTransform(inv);
        x0 = Math.min(x0, p.x); y0 = Math.min(y0, p.y); x1 = Math.max(x1, q.x); y1 = Math.max(y1, q.y);
      });
      if (x0 < b.x || y0 < b.y || x1 > b.x + b.width || y1 > b.y + b.height) v.setAttribute('viewBox', [x0, y0, x1 - x0, y1 - y0].map(n => +n.toFixed(1)).join(' '));
    });
  }
  function slidePic(st, old) {   // old: the last step's picture, still in the Steps box, counts too
    // the problem's own picture: its .pvis, else its biggest drawing (never a button's icon); none: no picture
    const sec = st.it.el.closest('section'), big = [...st.it.el.querySelectorAll('svg')].filter(v => !v.closest('button, .pm, .ps-btn, .fbb' + (old ? '' : ', .ps-layer')) && v.getBoundingClientRect().width > 120).sort((x, y) => y.getBoundingClientRect().width - x.getBoundingClientRect().width)[0];
    const src = [...st.it.el.querySelectorAll('.pvis')].find(v => old || !v.closest('.ps-layer')) || (st.it.kind === 'slide' && sec ? sec.querySelector('.pvis') : null) || big;
    if (!src) return '';
    const c = src.cloneNode(true); c.querySelectorAll('.answer, .jbox, .ps-btn').forEach(x => x.remove());
    return `<div class="cpa-pic">${c.outerHTML}</div>`;
  }

  // the stage chips inside the Steps (Ana, 13 Dec: "buttons on the See it screen so you can skip the Make it"): Make it >
  // See it > Write it in the Steps' head, the stage shown now marked; a tap goes to the first step of that stage
  function stageRow(st, show, now) {
    const box = st.box, head = box.querySelector('.ps-head'); if (!head) return;
    let row = head.querySelector('.cpa-stages');
    const has = { make: st.pre.lines.some(x => x.stage === 'make') || st.pre.fold.length > 0, see: st.pre.lines.some(x => x.stage === 'see'), write: true, know: true };
    if (!row) { row = document.createElement('div'); row.className = 'cpa-stages'; row.setAttribute('role', 'group'); row.setAttribute('aria-label', 'Make it, See it, Write it');
      const goal = head.querySelector('.ps-goalbar'); head.insertBefore(row, goal ? goal.nextSibling : head.firstChild);
      row.addEventListener('click', e => { const b = e.target.closest('.cpa-chip'); if (!b) return; e.stopPropagation(); go(st, show, b.dataset.stage); }); }
    row.innerHTML = STAGES.filter(x => has[x.k]).map((x, n) => `${n ? '<i class="cpa-sep" aria-hidden="true">›</i>' : ''}<button type="button" class="cpa-chip cpa-${x.k}${x.k === now ? ' cpa-now' : ''}" data-stage="${x.k}" aria-pressed="${x.k === now}"><b>${x.letter}</b>${esc(x.label)}</button>`).join('');
  }
  function go(st, show, stage) {
    if (stage === 'write') { st.pi = -1; st.kn = false; show(st, 0, true); return; }
    if (stage === 'know') { const S = window.AwsajSteps; if (S && S._know) S._know(); else { st.pi = -1; st.kn = true; paintKnow(st, show); } return; }
    st.kn = false;
    if (stage === 'make' && st.pre.fold.length) { st.pre.lines = st.pre.fold.concat(st.pre.lines); st.pre.fold = []; }
    const f = st.pre.lines.findIndex(x => x.stage === stage); if (f < 0) return;
    st.pi = f; st.first = true; const S = window.AwsajSteps; if (S && S._showPre) S._showPre(); else paintPre(st, show);
  }
  // the Read step outlines the problem line, the Circle step rings its numbers there (no second copy of the story)
  function markQ(box, text) {
    const q = box.querySelector('.ps-q .ps-qt'); if (!q) return;
    q.classList.remove('cpa-readq'); q.querySelectorAll('.cpa-ring').forEach(e => { if (e.dataset.cr) { const p = e.parentNode; e.replaceWith(...e.childNodes); p.normalize(); } else e.classList.remove('cpa-ring'); });
    if (!text) return;
    if (/^Read (it|the (story|problem)) (two|2) times/.test(text)) { q.classList.add('cpa-readq'); return; }
    const m = /^Circle ([^.]*?\d.*?)\.?$/.exec(text.replace(/\u00a0/g, ' ')); if (!m || /[a-z]{3,} [a-z]/i.test(m[1].replace(/ and /g, ' ').replace(/full ten frame/, ''))) return;
    const want = m[1].match(/[−-]?\d[\d,]*(?:\.\d+)?(?: \d+\/\d+|\/\d+)?/g).map(x => x.replace(/,$/, '')), flat = e => e.textContent.replace(/\s+/g, ' ').trim().replace(/\u2044/g, '/'), used = new Set();
    const wrap = els => { const h = document.createElement('span'); h.className = 'cpa-ring'; h.dataset.cr = '1'; els[0].before(h); h.append(...els); };
    for (const w of want) {
      const fr = /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(w), ng = /^[−-](\d+)$/.exec(w);
      if (fr) { const f = [...q.querySelectorAll('.ps-fr')].find(e => !e.closest('.ps-abox, .cpa-ring') && flat(e.querySelector('.ps-fn') || e) === fr[2] && flat(e.querySelector('.ps-fd') || e) === fr[3]);   // 2 2/5: one ring round the whole and the fraction
        if (f) { const v = f.previousElementSibling, sp = f.previousSibling; wrap(fr[1] && v && flat(v) === fr[1] ? sp === v ? [v, f] : [v, sp, f] : [f]); continue; } }
      if (ng) { const g = [...q.querySelectorAll('.ps-r-given')].find(e => !e.closest('.ps-abox, .cpa-ring') && flat(e) === ng[1] && e.previousSibling && e.previousSibling.nodeType === 3 && /[−-]$/.test(e.previousSibling.data));   // the minus sign is outside the bold number
        if (g) { const t = g.previousSibling; wrap([t.splitText(t.data.length - 1), g]); continue; } }
      const g = [...q.querySelectorAll('.ps-r-given, .frac, .ps-fr')].find(e => !used.has(e) && !e.closest('.ps-abox') && flat(e) === w); if (g) { g.classList.add('cpa-ring'); used.add(g); continue; }
      const W = document.createTreeWalker(q, NodeFilter.SHOW_TEXT); let n;
      while ((n = W.nextNode())) { if (n.parentElement.closest('.ps-abox, .cpa-ring')) continue; const h = new RegExp('(^|[^\\d.,/\\u2044])(' + w.replace(/[.+]/g, '\\$&').replace('/', '[/\\u2044]') + ')(?![\\d/\\u2044]|[.,]\\d)').exec(n.data); if (!h) continue;
        const at = h.index + h[1].length, mid = n.splitText(at); mid.splitText(h[2].length); const s = document.createElement('span'); s.className = 'cpa-ring'; s.dataset.cr = '1'; mid.replaceWith(s); s.append(mid); break; }
    }
  }
  // the Next button always inside the Steps: on a small slide a long step first lets go of its spare room, then of the done lines, then its words get smaller
  function fitNext(box) {
    const big = box.querySelector('.ps-big'), note = big && big.querySelector('.ps-note'), nx = [...box.querySelectorAll('.ps-next')].find(b => b.offsetWidth); if (!note || !nx) return;
    const old = [...box.querySelectorAll('.ps-prev li')]; big.style.minHeight = ''; note.style.fontSize = ''; let n = 0;
    (function step() {
      if (!note.isConnected || !box.classList.contains('cpa-on') || box.classList.contains('ps-all') || n++ > 12 || nx.getBoundingClientRect().bottom <= box.getBoundingClientRect().bottom - 6) return;
      if (!big.style.minHeight) big.style.minHeight = '0'; else if (old.length) old.shift().hidden = true; else note.style.fontSize = (parseFloat(getComputedStyle(note).fontSize) * .92) + 'px';
      requestAnimationFrame(step); })();
  }
  function paintPre(st, show) {
    const box = st.box, L2 = st.pre.lines, i = st.pi, x = L2[i], N = L2.length + st.data.plan.M + 1;   // + 1: Know it
    if (!box.classList.contains('ps-new')) { st.pi = -1; show(st, 0); return; }   // the old look has no room for it: Write it only
    box.classList.remove('ps-all', 'ps-atend'); box.classList.add('cpa-on'); box.dataset.stage = x.stage; box.classList.toggle('cpa-gaps', st.pre.type === 'gaps-g4-g5');
    // ask first: a step that works something out shows ? until the next tap (askOf in probsteps.js)
    const SS = window.AwsajSteps || {}, wasAsk = !!st.ask; let ask = st.ask = st.first && SS._ask && st.pre.type !== 'gaps-g4-g5' ? SS._ask(x.text, { pre: true, said: L2.slice(0, i).map(y => y.text).join(' '), prompt: st.data.src.prompt, ans: txt(String(st.data.src.answer || '')), from: st.first === true ? 0 : st.first }) : null; st.first = false;
    let pic = ''; const like = !x.pic && /\bdo the same\b/i.test(x.text) ? L2.slice(0, i).filter(y => y.pic && y.stage === x.stage).pop() : null;   // "Do the same for ..." with no picture of its own: the one to copy stays
    if (like) try { pic = `<div class="cpa-pic cpa-own">${like.pic()}</div>`; } catch (e) { /* no picture */ }
    try { if (x.pic) pic = `<div class="cpa-pic cpa-own">${x.pic()}</div>`; } catch (e) { console.warn('cpa pic', e); }
    // a step with no picture after steps that had one: what its words name, else the picture of the step before stays (the small question picture came back and the work was gone)
    if (!pic && !x.pic) { const kept = L2.slice(0, i).filter(y => y.pic && y.stage === x.stage).pop(); if (kept) try { const h = (x.fall && x.fall()) || kept.pic(); if (h) pic = `<div class="cpa-pic cpa-own">${h}</div>`; } catch (e) { /* the slide's picture */ } }
    box.classList.toggle('cpa-ownpic', !!pic);   // the step has its own picture: the slide's picture steps aside until Write it (it sat under the step card, and did not show what the words say)
    const card = !pic && cardPicShown(box);   // multi-part look: the card's picture stays when the step has none of its own
    pic = card ? '' : pic || slidePic(st) || (x.fall && x.fall() ? `<div class="cpa-pic cpa-own">${x.fall()}</div>` : '') || (i && L2[i - 1].stage === x.stage ? slidePic(st, true) : '');   // no card picture: the one its words name (cpa_types.js fillGaps), last the picture of the step before
    markQ(box, x.stage === 'see' ? x.text : '');
    const host = box.querySelector('.ps-parts'), Mo = window.AwsajMotion, fwd = st.moAt == null || i > st.moAt || i === 0 || (wasAsk && i === st.moAt), was = Mo && fwd ? Mo.shot(host) : null, fresh = !(wasAsk && i === st.moAt) && (i === 0 || L2[i - 1].stage !== x.stage);   // tk/motion.js
    if (Mo && !fwd && host._mo) host._mo.stop();
    host.innerHTML = pic; fitOwn(host); fitWords(host, st.pre.type);
    const before = fresh ? [] : st.picTx; if (ask) try { if (!SS._askMask(host, ask, before) && ask.only) ask = st.ask = null; } catch (e) { /* the picture stays as drawn */ }
    if (!ask && SS._picTexts) st.picTx = SS._picTexts(host);
    box.classList.toggle('cpa-nopic', !pic && !card);   // no picture: the step takes the whole width (no empty half)
    const big = box.querySelector('.ps-big');
    big.innerHTML = `<div class="ps-note ps-now cpa-${x.stage}"><span class="ps-n">${i + 1}</span><span class="ps-w">${tagH(x.stage)} ${frs(esc((ask ? ask.text : x.text).replace(/\u00a0(?=\d{1,3},\d{3})|(?<=,\d{3})\u00a0/g, ' ')))}</span></div>`;   // long numbers may wrap: "from 420,000 to 430,000" ran out of the card
    const prev = box.querySelector('.ps-prev'), from = Math.max(0, i - 3);
    if (prev) prev.innerHTML = L2.slice(from, i).map((y, j) => `<li><span class="ps-pn">${from + j + 1}</span> ${frs(esc(y.text))}</li>`).join('');
    const prog = box.querySelector('.ps-prog'); if (prog) prog.innerHTML = progH(i, N);
    const dots = box.querySelector('.ps-dots'); if (dots) dots.innerHTML = Array.from({ length: N }, (_, j) => `<i class="${j === i ? 'ps-on' : ''}"></i>`).join('');
    box.querySelectorAll('.ps-back').forEach(b => { b.disabled = i === 0; });
    box.querySelectorAll('.ps-next').forEach(b => { b.disabled = false; });
    const nt = box.querySelector('.ps-stepnav .ps-nt'); if (nt) nt.textContent = 'Next step';
    const of = box.querySelector('.ps-of'); if (of) of.textContent = `Step ${i + 1} of ${N}`;
    const say = box.querySelector('.ps-say'); if (say) say.hidden = true;
    const ab = box.querySelector('.ps-allbtn'); if (ab) ab.hidden = true;   // All steps comes after the answer (Write it)
    box.dataset.step = String(i + 1);
    foldBtn(st, show); stageRow(st, show, x.stage);
    // the picture moves from the step before to this one (tk/motion.js): going forward only
    const nav = box.querySelector('.ps-stepnav'), ag = nav && nav.querySelector('.mo-again'); if (ag) ag.hidden = true;
    fitNext(box); requestAnimationFrame(() => { if (st.pi === i && host.isConnected) fitOwn(host); }); st.moAt = i; st.moWas = 'pre';
    if (Mo && fwd) requestAnimationFrame(() => { if (st.pi === i && host.isConnected && !card) st.mo = Mo.play(host, was, { text: ask ? ask.text.replace(/\?.*$/, '') : x.text, fresh, still: !x.pic, again: nav }); });
    window.dispatchEvent(new CustomEvent('probsteps:step', { detail: { problem: st.it.q, part: 1, step: i + 1, total: N, stage: x.stage, at: i + 1, of: N, stAt: i - L2.findIndex(y => y.stage === x.stage) + 1, stOf: L2.filter(y => y.stage === x.stage).length, text: x.text, ask: ask ? ask.text : '', guide: {} } }));
  }
  // the picture never runs a step behind the words (25 Dec): the step says "43 + 37 = 80", its picture still has a ? there and the next one
  // has the 80: the next one is shown now. Only when it is the same picture further on, and never when it also gives away what a later step works out.
  const plainNum = t => String(t).replace(/[\u00a0\u202f]/g, ' ').replace(/\u2044/g, '/').replace(/(\d),(?=\d{3})/g, '$1'), numsIn = t => plainNum(t).match(/\d+(?:[.\/]\d+)?|\?/g) || [];
  const sumsIn = t => [...plainNum(t).matchAll(/=\s*(?:QR\s*)?[−-]?(\d+(?:[.\/]\d+)?)/g)].map(m => m[1]), picNums = (d, h) => { d.innerHTML = h; return numsIn([...d.querySelectorAll('text')].map(t => t.textContent).join(' | ') || d.textContent); };
  function caughtUp(h, own, steps, k, answer) {
    const n = sumsIn(steps[k]).pop(); if (!n) return h; const d = document.createElement('div'), A = picNums(d, h); if (!A.includes('?') || A.includes(n)) return h;
    let h2 = ''; try { h2 = own.write(steps.slice(0, k + 2).join(' '), steps[k + 1], { k: k + 1, last: k + 1 === steps.length - 1, all: steps }); } catch (e) { return h; } if (!h2) return h;
    // the next picture asks something new with a name ("ones: ?"): this step's number would land there ("ones: 70"), so this step keeps its own
    const named = x => { d.innerHTML = x; return [...d.querySelectorAll('text')].map(t => t.textContent.trim()).filter(t => /[a-z]:?\s*\?$/i.test(t)); }, was = named(h); if (named(h2).some(t => !was.includes(t))) return h;
    const B = picNums(d, h2), of = (L, x) => L.filter(y => y === x).length, said = numsIn(steps.slice(0, k + 1).join(' ')), known = A.filter(x => x !== '?'); if (!B.includes(n) || known.filter(x => B.includes(x)).length < known.length * .75) return h;
    const later = steps.slice(k + 1).flatMap(sumsIn).flatMap(x => [x, ...x.split('/')]).concat(numsIn(answer)); return later.some(x => x !== '?' && x !== n && !said.includes(x) && of(B, x) > of(A, x)) ? h : h2;
  }
  // Write it with no picture of its own (a choice list, a Warm-up box): the type's last See it picture stays, so the numbers are
  // written beside the model and not beside an empty half; on the last step its gold ? turns into the answer
  function keepPic(st) {
    const k = st.ask && st.k && (st.ask.own || st.k === st.data.plan.M - 1) ? st.k - 1 : st.k;   // the last step asks over the picture of the step before
    const host = st.box.querySelector('.ps-parts'), own = st.pre.lines.concat(st.pre.keep || [], st.pre.fold, st.pre.hold || [], st.pre.mine || []).filter(x => x.pic && x.stage === 'see').pop(); if (!host || !own || host.querySelector('.ps-frac-top')) return;   // fraction × whole number: its pieces go on fraction bars (probsteps.js drawFrac)
    const all = own.always === 'all';   // 'all': the type draws every written step itself, so the slide's own picture (a table to fill in) steps aside as in See it
    if (!all && cardPicShown(st.box)) return;
    // own.always: the type's picture follows the written steps (counters with their counts), so it takes the place of the card's still one
    if (!all && !(own.always && ((st.data || {}).model || {}).kind !== 'b10') && (host.querySelector('svg, img, table') || host.textContent.trim())) return;
    const said = own.write ? ((st.data.src || {}).steps || []).slice(0, k + 1).map(s => s.text || '').join(' ') : '';
    let h = ''; try { h = own.write ? own.write(said, String((((st.data.src || {}).steps || [])[k] || {}).text || ''), { k, last: k === st.data.plan.M - 1, all: ((st.data.src || {}).steps || []).map(s => String(s.text || '')) }) : own.pic(); } catch (e) { return; } if (!h) return;
    if (all && own.write && !st.ask && k < st.data.plan.M - 1) h = caughtUp(h, own, ((st.data.src || {}).steps || []).map(s => String(s.text || '')), k, String((st.data.src || {}).answer || ''));
    if (all) st.box.classList.add('cpa-ownpic');
    host.innerHTML = `<div class="cpa-pic cpa-own">${h}</div>`; fitWords(host, st.pre.type);
    const at = txt(String((st.data.src || {}).answer || '')).replace(/^Answer:\s*/, '').replace(/^[a-d]\)\s*/, ''), a = /^(?:[\d\s+−-]+=\s*)?(\d[\d,]*)(?![\d\/.]*\d)(?!\s*[+−×÷])/.exec(at), last = k === st.data.plan.M - 1, qs = [...host.querySelectorAll('svg text')].filter(t => t.textContent.trim() === '?');   // "18", "b) 19", "4 + 2 = 6", "16 (7 + 3 = 10 ...)"
    const one = st.pre.type !== 'gaps-g4-g5' || (at.match(/\d[\d,.\/]*/g) || []).length === 1;   // its ? is one place of the picture: filled only when the answer is one number
    if (a && one && qs.length === 1 && last && !fillOf(st) && !window.AWSAJ_FILL_OFF) putQ(qs[0], a[1]);
  }
  // a longer answer ("3,500,000", "2x + 3") in the small dashed box: the box grows to both sides as far as nothing else stands there, before the writing gets small
  function roomQ(q) {
    if (q.getAttribute('transform')) return; const b = q.getBBox(), cx = b.x + b.width / 2, cy = b.y + b.height / 2, P = q.parentNode, D = [...P.querySelectorAll(':scope > rect[stroke-dasharray]')].map(e => ({ e, r: e.getBBox() })).filter(o => o.r.width < 200 && cx > o.r.x && cx < o.r.x + o.r.width && cy > o.r.y && cy < o.r.y + o.r.height).sort((x, y) => x.r.width - y.r.width)[0];
    if (!D || b.width * .85 <= D.r.width - 8) return; const R = D.r, mid = R.x + R.width / 2, w = b.width + 10, root = q.ownerSVGElement.viewBox.baseVal;
    let lo = root && root.width ? root.x + 2 : -1e9, hi = root && root.width ? root.x + root.width - 2 : 1e9;
    [...P.querySelectorAll(':scope > text, :scope > rect')].forEach(e => { if (e === q || e === D.e) return; const o = e.getBBox(); if (!o.width || o.y > R.y + R.height || o.y + o.height < R.y) return;
      if (e.tagName === 'rect' && o.x <= R.x + 1 && o.x + o.width >= R.x + R.width - 1) { lo = Math.max(lo, o.x + 3); hi = Math.min(hi, o.x + o.width - 3); return; }   // the cell it stands in
      if (o.x + o.width / 2 < mid) lo = Math.max(lo, o.x + o.width + 4); else hi = Math.min(hi, o.x - 4); });
    const half = Math.min(w / 2, mid - lo, hi - mid); if (half * 2 <= R.width) return; D.e.setAttribute('x', mid - half); D.e.setAttribute('width', half * 2);
  }
  function putQ(q, v) { q.textContent = v; q.setAttribute('fill', '#1565C0'); q.setAttribute('font-weight', '800'); try { roomQ(q); window.AwsajSteps._fitQ(q); } catch (e) { /* as it is */ } }
  // on the last step the picture is finished too: a ? inside a whole number sentence gets its number, in blue (every other place is written by hand: <q>.fill)
  function fillAll(host, said, mid) {
    const S = txt(said).replace(/-/g, '−'), sq = S.replace(/([,;.])\s+/g, '$1;').replace(/\s+/g, ''), box = e => { const r = e.getBoundingClientRect(); return { e, s: e.textContent.trim(), x: r.left + r.width / 2, y: r.top + r.height / 2, l: r.left, r: r.right, w: r.width, h: r.height }; };
    if (/\bfalse\b|\bnot (?:true|right|equal|correct)\b|\bmistake\b/i.test(S)) return 0;   // a sum that is wrong is never finished
    const NUM = '\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?', fmt = v => { const p = String(v).split('.'); return p[0].replace(/\B(?=(\d{3})+$)/g, p[0].length > 3 ? ',' : '') + (p[1] ? '.' + p[1] : ''); };
    const all = () => [...host.querySelectorAll('svg text')].filter(e => e.textContent.trim() && e.getBoundingClientRect().width).map(box), esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    let n = 0; const put = (o, v, how) => { putQ(o.e, v); n++; };
    const rowOf = (T, q) => T.filter(t => Math.abs(t.y - q.y) < Math.max(7, q.h * .45)).sort((a, b) => a.x - b.x);
    const runOf = (row, q, gap) => { let i = row.indexOf(q), a = i, b = i; while (a > 0 && row[a].l - row[a - 1].r < gap) a--; while (b < row.length - 1 && row[b + 1].l - row[b].r < gap) b++; return row.slice(a, b + 1); };
    const calc = s => { if (!/^[\d,.+−×÷]+$/.test(s)) return NaN; const t = s.replace(/,/g, '').match(/\d+(?:\.\d+)?|[+−×÷]/g) || []; if (t.length % 2 === 0) return NaN; const v = [+t[0]], o = []; for (let i = 1; i < t.length; i += 2) { const b = +t[i + 1]; if (isNaN(b)) return NaN; if (t[i] === '×') v.push(v.pop() * b); else if (t[i] === '÷') v.push(v.pop() / b); else { o.push(t[i]); v.push(b); } } return v.slice(1).reduce((p, b, i) => o[i] === '+' ? p + b : p - b, v[0]); };
    const neat = v => isFinite(v) && v >= 0 && Math.abs(v * 1000 - Math.round(v * 1000)) < 1e-6 ? String(Math.round(v * 1000) / 1000) : '';
    const solve = eq => { if ((eq.match(/=/g) || []).length !== 1) return '';
      const m = new RegExp('(?<![\\d.,/⁄×÷+−])' + eq.split('¿').map(esc).join('(' + NUM + ')') + '(?!\\d|[.,]\\d|[/⁄×÷+−])').exec(sq); if (m) return m[1]; if (mid) return '';
      const [L, R] = eq.split('='), side = L.includes('¿') ? L : R, o = calc(L.includes('¿') ? R : L); if (isNaN(o)) return ''; let v = NaN, k;
      if (side === '¿') v = o; else if ((k = /^¿([+−×÷])([\d,.]+)$/.exec(side))) { const b = calc(k[2]); v = { '+': o - b, '−': o + b, '×': o / b, '÷': o * b }[k[1]]; } else if ((k = /^([\d,.]+)([+−×÷])¿$/.exec(side))) { const a = calc(k[1]); v = { '+': o - a, '−': a - o, '×': o / a, '÷': a / o }[k[2]]; }
      const z = neat(v); return z ? fmt(z) : ''; };
    const step = f => { const T = all(); T.filter(t => t.s === '?').forEach(q => { if (q.e.textContent.trim() === '?') f(q, rowOf(all(), q), T); }); };
    // 1 a number sentence: as the last step says it, else worked out ("2 × 4 = ?")
    // a ? that is the top or the bottom of a fraction ("1/3 = ?/6"): the sentence is read with its fractions whole and worked out as
    // fractions. The top numbers alone ("1 = ?") are never a sum. Filled only when the step says that number too
    const BAR = [...host.querySelectorAll('svg line, svg rect, svg path')].map(e => e.getBoundingClientRect()).filter(r => r.width > 6 && r.height < 6);
    const barOf = o => BAR.find(r => r.left <= o.x + 1 && r.right >= o.x - 1 && r.width < Math.max(o.w, o.h) * 3.2 && Math.abs(r.top + r.height / 2 - o.y) < o.h * 1.35);
    const inFrac = me => {     // null: not in a fraction; '': in one, and it stays; else the number
      const T = all(), pair = o => { const L = barOf(o); if (!L) return null; const y = L.top + L.height / 2, p = T.filter(t => t.e !== o.e && t.x > L.left - 2 && t.x < L.right + 2 && (t.y - y) * (o.y - y) < 0 && Math.abs(t.y - y) < o.h * 1.35).sort((a, b) => Math.abs(a.y - y) - Math.abs(b.y - y))[0]; return p ? { n: o.y < y ? o : p, d: o.y < y ? p : o, y, l: L.left, r: L.right } : null; };
      const F0 = pair(me); if (!F0) return null; const seen = new Set(), G = [];
      T.filter(t => Math.abs(t.y - F0.y) < me.h * 1.5).sort((a, b) => a.x - b.x).forEach(t => { if (seen.has(t.e)) return; const p = /^[\d?]+$/.test(t.s) && pair(t); if (p && Math.abs(p.y - F0.y) < 4) { seen.add(p.n.e); seen.add(p.d.e); G.push({ f: 1, n: p.n.s, d: p.d.s, l: Math.min(p.l, p.n.l, p.d.l), r: Math.max(p.r, p.n.r, p.d.r), me: p.n.e === me.e || p.d.e === me.e }); } else if (Math.abs(t.y - F0.y) < me.h * .7) { seen.add(t.e); G.push({ s: t.s.replace(/-/g, '−'), l: t.l, r: t.r }); } });
      let a = G.findIndex(g => g.me), b = a; if (a < 0) return ''; while (a > 0 && G[a].l - G[a - 1].r < me.h * 2.6) a--; while (b < G.length - 1 && G[b + 1].l - G[b].r < me.h * 2.6) b++;
      const R = G.slice(a, b + 1), k = R.findIndex(g => g.s === '='); if (k < 1 || R.filter(g => g.s === '=').length !== 1) return '';
      const sides = [R.slice(0, k), R.slice(k + 1)], Z = sides.find(z => z.some(g => g.me)), O = sides.find(z => z !== Z);
      const val = z => { let N = 0, D = 1, sg = 1, need = true; for (let i = 0; i < z.length; i++) { const g = z[i]; if (/^[+−]$/.test(g.s || '')) { if (need) return null; sg = g.s === '+' ? 1 : -1; need = true; continue; } const n = g.f ? +g.n : +String(g.s).replace(/,/g, ''), d = g.f ? +g.d : 1; if (!Number.isInteger(n) || !(d > 0) || (!need && !(g.f && !z[i - 1].f && /^\d/.test(z[i - 1].s || '')))) return null; N = N * d + sg * n * D; D *= d; need = false; } return need ? null : [N, D]; };
      const o = val(O), m = Z.find(g => g.me), i = Z.indexOf(m), top = m.n === '?', p = +(top ? m.d : m.n); if (!o || !Number.isInteger(p) || (m.n === '?' && m.d === '?')) return '';
      const rest = Z.filter(g => !g.me); let N = o[0], D = o[1]; if (rest.length) { const w = i && /^\d+$/.test(Z[i - 1].s || '') && !Z[i - 1].f, sg = !i || w ? '+' : Z[i - 1].s, z = val(Z.map(g => g.me ? { f: 1, n: '0', d: '1' } : g)); if (!z || sg !== '+') return ''; N = N * z[1] - z[0] * D; D *= z[1]; }
      const v = top ? N * p / D : p * D / N; return Number.isInteger(v) && v > 0 && new RegExp('(?<!\\d)' + v + '(?!\\d)').test(S) ? String(v) : '';
    };
    step((q, row0) => { const row = row0.map(o => o.e === q.e ? Object.assign(o, { q: 1 }) : o), me = row.find(o => o.q); if (!me) return; { const F = inFrac(me); if (F !== null) { if (F) put(q, F, 'fraction'); return; } } const run = runOf(row, me, me.h * 2.6); if (run.some(o => o.h < me.h * .72)) return; let s = run.map(o => o.q ? '¿' : o.s).join('').replace(/\s+/g, '').replace(/-/g, '−');
      const eq = s.split(/[;:]/).find(x => x.includes('¿')); if (!eq || !/=/.test(eq) || (eq.match(/=/g) || []).length !== 1 || /\?/.test(eq) || !/\d/.test(eq)) return;
      const v = solve(eq); if (v) put(q, v, 'sum'); });
    // the whole sentence is one piece of text ("9 − 2 = ?")
    if (!/\?/.test(sq)) all().filter(o => o.s.length > 1 && (o.s.match(/\?/g) || []).length === 1 && /=/.test(o.s) && /\d/.test(o.s)).forEach(o => { const e = o.s.replace(/\s+/g, '').replace(/-/g, '−'), v = solve(e.replace('?', '¿')); if (v) { const s = o.e.textContent.replace('?', v); o.e.textContent = s; o.e.setAttribute('fill', '#1565C0'); n++; } });
    // several ? in one sentence: "? + ? = 70", "? < ? < ?"
    step((q, row) => { const me = row.find(o => o.e === q.e), run = me ? runOf(row, me, me.h * 2.6) : [], Q = run.filter(o => o.s === '?'), s = run.map(o => o.s === '?' ? '¿' : o.s).join('').replace(/\s+/g, '').replace(/-/g, '−'); if (Q.length < 2 || !/[=<>]/.test(s) || !/¿[+−×÷=<>]/.test(s)) return;
      const M = [...sq.matchAll(new RegExp('(?<![\\d.,/⁄×÷+−])' + s.split('¿').map(esc).join('((?:' + NUM + ')(?:[a-z]{1,2}(?![a-z]))?)') + '(?!\\d|[.,]\\d|[/⁄×÷+−])', 'g'))]; if (M.length === 1) Q.forEach((o, i) => put(o, M[0][i + 1].replace(/(\d)([a-z])/, '$1 $2'), 'many')); });
    if (mid) return n;   // a step on the way: only the sum it says itself
    // 2 a sign between two things: "QR 3 ? QR 5"
    step((q, row) => { const i = row.findIndex(o => o.e === q.e), a = row[i - 1], b = row[i + 1]; if (!a || !b || a.s === '?' || b.s === '?') return; const m = new RegExp(esc(a.s.replace(/\s+/g, '')) + '([<>=])' + esc(b.s.replace(/\s+/g, ''))).exec(S.replace(/\s+/g, '')); if (m) put(q, m[1], 'sign'); });
    return n;
  }
  // "So circle No.": on the last step the choice the words name gets a blue ring in the picture too (only when it is there once, in a box of its own beside another choice)
  function ringPick(host, said) {
    const S = txt(said), m = /\bcircle (?:the )?(.+?)\.?(?=[.:;] |, (?:because|so|not|then|which|as)\b|\.?$)/i.exec(S) || /\banswer is (yes|no|true|false)\b/i.exec(S); if (!m) return;
    const nrm = s => s.replace(/\s+/g, ' ').trim().toLowerCase(), T = [...host.querySelectorAll('svg text')].filter(e => e.getBoundingClientRect().width), boxes = [...host.querySelectorAll('svg rect')].map(e => ({ e, r: e.getBoundingClientRect() })).filter(o => o.r.width > 16 && o.r.height > 16);
    const boxOf = e => { const r = e.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2; return boxes.filter(o => o.r.left <= x && o.r.right >= x && o.r.top <= y && o.r.bottom >= y && T.filter(t => { const q = t.getBoundingClientRect(), a = q.left + q.width / 2, b = q.top + q.height / 2; return a > o.r.left && a < o.r.right && b > o.r.top && b < o.r.bottom; }).length === 1).sort((a, b) => a.r.width - b.r.width)[0]; };
    const C = T.map(e => ({ s: nrm(e.textContent), b: boxOf(e) })).filter(o => o.b && !/\?/.test(o.s)), alike = o => C.some(p => p !== o && Math.abs(p.b.r.height - o.b.r.height) < 3 && (Math.abs(p.b.r.top - o.b.r.top) < 3 || Math.abs(p.b.r.left - o.b.r.left) < 3) && p.b.e.getAttribute('stroke') === o.b.e.getAttribute('stroke'));
    const pick = w => { const L = C.filter(o => o.s.replace(/\.$/, '') === w || (/^[a-f]\)$/.test(w) && o.s.startsWith(w))); return L.length === 1 && alike(L[0]) ? L[0].b.e : null; };
    const all = nrm(m[1]).replace(/^answer /, ''), one = pick(all), E = one ? [one] : /, | and /.test(all) ? all.split(/, and |, | and /).map(pick) : []; if (!E.length || E.some(e => !e)) return;   // "circle A, B and C": all of them or none
    const ringed = e => { const r = e.getBoundingClientRect(); return [...host.querySelectorAll('svg rect, svg ellipse, svg circle, svg path')].some(o => { if (o === e || o.getAttribute('fill') !== 'none' || !o.getAttribute('stroke')) return false; const q = o.getBoundingClientRect(); return q.left <= r.left + 1 && q.right >= r.right - 1 && q.top <= r.top + 1 && q.bottom >= r.bottom - 1 && q.width < r.width + 40 && q.height < r.height + 40; }); };
    E.filter(e => !ringed(e)).forEach(e => { const g = e.cloneNode(false), v = a => +e.getAttribute(a) || 0; g.removeAttribute('class'); [['x', v('x') - 3], ['y', v('y') - 3], ['width', v('width') + 6], ['height', v('height') + 6], ['rx', Math.max(8, v('rx') + 3)], ['fill', 'none'], ['stroke', '#1565C0'], ['stroke-width', 5], ['data-ring', 1]].forEach(a => g.setAttribute(...a)); g.removeAttribute('stroke-dasharray'); e.after(g); });
  }
  // the empty answer boxes of a picture (white, rounded, a dark line round them, nothing in them), in drawing order
  function blankBoxes(host) {
    const mid = e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, C = [...host.querySelectorAll('svg text, svg path, svg circle, svg line, svg image, svg polygon, svg polyline, svg ellipse, svg use')].filter(e => e.tagName !== 'text' || e.textContent.trim()).map(mid);
    return [...host.querySelectorAll('svg rect')].filter(e => { const q = e.getBoundingClientRect(), f = (e.getAttribute('fill') || '').toLowerCase(), s = e.getAttribute('stroke'), k = e.viewportElement.getBoundingClientRect().width / ((e.viewportElement.viewBox.baseVal || {}).width || 1e9), w = +e.getAttribute('width'), h = +e.getAttribute('height');
      if (!(+e.getAttribute('rx') > 0) || !k || w < 18 || h < 18 || w > 260 || h > 130 || !/^(#fff|#ffffff|white|none|#fff[0-9a-f]{3})$/.test(f) || !s || s === 'none' || e.hasAttribute('data-ring')) return false;
      return !C.some(c => c[0] > q.left && c[0] < q.right && c[1] > q.top && c[1] < q.bottom) && ![...host.querySelectorAll('svg rect')].some(o => { if (o === e) return false; const c = mid(o), r = o.getBoundingClientRect(); return c[0] > q.left && c[0] < q.right && c[1] > q.top && c[1] < q.bottom && r.width < q.width; }); });
  }
  function putBox(e, v) {
    const n = a => +e.getAttribute(a) || 0, w = n('width'), h = n('height'), t = document.createElementNS('http://www.w3.org/2000/svg', 'text'); t.textContent = v;
    const fs = Math.min(h * .62, 44, (w - 8) / Math.max(1, v.length * .56)); [['x', n('x') + w / 2], ['y', n('y') + h / 2 + fs * .35], ['text-anchor', 'middle'], ['font-size', fs.toFixed(1)], ['font-weight', 800], ['fill', '#1565C0']].forEach(a => t.setAttribute(...a)); if (e.getAttribute('transform')) t.setAttribute('transform', e.getAttribute('transform')); e.after(t);
  }
  const lastOf = st => { const G = window.AwsajGaps; return G && G.data ? G.data((st.data.it || {}).el) || {} : {}; }, fillOf = st => lastOf(st).fill || null;   // <q>.fill: what goes in each ? of the last picture, in order (null: that ? stays; "=...": the whole text)
  const qMarks = host => [...host.querySelectorAll('svg text')].filter(e => /\?/.test(e.textContent)), putAll = (Q, V) => Q.forEach((e, i) => { const v = V[i], s = e.textContent.trim(); if (v != null) putQ(e, v[0] === '=' && v.length > 1 ? v.slice(1) : s === '?' ? v : s.replace('?', v)); });
  function fillLast(st) {   // on the last step, once the answer shows
    const k = st.k, host = st.box.querySelector('.ps-parts'), src = st.data.src || {}; if (!host || st.ask || window.AWSAJ_FILL_OFF) return;
    const said = String(((src.steps || [])[k] || {}).text || '');
    if (k !== st.data.plan.M - 1) { const m = (lastOf(st).mid || {})[k + 1], Q = m ? qMarks(host) : []; if (m && Q.length === m.length) putAll(Q, m); else try { fillAll(host, said, true); } catch (e) { console.warn('cpa fill', e); } return; }   // <q>.mid: { written step (from 1): what goes in each ? }
    try { ringPick(host, said); } catch (e) { console.warn('cpa ring', e); }
    const bx = lastOf(st).box; if (bx) try { const B = blankBoxes(host); if (B.length === bx.length) B.forEach((e, i) => { if (bx[i] != null && bx[i] !== '') putBox(e, bx[i]); }); else console.warn('cpa box', B.length, bx.length); } catch (e) { console.warn('cpa box', e); }   // <q>.box: what goes in each empty answer box of the last picture
    const own = fillOf(st), Q = own ? qMarks(host) : [];
    if (own && Q.length === own.length) { putAll(Q, own); return; }
    try { fillAll(host, said); } catch (e) { console.warn('cpa fill', e); }
    try { fillOne(host, st); } catch (e) { console.warn('cpa fill', e); }
  }
  // one or two ? left (a part-whole circle, the total of a tally chart drawn twice) and one number as the answer: that number goes in. Assessments only: every one was looked at
  function fillOne(host, st) {
    if (!((window.LESSON || {}).paper || {}).help) return; const Q = [...host.querySelectorAll('svg text')].filter(e => e.textContent.trim() === '?'), all = qMarks(host); if (!Q.length || Q.length > 2 || all.length !== Q.length) return;
    const A = txt(String((st.data.src || {}).answer || '')), N = [...new Set(A.match(/\d[\d,]*(?:\.\d+)?(?![\d\/])/g) || [])], m = /=\s*(\d[\d,]*(?:\.\d+)?)\b[^=]*$/.exec(A); if (/\d\s*\/\s*\d/.test(A)) return;
    const v = N.length === 1 ? N[0] : m && N.indexOf(m[1]) >= 0 ? m[1] : null; if (!v) return;
    // a ? that stands for one digit of a chart ("4 ? 5 6") never gets the whole number
    const T = [...host.querySelectorAll('svg text')], cell = e => { const r = e.getBoundingClientRect(), row = T.filter(t => { const q = t.getBoundingClientRect(); return t !== e && Math.abs(q.top + q.height / 2 - r.top - r.height / 2) < r.height * .4; }).map(t => t.textContent.trim()); return row.filter(s => /^\d$/.test(s)).length > 1 && !row.some(s => /^[+−×÷]$/.test(s)); };
    if (v.length > 1 && Q.some(cell)) return; Q.forEach(e => putQ(e, v));
  }
  function paintWrite(st, show) {
    const box = st.box, P0 = st.pre.lines.length, M = st.data.plan.M, k = st.k, N = P0 + M + 1;   // + 1: Know it
    st.kn = false; box.classList.add('cpa-on'); box.dataset.stage = 'write'; box.classList.remove('cpa-know'); box.classList.toggle('cpa-gaps', st.pre.type === 'gaps-g4-g5');   // its own pictures for the whole problem: no Part 1 / Part 2 tabs
    box.classList.remove('cpa-nopic', 'cpa-ownpic'); markQ(box, '');
    if (!P0 && !st.pre.fold.length && !(st.short && st.pre.keep.length)) { if (st.pre.hold) { keepPic(st);
        const wn = k === M - 1 && !st.ask && st.view !== 'all' && box.querySelector('.ps-big .ps-note .ps-w'); if (wn && !wn.querySelector('.cpa-why')) wn.insertAdjacentHTML('beforeend', whyH(st)); }   // no Know it here (exit tickets): the reason comes with the answer
      fillLast(st); return; }
    keepPic(st); fillLast(st);
    stageRow(st, show, 'write');
    const w = box.querySelector('.ps-big .ps-note .ps-w'); if (w && !w.querySelector('.cpa-tag')) w.insertAdjacentHTML('afterbegin', tagH('write') + ' ');
    const n = box.querySelector('.ps-big .ps-note .ps-n'); if (n) n.textContent = String(k + 1 + P0);
    box.querySelectorAll('.ps-prev .ps-pn').forEach(e => { e.textContent = String(+e.textContent + P0); });
    box.querySelectorAll('.ps-notes .ps-note .ps-n').forEach(e => { e.textContent = String(+e.closest('.ps-note').dataset.step + 1 + P0); });
    const prog = box.querySelector('.ps-prog'); if (prog && N > 1) prog.innerHTML = progH(k + P0, N);
    const dots = box.querySelector('.ps-dots'); if (dots) dots.innerHTML = Array.from({ length: N }, (_, j) => `<i class="${j === k + P0 ? 'ps-on' : ''}"></i>`).join('');
    const own = st.pre.type === 'gaps-g4-g5', of = box.querySelector('.ps-of'); if (of && (own || !/Part/.test(of.textContent))) of.textContent = `Step ${k + 1 + P0} of ${N}`;
    if (k === 0 && P0) box.querySelectorAll('.ps-back').forEach(b => { b.disabled = false; });
    box.dataset.step = String(k + 1 + P0);
    const sy = box.querySelector('.ps-say'); if (sy) sy.hidden = true;   // the class echo is said in Know it
    if (k === M - 1 && st.view !== 'all') { const nt = box.querySelector('.ps-stepnav .ps-nt'); if (nt) nt.textContent = 'Next step'; }   // Know it comes next
    foldBtn(st, show); fitNext(box);
  }
  /* ---------------------------------------------------------------- Know it: the class echo, then the answer sentence
     The echo is the Guide's (Tim, 27 Dec: one Class echo, the Guide's words in both places): the script in the problem's
     note, key idea line then answer line. The answer sentence (steps-write "answer") is under it when the echo does not say it.
     A problem with no script: the Steps pass's words (lessons/steps-write/<slug>.json, kept as data.src.write: say = short
     chunks of at most 7 words). Until they are there: the last Write it step's number sentence read in words, the class says it back. */
  const WORDS = { '×': 'times', '÷': 'divided by', '+': 'plus', '−': 'minus', '-': 'minus', '=': 'is' };
  function echo(f) {   // a number sentence as the class says it, in short chunks in the lessons' words
    const g = /^\s*(\d[\d,.]*)\s*([×÷+−-])\s*(\d[\d,.]*)\s*=\s*(\d[\d,.]*)\s*$/.exec(f);
    if (g) { const [, a, o, b, c] = g;
      if (o === '×') return [`${a} groups of ${b}.`, `That is ${c}.`];
      if (o === '+') return [`${a} and ${b} make ${c}.`];
      if (o === '÷') return [`${a} divided by ${b} is ${c}.`];
      return [`${a} take away ${b} is ${c}.`]; }
    return [f.replace(/\s*([×÷+−=]|-(?=\s|\d))\s*/g, (q, o) => ' ' + WORDS[o] + ' ').replace(/\s+/g, ' ').trim() + '.'];
  }
  const bare = x => String(x || '').replace(/[\s\u00a0.,;:!]+/g, '').toLowerCase();
  function guideEcho(st) {   // the Guide's script of this problem as [{ t: its words, h: as HTML }], one for each of its lines; null when it has none
    const SS = window.AwsajStems, g = ((window.LESSON || {}).guideProblems || {})[(st.it || {}).q]; if (!g || !g.html || !SS || !SS.sayHtml) return null;
    const d = document.createElement('div'); d.innerHTML = g.html;
    const h = [...d.querySelectorAll('h4')].find(x => /^\s*ELL/i.test(x.textContent)), n = h && h.nextElementSibling, q = n ? SS.sayOf(n.textContent) : '';
    if (!q || /_{2,}/.test(q)) return null;
    return q.split(/\s*\|\s*/).filter(Boolean).map(x => ({ t: x.replace(/[*[\]]/g, '').replace(/\s+\/\s+/g, ' ').trim(),
      h: SS.sayHtml(x, true)   // its fractions come stacked
        .split('<span class="st-cut"></span>').map(c => `<span class="cpa-ch">${c}</span>`).join('<span class="st-cut"></span>') }));   // an echo chunk stays on one line
  }
  function sayOf(st) {
    const G = guideEcho(st);
    if (G) { const all = bare(G.map(x => x.t).join(' ')), a = String(((st.data.src || {}).write || {}).answer || '').trim(); return { say: G.map(x => x.t), html: G.map(x => x.h), ans: all.includes(bare(a)) ? '' : a }; }
    const src = st.data.src || {}, steps = src.steps || [], w = src.write || {};   // the Steps pass's own words (L5): write.say, write.answer
    let say = w.say, ans = w.answer || '';
    if (typeof say === 'string') say = say.split(/(?<=[.!?])\s+/);
    if (!Array.isArray(say) || !say.length) {
      // the last number sentence in the steps, else the problem's own (with its answers)
      const EQ = /(\d[\d,.]*\s*[×÷+−\-]\s*\d[\d,.]*(\s*[×÷+−\-]\s*\d[\d,.]*)*\s*=\s*\d[\d,.]*)/;
      let last = ''; for (let j = steps.length - 1; j >= 0 && !last; j--) { const t = txt(String(steps[j].text || '')); if (EQ.test(t)) last = t; }
      if (!last) { const c = st.it.el.cloneNode(true); c.querySelectorAll('.ps-layer, .cpa-pill, .bar, .badge, button, svg, .pm, style, script').forEach(x => x.remove()); c.querySelectorAll('.answer, .jbox, div, p, br').forEach(x => x.after(' ')); last = c.textContent.replace(/\s+/g, ' '); }
      const m = /(\d[\d,.]*\s*[×÷+−\-]\s*\d[\d,.]*(\s*[×÷+−\-]\s*\d[\d,.]*)*\s*=\s*\d[\d,.]*)/.exec(last);
      say = m ? echo(m[1].replace(/\.$/, '')) : [];
    }
    say = say.map(x => String(x).trim()).filter(Boolean); ans = String(ans).trim();
    if (say.length && bare(say[say.length - 1]) === bare(ans)) ans = '';   // the class says the answer already: not twice
    return { say, ans, html: say.map(esc) };
  }
  function fitKnow(box, lines) {   // 3 or more lines: smaller words; then shrink until the card is inside the Steps
    const note = box.querySelector('.ps-big .ps-note.cpa-know'); if (!note) return;
    note.style.fontSize = lines > 3 ? '.78em' : lines > 2 ? '.88em' : '';
    let n = 0; const room = () => { const r = note.getBoundingClientRect(), b = box.getBoundingClientRect(); return r.bottom <= b.bottom - 8; };
    (function step() { if (!note.isConnected || n++ > 8 || room()) return; note.style.fontSize = (parseFloat(getComputedStyle(note).fontSize) * .9) + 'px'; requestAnimationFrame(step); })();
  }
  // the reason (steps-write "why"), the last line of the walk: students see it, one short line (it was only in the Guide)
  const frs = h => h.replace(/(^|[^\d\/.,])(\d{1,3})\/(\d{1,4})(?![\d\/])/g, '$1<span class="ps-fr"><span class="ps-fn">$2</span><span class="ps-fd">$3</span></span>').replace(/(\d+) (<span class="ps-fr"><span class="ps-fn">\d+<\/span><span class="ps-fd">\d+<\/span><\/span>)/g, '<span class="st-mx">$1 $2</span>');
  // a homework question has its own reason and Class echo (lessons/_kit/homework_why.py) and no Know it card: both come with its answer
  function paperEcho(st) { const g = ((window.LESSON || {}).guideProblems || {})[(st.it || {}).q]; if (!g || !g.why || !g.echo) return ''; const G = guideEcho(st);
    return G ? `<span class="cpa-echo-h">Class echo</span>${G.map(x => `<span class="cpa-echo">${x.h}</span>`).join('')}` : ''; }
  function homeWhy(q) { const w = (((window.LESSON || {}).guideProblems || {})[q] || {}).why; return w ? `<span class="cpa-why"><b>Why?</b> ${frs(esc(w))}</span>` : ''; }
  function whyH(st) { const own = (((window.LESSON || {}).guideProblems || {})[(st.it || {}).q] || {}).why; let w = txt(String(own || (st.data.src || {}).why || '')).replace(/^Why\?\s*/, '').trim(); if (!w) return ''; if (w.length > 100 && !own) w = w.split(/(?<=[.!?])\s+(?=[A-Z0-9])/)[0];
    return (st.kn ? '' : paperEcho(st)) + `<span class="cpa-why"><b>Why?</b> ${frs(esc(w))}</span>`; }
  function paintKnow(st, show) {
    const box = st.box; if (!box.classList.contains('ps-new')) { st.kn = false; return; }
    const P0 = st.pre.lines.length, M = st.data.plan.M, N = P0 + M + 1, { say, ans, html } = sayOf(st);
    { const h = box.querySelector('.ps-parts'), ag = box.querySelector('.mo-again'); if (h && h._mo) h._mo.stop(); if (ag) ag.hidden = true; }   // tk/motion.js
    const drawn = box.dataset.stage === 'write' && box.classList.contains('cpa-ownpic');   // Write it drew over the slide's picture: Know it keeps that
    box.classList.remove('ps-all', 'ps-atend', 'cpa-nopic', 'cpa-ownpic'); box.classList.add('cpa-on', 'cpa-know'); if (drawn) box.classList.add('cpa-ownpic'); box.dataset.stage = 'know';
    const big = box.querySelector('.ps-big');
    big.innerHTML = `<div class="ps-note ps-now cpa-know"><span class="ps-n${N > 9 ? ' cpa-n2' : ''}">${N}</span><span class="ps-w">${tagH('know')}`
      + (say.length ? `<span class="cpa-echo-h">Class echo</span>${html.map(x => `<span class="cpa-echo">${frs(x)}</span>`).join('')}` : '')
      + (ans ? `<span class="cpa-ans">${frs(esc(ans))}</span>` : '') + whyH(st) + `</span></div>`;
    const prev = box.querySelector('.ps-prev'), steps = (st.data.src.steps || []).map(x => txt(String(x.text || ''))), from = Math.max(0, M - 3);
    if (prev) prev.innerHTML = steps.slice(from, M).map((y, j) => `<li><span class="ps-pn">${P0 + from + j + 1}</span> ${frs(esc(y))}</li>`).join('');
    const prog = box.querySelector('.ps-prog'); if (prog) prog.innerHTML = progH(N - 1, N);
    const dots = box.querySelector('.ps-dots'); if (dots) dots.innerHTML = Array.from({ length: N }, (_, j) => `<i class="${j === N - 1 ? 'ps-on' : ''}"></i>`).join('');
    box.querySelectorAll('.ps-back').forEach(b => { b.disabled = false; });
    box.querySelectorAll('.ps-next').forEach(b => { b.disabled = false; });
    const nt = box.querySelector('.ps-stepnav .ps-nt'); if (nt) nt.textContent = 'See all steps';
    const of = box.querySelector('.ps-of'); if (of) of.textContent = `Step ${N} of ${N}`;
    const sy = box.querySelector('.ps-say'); if (sy) sy.hidden = true;   // said here, not twice
    const ab = box.querySelector('.ps-allbtn'); if (ab) ab.hidden = true;
    box.dataset.step = String(N);
    stageRow(st, show, 'know');
    fitKnow(box, say.length + (ans ? 1 : 0) + (whyH(st) ? 1 : 0));
    window.dispatchEvent(new CustomEvent('probsteps:step', { detail: { problem: st.it.q, part: 1, step: N, total: N, stage: 'know', at: N, of: N, stAt: 1, stOf: 1, text: '', ask: '', why: String(st.data.src.why || '').replace(/^Why\?\s*/, ''), guide: {} } }));
  }

  // the shared motion kit (tk/motion.js)
  if (!window.AwsajMotion && document.currentScript) { try { const here = document.currentScript.src, sc = document.createElement('script'); sc.src = here.slice(0, here.lastIndexOf('/') + 1) + 'tk/motion.js'; document.head.appendChild(sc); } catch (e) { } }
  // the problem types' Make it and See it (cpa_types.js), loaded beside this file; not on an MW4K sheet, which has its own steps (it is 5 MB)
  // It is the largest file of the player (1.7 MB squeezed), so it comes after the page is ready (Tim, 25 Dec, audit number 51): on the page's
  // load, or at once when a problem's Steps need it (AwsajTypesLoad, probsteps.js resolve). AwsajTypesReady: the Steps wait for it, so a
  // problem opened at once still gets its type's own steps and pictures
  if (!window.AwsajCPATypes && !(window.LESSON || {}).mwSheet && document.currentScript) { try {
    const here = document.currentScript.src, src = here.slice(0, here.lastIndexOf('/') + 1) + 'cpa_types.js'; let done, asked = false;
    window.AwsajTypesReady = new Promise(ok => { done = ok; });
    window.AwsajTypesLoad = () => { if (!asked) { asked = true; const sc = document.createElement('script'); sc.src = src; sc.onload = sc.onerror = done; document.head.appendChild(sc); } return window.AwsajTypesReady; };
    if (document.readyState === 'complete') window.AwsajTypesLoad(); else window.addEventListener('load', window.AwsajTypesLoad);
  } catch (e) { } }
  window.AwsajCPA = { forget: i => { delete cache[i]; }, get, forProblem, mode: i => mode(i), boxes: i => boxes(i), STAGES, on: ON, pre: el => ON || /^PK/.test(GRADE) && !window.AWSAJ_CPA_OFF ? pre(el) : null /* PK: only a problem with its own keep pictures */, paintPre, paintWrite, paintKnow, sayOf, whyH, homeWhy, pic: null };

  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav) && tries++ < 300) return setTimeout(wait, 50);
    slides = P.slides && P.slides.length ? [...P.slides] : [...document.querySelectorAll('section[data-sec]')];
    if (ON) decorate();
  })();
})();
