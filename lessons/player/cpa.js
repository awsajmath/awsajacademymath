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
    return { mode: m, head: b.head, tp: b.tp || '', make: m === 'quick' ? [] : b.make.slice(), see, mat: b.mat.slice(), tools: b.tools, grade: GRADE };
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
  function pre(el) {
    const c = forProblem(el); if (!c || c.mode === 'pill') return null;
    // a problem type's own Make it and See it steps and pictures (cpa_types.js), else the card's lines
    const ty = window.AwsajCPATypes ? window.AwsajCPATypes.forProblem(el, { mode: c.mode, grade: c.grade, card: { tp: c.tp, make: c.make, see: c.see } }) : null;
    const make = (ty ? ty.make : c.make.map(text => ({ text }))).map(x => ({ stage: 'make', text: x.text, pic: x.pic })),
      see = (ty ? ty.see : c.see.map(text => ({ text }))).map(x => ({ stage: 'see', text: x.text, pic: x.pic, write: x.write, always: x.always }));
    if (c.mode === 'quick') return { lines: see, fold: [], mode: c.mode, type: ty && ty.type };
    if (c.mode === 'line' && !(ty && ty.full)) return { lines: see, fold: make, mode: c.mode, type: ty && ty.type };   // after the first We Do: "Make it if you need to" (a type can ask for full mode: number-line-position K-G3)
    return { lines: make.concat(see), fold: [], mode: c.mode, type: ty && ty.type };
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
  function slidePic(st) {
    // the problem's own picture: its .pvis, else its biggest drawing (never a button's icon); none: no picture
    const sec = st.it.el.closest('section'), big = [...st.it.el.querySelectorAll('svg')].filter(v => !v.closest('button, .pm, .ps-btn, .fbb') && v.getBoundingClientRect().width > 120).sort((x, y) => y.getBoundingClientRect().width - x.getBoundingClientRect().width)[0];
    const src = st.it.el.querySelector('.pvis') || (st.it.kind === 'slide' && sec ? sec.querySelector('.pvis') : null) || big;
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
    if (stage === 'write') { st.pi = -1; st.kn = false; show(st, 0); return; }
    if (stage === 'know') { const S = window.AwsajSteps; if (S && S._know) S._know(); else { st.pi = -1; st.kn = true; paintKnow(st, show); } return; }
    st.kn = false;
    if (stage === 'make' && st.pre.fold.length) { st.pre.lines = st.pre.fold.concat(st.pre.lines); st.pre.fold = []; }
    const f = st.pre.lines.findIndex(x => x.stage === stage); if (f < 0) return;
    st.pi = f; const S = window.AwsajSteps; if (S && S._showPre) S._showPre(); else paintPre(st, show);
  }
  function paintPre(st, show) {
    const box = st.box, L2 = st.pre.lines, i = st.pi, x = L2[i], N = L2.length + st.data.plan.M + 1;   // + 1: Know it
    if (!box.classList.contains('ps-new')) { st.pi = -1; show(st, 0); return; }   // the old look has no room for it: Write it only
    box.classList.remove('ps-all', 'ps-atend'); box.classList.add('cpa-on'); box.dataset.stage = x.stage;
    let pic = ''; const like = !x.pic && /\bdo the same\b/i.test(x.text) ? L2.slice(0, i).filter(y => y.pic && y.stage === x.stage).pop() : null;   // "Do the same for ..." with no picture of its own: the one to copy stays
    if (like) try { pic = `<div class="cpa-pic cpa-own">${like.pic()}</div>`; } catch (e) { /* no picture */ }
    try { if (x.pic) pic = `<div class="cpa-pic cpa-own">${x.pic()}</div>`; } catch (e) { console.warn('cpa pic', e); }
    box.classList.toggle('cpa-ownpic', !!pic);   // the step has its own picture: the slide's picture steps aside until Write it (it sat under the step card, and did not show what the words say)
    const card = cardPicShown(box);   // multi-part look with no picture of its own: the slide's picture stays, the step keeps its column
    pic = card ? '' : pic || slidePic(st);
    const host = box.querySelector('.ps-parts'), Mo = window.AwsajMotion, fwd = st.moAt == null || i > st.moAt || i === 0, was = Mo && fwd ? Mo.shot(host) : null, fresh = i === 0 || L2[i - 1].stage !== x.stage;   // tk/motion.js
    if (Mo && !fwd && host._mo) host._mo.stop();
    host.innerHTML = pic;
    box.classList.toggle('cpa-nopic', !pic && !card);   // no picture: the step takes the whole width (no empty half)
    const big = box.querySelector('.ps-big');
    big.innerHTML = `<div class="ps-note ps-now cpa-${x.stage}"><span class="ps-n">${i + 1}</span><span class="ps-w">${tagH(x.stage)} ${esc(x.text.replace(/\u00a0(?=\d{1,3},\d{3})|(?<=,\d{3})\u00a0/g, ' '))}</span></div>`;   // long numbers may wrap: "from 420,000 to 430,000" ran out of the card
    const prev = box.querySelector('.ps-prev'), from = Math.max(0, i - 3);
    if (prev) prev.innerHTML = L2.slice(from, i).map((y, j) => `<li><span class="ps-pn">${from + j + 1}</span> ${esc(y.text)}</li>`).join('');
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
    fitSoon(st); st.moAt = i; st.moWas = 'pre';
    if (Mo && fwd) requestAnimationFrame(() => { if (st.pi === i && host.isConnected && !card) st.mo = Mo.play(host, was, { text: x.text, fresh, still: !x.pic, again: nav }); });
    window.dispatchEvent(new CustomEvent('probsteps:step', { detail: { problem: st.it.q, part: 1, step: i + 1, total: N, stage: x.stage, guide: {} } }));
  }
  // Next step always in reach: a step column too tall for the slide first drops the small gray steps, then the "Make it if you
  // need to" line, then its words get smaller (22 Dec: on 1 in 3 problems the answer step hid the Next step button)
  function fitNav(st) {
    const box = st.box, nav = box.querySelector('.ps-stepnav'), nx = nav && nav.querySelector('.ps-next'); if (!nx || !box.isConnected) return;
    const hid = () => { const r = nx.getBoundingClientRect(), e = document.elementFromPoint(r.left + r.width / 2, r.bottom - 2); return !!e && !box.contains(e) && !e.contains(box); };   // under the player's bottom bar
    const over = () => hid() || nx.getBoundingClientRect().bottom > box.getBoundingClientRect().bottom - 2 || nav.getBoundingClientRect().top < (box.querySelector('.ps-head') || box).getBoundingClientRect().top;
    const sc = box.querySelector('.ps-scroll'), note = box.querySelector('.ps-big .ps-note'), prev = nav.querySelector('.ps-prev'), fold = nav.querySelector('.cpa-fold');
    if (prev) prev.style.display = ''; if (note && !note.classList.contains('cpa-know')) note.style.fontSize = '';
    if (sc) sc.scrollTop = 0;
    if (over() && prev) prev.style.display = 'none';
    if (over() && fold) fold.style.display = 'none';
    for (let n = 0; n < 6 && note && over(); n++) note.style.fontSize = (parseFloat(getComputedStyle(note).fontSize) * .92) + 'px';
  }
  const fitSoon = st => requestAnimationFrame(() => requestAnimationFrame(() => { if (st.view !== 'all') fitNav(st); }));
  // Write it with no picture of its own (a choice list, a Warm-up box): the type's last See it picture stays, so the numbers are
  // written beside the model and not beside an empty half; on the last step its gold ? turns into the answer
  function keepPic(st) {
    const host = st.box.querySelector('.ps-parts'), own = st.pre.lines.concat(st.pre.fold).filter(x => x.pic && x.stage === 'see').pop(); if (!host || !own) return;
    const all = own.always === 'all';   // 'all': the type draws every written step itself, so the slide's own picture (a table to fill in) steps aside as in See it
    if (!all && cardPicShown(st.box)) return;
    // own.always: the type's picture follows the written steps (counters with their counts), so it takes the place of the card's still one
    if (!all && !(own.always && ((st.data || {}).model || {}).kind !== 'b10') && (host.querySelector('svg, img, table') || host.textContent.trim())) return;
    const said = own.write ? ((st.data.src || {}).steps || []).slice(0, st.k + 1).map(s => s.text || '').join(' ') : '';
    let h = ''; try { h = own.write ? own.write(said, String((((st.data.src || {}).steps || [])[st.k] || {}).text || ''), { k: st.k, last: st.k === st.data.plan.M - 1, all: ((st.data.src || {}).steps || []).map(s => String(s.text || '')) }) : own.pic(); } catch (e) { return; } if (!h) return;
    if (all) st.box.classList.add('cpa-ownpic');
    host.innerHTML = `<div class="cpa-pic cpa-own">${h}</div>`;
    const at = txt(String((st.data.src || {}).answer || '')).replace(/^Answer:\s*/, '').replace(/^[a-d]\)\s*/, ''), a = /^(?:[\d\s+−-]+=\s*)?(\d[\d,]*)(?![\d\/.]*\d)(?!\s*[+−×÷])/.exec(at), qs = [...host.querySelectorAll('svg text')].filter(t => t.textContent.trim() === '?');   // "18", "b) 19", "4 + 2 = 6", "16 (7 + 3 = 10 ...)"
    if (a && qs.length === 1 && st.k === st.data.plan.M - 1) { qs[0].textContent = a[1]; qs[0].setAttribute('fill', '#1565C0'); qs[0].setAttribute('font-weight', '800'); }
  }
  function paintWrite(st, show) {
    const box = st.box, P0 = st.pre.lines.length, M = st.data.plan.M, k = st.k, N = P0 + M + 1;   // + 1: Know it
    st.kn = false; box.classList.add('cpa-on'); box.dataset.stage = 'write'; box.classList.remove('cpa-know');
    box.classList.remove('cpa-nopic', 'cpa-ownpic');
    if (!P0 && !st.pre.fold.length) return;
    keepPic(st); fitSoon(st);
    stageRow(st, show, 'write');
    const w = box.querySelector('.ps-big .ps-note .ps-w'); if (w && !w.querySelector('.cpa-tag')) w.insertAdjacentHTML('afterbegin', tagH('write') + ' ');
    const n = box.querySelector('.ps-big .ps-note .ps-n'); if (n) n.textContent = String(k + 1 + P0);
    box.querySelectorAll('.ps-prev .ps-pn').forEach(e => { e.textContent = String(+e.textContent + P0); });
    box.querySelectorAll('.ps-notes .ps-note .ps-n').forEach(e => { e.textContent = String(+e.closest('.ps-note').dataset.step + 1 + P0); });
    const prog = box.querySelector('.ps-prog'); if (prog && N > 1) prog.innerHTML = progH(k + P0, N);
    const dots = box.querySelector('.ps-dots'); if (dots) dots.innerHTML = Array.from({ length: N }, (_, j) => `<i class="${j === k + P0 ? 'ps-on' : ''}"></i>`).join('');
    const of = box.querySelector('.ps-of'); if (of && !/Part/.test(of.textContent)) of.textContent = `Step ${k + 1 + P0} of ${N}`;
    if (k === 0 && P0) box.querySelectorAll('.ps-back').forEach(b => { b.disabled = false; });
    box.dataset.step = String(k + 1 + P0);
    const sy = box.querySelector('.ps-say'); if (sy) sy.hidden = true;   // the class echo is said in Know it
    if (k === M - 1 && st.view !== 'all') { const nt = box.querySelector('.ps-stepnav .ps-nt'); if (nt) nt.textContent = 'Next step'; }   // Know it comes next
    foldBtn(st, show);
  }
  /* ---------------------------------------------------------------- Know it: the class echo, then the answer sentence
     The words are the Steps pass's (lessons/steps-write/<slug>.json, kept as data.src.write: say = short chunks of at
     most 7 words, answer = the sentence). Until
     they are there: the last Write it step's number sentence read in words, the class says it back. */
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
  function sayOf(st) {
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
    return { say: say.map(x => String(x).trim()).filter(Boolean), ans: String(ans).trim() };
  }
  function fitKnow(box, lines) {   // 3 or more lines: smaller words; then shrink until the card is inside the Steps
    const note = box.querySelector('.ps-big .ps-note.cpa-know'); if (!note) return;
    note.style.fontSize = lines > 3 ? '.78em' : lines > 2 ? '.88em' : '';
    let n = 0; const room = () => { const r = note.getBoundingClientRect(), b = box.getBoundingClientRect(); return r.bottom <= b.bottom - 8; };
    (function step() { if (!note.isConnected || n++ > 8 || room()) return; note.style.fontSize = (parseFloat(getComputedStyle(note).fontSize) * .9) + 'px'; requestAnimationFrame(step); })();
  }
  function paintKnow(st, show) {
    const box = st.box; if (!box.classList.contains('ps-new')) { st.kn = false; return; }
    const P0 = st.pre.lines.length, M = st.data.plan.M, N = P0 + M + 1, { say, ans } = sayOf(st);
    { const h = box.querySelector('.ps-parts'), ag = box.querySelector('.mo-again'); if (h && h._mo) h._mo.stop(); if (ag) ag.hidden = true; }   // tk/motion.js
    const drawn = box.dataset.stage === 'write' && box.classList.contains('cpa-ownpic');   // Write it drew over the slide's picture: Know it keeps that
    box.classList.remove('ps-all', 'ps-atend', 'cpa-nopic', 'cpa-ownpic'); box.classList.add('cpa-on', 'cpa-know'); if (drawn) box.classList.add('cpa-ownpic'); box.dataset.stage = 'know';
    const big = box.querySelector('.ps-big');
    big.innerHTML = `<div class="ps-note ps-now cpa-know"><span class="ps-n${N > 9 ? ' cpa-n2' : ''}">${N}</span><span class="ps-w">${tagH('know')}`
      + (say.length ? `<span class="cpa-echo-h">Class echo</span>${say.map(x => `<span class="cpa-echo">${esc(x)}</span>`).join('')}` : '')
      + (ans ? `<span class="cpa-ans">${esc(ans)}</span>` : '') + `</span></div>`;
    const prev = box.querySelector('.ps-prev'), steps = (st.data.src.steps || []).map(x => txt(String(x.text || ''))), from = Math.max(0, M - 3);
    if (prev) prev.innerHTML = steps.slice(from, M).map((y, j) => `<li><span class="ps-pn">${P0 + from + j + 1}</span> ${esc(y)}</li>`).join('');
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
    fitKnow(box, say.length + (ans ? 1 : 0)); fitSoon(st);
    window.dispatchEvent(new CustomEvent('probsteps:step', { detail: { problem: st.it.q, part: 1, step: N, total: N, stage: 'know', guide: {} } }));
  }

  // the shared motion kit (tk/motion.js)
  if (!window.AwsajMotion && document.currentScript) { try { const here = document.currentScript.src, sc = document.createElement('script'); sc.src = here.slice(0, here.lastIndexOf('/') + 1) + 'tk/motion.js'; document.head.appendChild(sc); } catch (e) { } }
  // the problem types' Make it and See it (cpa_types.js), loaded beside this file
  if (!window.AwsajCPATypes && document.currentScript) { try { const here = document.currentScript.src, sc = document.createElement('script'); sc.src = here.slice(0, here.lastIndexOf('/') + 1) + 'cpa_types.js'; document.head.appendChild(sc); } catch (e) { } }
  window.AwsajCPA = { get, forProblem, mode: i => mode(i), boxes: i => boxes(i), STAGES, on: ON, pre: el => ON ? pre(el) : null, paintPre, paintWrite, paintKnow, sayOf, pic: null };

  let tries = 0;
  (function wait() {
    P = window.AwsajPlayer;
    if (!(P && P.nav) && tries++ < 300) return setTimeout(wait, 50);
    slides = P.slides && P.slides.length ? [...P.slides] : [...document.querySelectorAll('section[data-sec]')];
    if (ON) decorate();
  })();
})();
