/* Awsaj lesson player: one shared script for every customized lesson.
   A lesson page holds its slides (<section data-sec="...">) and sets window.LESSON:
     { id, grade, gradeName, title, wrm, ccss, tools: [...], notes: [...per slide],
       guide: { "Title": html, "Warm-up": html, ..., "Sheet": html }, guideSrc, sheet: "sheet.pdf" }
   Slides: arrow keys, pen / highlighter / eraser, maths tools, Answer button, teacher notes (N), Guide D (G).
   Student sheet (S): the lesson's sheet PDF, page by page, to write on with the same pens; Print saves a marked copy.
   Feedback (K): a note on the exact slide or sheet page, sent to the site tracker (kept on this device until it can be sent).
   Ink, pieces and sheet marks are saved in this browser only (localStorage). */
(function () {
  'use strict';
  const L = window.LESSON || {};
  const DECK = 'lesson:' + (L.id || location.pathname);
  const TRACKER = 'https://awsaj-math-tracker-api.tjm-my-worker.workers.dev';
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const PLAYER_DIR = HERE.slice(0, HERE.lastIndexOf('/') + 1);
  const NOTES = L.notes || [];
  const LESSON_TOOLS = L.tools || ['hundred'];
  const $ = id => document.getElementById(id);

  /* ---------- page furniture (toolbar, panels) ---------- */
  document.body.insertAdjacentHTML('beforeend', `
<div id="sheet"></div>
<div id="notes"></div>
<div id="more"></div>
<div id="guide"><div class="gh"><span id="guideTitle">Guide D</span><button id="guideX" title="Hide Guide D (G)">✕</button></div><div class="gb" id="guideBody"></div><div class="gsrc" id="guideSrc"></div></div>
<div id="fbm"><div class="box">
  <h3>💬 Feedback on this lesson</h3><div class="where" id="fbWhere"></div>
  <label>What kind?<select id="fbKind"><option>Wrong answer or mistake</option><option>Picture or layout</option><option>Too hard / too easy</option><option>Wording or language</option><option>Idea to improve</option><option>Other</option></select></label>
  <label>Your note<textarea id="fbText" placeholder="What should change? Be as specific as you can."></textarea></label>
  <label id="fbNameRow">Your name<input id="fbName" placeholder="So we can ask you about it"></label>
  <div class="row"><button id="fbCancel">Cancel</button><button class="go" id="fbSend">Send</button></div><div class="msg" id="fbMsg"></div>
</div></div>
<div id="toast"></div>
<div id="bar">
  <button id="fs" title="Full screen (F)">⛶</button>
  <span class="sep"></span>
  <button id="prev" title="Previous (←)">◀</button><span id="count"></span><button id="next" title="Next (→)">▶</button>
  <span class="pick" title="Pick a problem, even with the pen on (arrow keys)"><button id="pkUp" title="Previous problem (↑)">▲</button><button id="pkDn" title="Next problem (↓)">▼</button><button id="pkBig" title="Show the picked You Do problem big (Enter)">⤢</button></span>
  <span class="sep"></span>
  <span class="modeseg" title="Switch between the slides and the student sheet (S)"><button id="modeSlides" class="on">🖥 Slides</button><button id="modeSheet">📄 Student sheet</button></span><button id="modeBtn" hidden></button>
  <span class="sep"></span>
  <button data-tool="point" class="on" title="Pointer (Esc)">👆</button>
  <button data-tool="pen" title="Pen (P)">✏️</button>
  <button class="sw on" data-col="#111111" style="background:#111"></button>
  <button class="sw" data-col="#1F5FA8" style="background:#1F5FA8"></button>
  <button class="sw" data-col="#C0392B" style="background:#C0392B"></button>
  <button class="sw" data-col="#2E7D32" style="background:#2E7D32"></button>
  <span class="sizes" title="Pencil size ([ and ] keys)"><button class="sz" data-sz="0" title="Thin pencil"><i style="width:4px;height:4px"></i></button><button class="sz" data-sz="1" title="Medium pencil"><i style="width:9px;height:9px"></i></button><button class="sz" data-sz="2" title="Thick pencil"><i style="width:16px;height:16px"></i></button></span>
  <button data-tool="hl" title="Highlighter (H)">🖍</button>
  <button data-tool="eraser" title="Eraser (E)">🧽</button>
  <button id="undo" title="Undo (Ctrl+Z)">↶</button>
  <button id="clear" title="Clear ink on this slide or page">🗑</button>
  <span class="sep"></span>
  <span id="lessonTools" hidden></span>
  <button id="moreBtn" class="toolsbtn" title="Maths tools for this lesson and the tool library">🧰 Tools ▾</button>
  <span class="sep"></span>
  <span class="grp" id="slideBtns"><button id="ansBtn">👁 Answer</button><button id="notesBtn" title="Teacher notes (N)">📝</button></span>
  <span class="grp" id="sheetBtns" style="display:none"><button id="printBtn" title="Print, or save the marked sheet as a PDF">🖨 Print</button><a id="pdfLink" download title="Download the blank sheet (PDF)"><button>⬇ PDF</button></a></span>
  <button id="guideBtn" title="Guide D teaching notes (G)">📘 Guide</button>
  <button id="fbBtn" class="fb" title="Feedback on this slide or page (K)">💬<span id="fbCt"></span></button>
</div>`);

  const slides = [...document.querySelectorAll('#stage section')];
  const stage = $('stage'), ink = $('ink'), ctx = ink.getContext('2d');
  const manip = $('manip'), paper = $('paper');
  let cur = 0, tool = 'point', color = '#111111', scale = 1, mode = 'slides';
  const store = (k, v) => { try { localStorage.setItem(DECK + ':' + k, JSON.stringify(v)); } catch (e) { } };
  const load = (k, d) => { try { const v = localStorage.getItem(DECK + ':' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  let strokes = load('ink', {}), pieces = load('pieces', {}), sheetInk = load('sheet', {});
  // pencil size: thin / medium / thick, for the pen, highlighter and eraser; remembered across every lesson in this browser
  const SIZES = { pen: [3, 6, 12], hl: [18, 28, 44], eraser: [12, 22, 40] };
  let size = (() => { try { const v = +localStorage.getItem('awsajPlayer:penSize'); return v >= 0 && v <= 2 && localStorage.getItem('awsajPlayer:penSize') !== null ? v : 1; } catch (e) { return 1; } })();
  const toast = t => { const el = $('toast'); el.textContent = t; el.style.display = 'block'; clearTimeout(toast.t); toast.t = setTimeout(() => el.style.display = 'none', 3200); };
  document.title = (L.title || 'Lesson') + (L.gradeName ? ' · ' + L.gradeName : '');

  function fit() {
    const gOpen = document.body.classList.contains('guideopen');
    const w = window.innerWidth - (gOpen ? Math.min(330, window.innerWidth * 0.28) + 10 : 0), h = window.innerHeight - 64;
    scale = Math.min(w / 1600, h / 900) * 0.995;
    stage.style.transform = `scale(${scale})`;
  }
  window.addEventListener('resize', fit); fit();

  function secOf(i) { return (slides[i] && slides[i].dataset.sec) || ''; }
  // answer slides: answers appear one at a time (next / → / click on a question); going back shows them all
  const STEP_SEL = '.aval, .ylist.ans .a';
  function steps() { return [...slides[cur].querySelectorAll(STEP_SEL)]; }
  function revealNext() { const h = steps().find(x => x.classList.contains('stephide')); if (h) h.classList.remove('stephide'); return !!h; }
  // picking a problem: slides with several problems (warm-up, check, You Do, exit) glow yellow on the picked one,
  // and its Guide D note glows too. ↑ / ↓ (or the ▲ ▼ buttons) step through problems with any tool on, pen included.
  const PROB_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  let pick = -1, pop = -1;
  const probs = i => [...slides[i === undefined ? cur : i].querySelectorAll(PROB_SEL)];
  function setPick(n) {
    const ps = probs(); pick = ps.length ? Math.max(0, Math.min(ps.length - 1, n)) : -1;
    ps.forEach((el, k) => el.classList.toggle('picked', k === pick));
    applyGuidePick(true);
    if (pop >= 0 && pick >= 0 && pick !== pop) openPop(pick);
  }
  function applyGuidePick(scroll) {
    const gs = [...document.querySelectorAll('#guideBody .gthis .gq')];
    gs.forEach((g, k) => g.classList.toggle('gpick', mode === 'slides' && k === pick && gs.length === probs().length));
    const g = gs[pick];
    if (scroll && g && g.classList.contains('gpick')) g.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  }
  function arrowStep(d) {
    if (mode === 'sheet') return SMAP.length ? stepSheetProblem(d) : $(d > 0 ? 'next' : 'prev').click();
    if (pop >= 0) return stepPop(d);
    if (!probs().length) return d > 0 ? $('next').click() : $('prev').click();
    stepProblem(d);
    // answer slides: moving onto a problem shows its answer
    const el = probs()[pick], a = el && el.querySelector(STEP_SEL); if (a) a.classList.remove('stephide');
  }
  function stepProblem(d) {
    if (mode === 'sheet') return stepSheetProblem(d);
    if (pop >= 0) return stepPop(d);
    const ps = probs();
    if (ps.length && pick + d >= 0 && pick + d < ps.length) return setPick(pick === -1 ? (d > 0 ? 0 : ps.length - 1) : pick + d);
    if (ps.length && pick === -1) return setPick(d > 0 ? 0 : ps.length - 1);
    const j = cur + d; if (j < 0 || j >= slides.length) return;
    show(j); const n = probs().length; if (n) setPick(d > 0 ? 0 : n - 1);
  }
  function show(i) {
    closePop(true);
    const back = i < cur;
    cur = Math.max(0, Math.min(slides.length - 1, i));
    steps().forEach(x => x.classList.toggle('stephide', !back));
    slides.forEach((s, k) => s.classList.toggle('on', k === cur));
    $('count').textContent = (cur + 1) + ' / ' + slides.length;
    const a = slides[cur].querySelector('.answer');
    const ab = $('ansBtn'); ab.style.display = a ? '' : 'none'; ab.textContent = '👁 Answer';
    if (a) a.hidden = true;
    $('notes').textContent = NOTES[cur] || '';
    pick = -1; slides.forEach(s => s.querySelectorAll('.picked').forEach(x => x.classList.remove('picked')));
    guideWhole = false; redraw(); renderPieces(); renderGuide(); store('pos', cur);
  }

  /* ---------- You Do pop-up: one problem, big, for the whole class ---------- */
  // Click a problem on the You Do slide (or pick it with ▲ ▼ and press ⤢ or Enter). The pen works on it, with its own ink.
  // ◀ Back and Next ▶ on its title bar, ↑ ↓, the toolbar ◀ ▶ and the arrow keys cycle through the problems (after the last
  // comes the first); ✕ Close or Esc closes it. The yellow glow and Guide D note follow the problem shown.
  const popEl = document.createElement('div'); popEl.id = 'ydpop'; popEl.hidden = true;
  popEl.innerHTML = '<div class="ypb"><div class="ypi"></div></div>';
  // the title bar sits above the ink, so ✕ Close works with the pen on
  const popHead = document.createElement('div'); popHead.id = 'ydhead'; popHead.hidden = true;
  popHead.innerHTML = '<span class="ypt"></span><span class="ypn"><button class="ypp" title="Previous problem (↑ or ←)">◀ Back</button><button class="ypf" title="Next problem (↓ or →)">Next ▶</button><button class="ypx" title="Close (Esc)">✕ Close</button></span>';
  ink.before(popEl); ink.after(popHead);
  const popTpl = () => [...slides[cur].querySelectorAll('template.ypop')];
  function openPop(n) {
    const ts = popTpl(); if (!ts.length || mode !== 'slides') return false;
    pop = Math.max(0, Math.min(ts.length - 1, n));
    const body = popEl.querySelector('.ypi');
    body.replaceChildren(ts[pop].content.cloneNode(true));
    fitSvgs(body);
    popHead.querySelector('.ypt').textContent = `You Do ${pop + 1} of ${ts.length}`;
    popEl.hidden = false; popHead.hidden = false; document.body.classList.add('popopen');
    fitPop(); body.querySelectorAll('img').forEach(im => { if (!im.complete) im.addEventListener('load', fitPop, { once: true }); });
    if (pick !== pop) setPick(pop);
    redraw(); return true;
  }
  function closePop(quiet) {
    if (pop < 0) return false;
    pop = -1; popEl.hidden = true; popHead.hidden = true; document.body.classList.remove('popopen');
    if (!quiet) redraw();
    return true;
  }
  function fitPop() {                       // shrink a tall problem so all of it shows
    const box = popEl.querySelector('.ypb'), body = popEl.querySelector('.ypi');
    body.style.transform = ''; const k = Math.min(1, (box.clientHeight - 12) / body.scrollHeight);
    if (k < 1) body.style.transform = `scale(${k})`;
  }
  // cycle through the You Do problems without closing: after the last comes the first again
  function stepPop(d) { const n = popTpl().length; if (n) setPick((pop + d + n) % n); }
  popHead.querySelector('.ypx').onclick = () => closePop();
  popHead.querySelector('.ypp').onclick = () => stepPop(-1);
  popHead.querySelector('.ypf').onclick = () => stepPop(1);

  /* ---------- slide ink ---------- */
  const inkKey = () => pop >= 0 ? cur + ':y' + pop : cur;      // the You Do pop-up has its own ink for each problem
  function redraw() { ctx.clearRect(0, 0, 1600, 900); (strokes[inkKey()] || []).forEach(s => drawStroke(ctx, s)); }
  function drawStroke(c, s) {
    if (!s.p.length) return;
    c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
    c.strokeStyle = s.c; c.lineWidth = s.w; c.globalAlpha = s.hl ? 0.35 : 1;
    c.beginPath(); c.moveTo(s.p[0][0], s.p[0][1]); s.p.forEach(q => c.lineTo(q[0], q[1]));
    if (s.p.length === 1) c.lineTo(s.p[0][0] + 0.1, s.p[0][1]);
    c.stroke(); c.restore();
  }
  function newStroke(p, k) { return { c: tool === 'hl' ? '#ffd400' : color, w: (tool === 'hl' ? SIZES.hl : SIZES.pen)[size] * k, hl: tool === 'hl', p: [p] }; }
  const hit = (list, p, r) => list.filter(s => !s.p.some(q => Math.hypot(q[0] - p[0], q[1] - p[1]) < r));
  function bindInk(cv, getList, setList, redrawFn, k, save) {
    let drawing = null;
    const pos = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * cv.width / r.width, (e.clientY - r.top) * cv.height / r.height]; };
    cv.addEventListener('pointerdown', e => {
      cv.setPointerCapture(e.pointerId); const p = pos(e);
      if (tool === 'eraser') { setList(hit(getList(), p, SIZES.eraser[size] * k)); redrawFn(); drawing = { erase: true }; return; }
      drawing = newStroke(p, k); const l = getList(); l.push(drawing); setList(l); onDraw(cv);
    });
    cv.addEventListener('pointermove', e => {
      if (!drawing) return; const p = pos(e);
      if (drawing.erase) { const l = getList(), n = hit(l, p, SIZES.eraser[size] * k); if (n.length !== l.length) { setList(n); redrawFn(); } return; }
      drawing.p.push(p); redrawFn();
    });
    const end = () => { if (drawing) { drawing = null; save(); } };
    cv.addEventListener('pointerup', end); cv.addEventListener('pointercancel', end);
  }
  bindInk(ink, () => strokes[inkKey()] || [], l => strokes[inkKey()] = l, redraw, 1, () => store('ink', strokes));
  let lastSheetPage = 0;
  function onDraw(cv) { if (cv.dataset.page) lastSheetPage = +cv.dataset.page; }

  /* ---------- tools ---------- */
  function setTool(t) {
    tool = t;
    document.querySelectorAll('[data-tool]').forEach(b => b.classList.toggle('on', b.dataset.tool === t));
    ink.classList.toggle('active', t !== 'point');
    document.querySelectorAll('.spage canvas.sink').forEach(c => c.classList.toggle('active', t !== 'point'));
  }
  document.querySelectorAll('[data-tool]').forEach(b => b.onclick = () => setTool(b.dataset.tool));
  document.querySelectorAll('.sw').forEach(b => b.onclick = () => {
    color = b.dataset.col; document.querySelectorAll('.sw').forEach(x => x.classList.toggle('on', x === b)); setTool('pen');
  });
  function setSize(n) {
    size = Math.max(0, Math.min(2, n));
    try { localStorage.setItem('awsajPlayer:penSize', String(size)); } catch (e) { }
    document.querySelectorAll('.sz').forEach(b => b.classList.toggle('on', +b.dataset.sz === size));
    if (tool === 'point') setTool('pen');
  }
  document.querySelectorAll('.sz').forEach(b => b.onclick = () => setSize(+b.dataset.sz));
  document.querySelectorAll('.sz').forEach(b => b.classList.toggle('on', +b.dataset.sz === size));
  $('undo').onclick = () => {
    if (mode === 'sheet') { (sheetInk[lastSheetPage] || []).pop(); redrawSheetPage(lastSheetPage); store('sheet', sheetInk); }
    else { (strokes[inkKey()] || []).pop(); redraw(); store('ink', strokes); }
  };
  $('clear').onclick = () => {
    if (mode === 'sheet') { const p = visiblePage(); if (!confirm('Clear all marks on sheet page ' + (p + 1) + '?')) return; sheetInk[p] = []; redrawSheetPage(p); store('sheet', sheetInk); return; }
    if (pop >= 0) { strokes[inkKey()] = []; redraw(); store('ink', strokes); return; }
    strokes[cur] = []; pieces[cur] = []; redraw(); renderPieces(); store('ink', strokes); store('pieces', pieces);
  };
  $('prev').onclick = () => mode === 'sheet' ? scrollToPage(visiblePage() - 1) : pop >= 0 ? stepPop(-1) : show(cur - 1);
  $('next').onclick = () => mode === 'sheet' ? scrollToPage(visiblePage() + 1) : pop >= 0 ? stepPop(1) : (revealNext() || show(cur + 1));
  // click a question on an answer slide to show just its answer
  slides.forEach(sl => sl.querySelectorAll(STEP_SEL).forEach(a => {
    const box = a.closest('.acell, .ccell, li') || a;
    box.addEventListener('click', () => { if (tool === 'point') a.classList.remove('stephide'); });
  }));
  slides.forEach((sl, si) => sl.querySelectorAll(PROB_SEL).forEach((el, k) => el.addEventListener('click', () => {
    if (tool !== 'point' || si !== cur) return;
    setPick(k); if (el.matches('.ylist:not(.ans) > li')) openPop(k);
  })));
  $('pkUp').onclick = () => stepProblem(-1); $('pkDn').onclick = () => stepProblem(1);
  $('pkBig').onclick = () => { if (pop >= 0) return closePop(); if (!openPop(pick >= 0 ? pick : 0)) toast('The big view is for the You Do problems. Go to the You Do slide first.'); };
  $('ansBtn').onclick = () => {
    const a = slides[cur].querySelector('.answer'); if (!a) return;
    a.hidden = !a.hidden; $('ansBtn').textContent = a.hidden ? '👁 Answer' : '🙈 Hide';
  };
  const notesEl = $('notes');
  $('notesBtn').onclick = () => notesEl.style.display = notesEl.style.display === 'block' ? 'none' : 'block';
  $('fs').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();

  /* ---------- draggable pieces (per slide) ---------- */
  function addPiece(kind) {
    if (mode === 'sheet') setMode('slides');
    (pieces[cur] = pieces[cur] || []).push({ k: kind, x: 700 + Math.random() * 200, y: 250 + Math.random() * 150 });
    store('pieces', pieces); renderPieces(); setTool('point');
  }
  function renderPieces() {
    manip.innerHTML = '';
    (pieces[cur] || []).forEach((pc, i) => {
      const d = document.createElement('div');
      d.className = 'piece ' + ({ rod: 'rod', cube: 'cube', red: 'ctr r', yellow: 'ctr y', tenframe: 'tf', flat: 'flat',
        p100: 'pvc h', p10: 'pvc t', p1: 'pvc o', pvchart: 'pvchart' }[pc.k]);
      if (pc.k === 'tenframe') d.innerHTML = '<div></div>'.repeat(10);
      if (pc.k === 'p100' || pc.k === 'p10' || pc.k === 'p1') d.textContent = pc.k.slice(1);
      if (pc.k === 'pvchart') d.innerHTML = '<div>Hundreds</div><div>Tens</div><div>Ones</div><i></i><i></i><i></i>';
      d.style.left = pc.x + 'px'; d.style.top = pc.y + 'px';
      d.style.transform = 'scale(' + (pc.s || 1) + ')';
      d.title = 'Drag to move. Drag the corner to resize. Double-click to remove. Counters: click to flip colour.';
      const rz = document.createElement('b'); rz.className = 'rz'; rz.title = 'Drag to make bigger or smaller'; d.appendChild(rz);
      let rs;
      rz.addEventListener('pointerdown', e => { e.stopPropagation(); rz.setPointerCapture(e.pointerId); const r = d.getBoundingClientRect(); rs = { x: e.clientX, w: r.width, s: pc.s || 1 }; });
      rz.addEventListener('pointermove', e => { if (!rs) return; e.stopPropagation();
        pc.s = Math.max(0.3, Math.min(5, rs.s * (rs.w + e.clientX - rs.x) / rs.w)); d.style.transform = 'scale(' + pc.s + ')'; });
      rz.addEventListener('pointerup', e => { e.stopPropagation(); rs = null; store('pieces', pieces); });
      let sx, sy, ox, oy, moved;
      d.addEventListener('pointerdown', e => { d.setPointerCapture(e.pointerId); sx = e.clientX; sy = e.clientY; ox = pc.x; oy = pc.y; moved = false; e.stopPropagation(); });
      d.addEventListener('pointermove', e => {
        if (sx === undefined) return;
        const dx = (e.clientX - sx) / scale, dy = (e.clientY - sy) / scale;
        if (Math.abs(dx) + Math.abs(dy) > 3) moved = true;
        pc.x = ox + dx; pc.y = oy + dy; d.style.left = pc.x + 'px'; d.style.top = pc.y + 'px';
      });
      d.addEventListener('pointerup', () => {
        sx = undefined; store('pieces', pieces);
        if (!moved && (pc.k === 'red' || pc.k === 'yellow')) { pc.k = pc.k === 'red' ? 'yellow' : 'red'; store('pieces', pieces); renderPieces(); }
      });
      d.addEventListener('dblclick', () => { pieces[cur].splice(i, 1); store('pieces', pieces); renderPieces(); });
      manip.appendChild(d);
    });
  }

  /* ---------- floating panels and the tool library ---------- */
  let pz = 0;
  function panel(id, title, bodyFn, x, y) {
    let p = $(id);
    if (p) { p.remove(); return; }
    p = document.createElement('div'); p.className = 'panel'; p.id = id;
    p.style.left = ((x || 80) + 30 * (pz % 5)) + 'px'; p.style.top = ((y || 70) + 30 * (pz % 5)) + 'px'; p.style.zIndex = 40 + (++pz);
    p.innerHTML = `<div class="ph"><span>${title}</span><span><button class="zm" title="Smaller">A−</button><button class="zp" title="Bigger">A+</button><button class="sm" title="Fold">▾</button><button class="x">✕</button></span></div><div class="pb2"></div><b class="rz" title="Drag to resize"></b>`;
    document.body.appendChild(p);
    const body = p.querySelector('.pb2');
    bodyFn(body);
    let z = PANEL_ZOOM[id] || 1;
    const setZ = v => { z = Math.max(0.5, Math.min(3, v)); body.style.zoom = z; PANEL_ZOOM[id] = z; };
    setZ(z);
    p.querySelector('.zm').onclick = () => setZ(z / 1.2);
    p.querySelector('.zp').onclick = () => setZ(z * 1.2);
    const prz = p.querySelector('.rz'); let pr;
    prz.addEventListener('pointerdown', e => { prz.setPointerCapture(e.pointerId); pr = { x: e.clientX, w: p.offsetWidth, z }; e.preventDefault(); });
    prz.addEventListener('pointermove', e => { if (pr) setZ(pr.z * (pr.w + e.clientX - pr.x) / pr.w); });
    prz.addEventListener('pointerup', () => pr = null);
    p.querySelector('.x').onclick = () => p.remove();
    p.querySelector('.sm').onclick = () => { const b = p.querySelector('.pb2'); b.style.display = b.style.display === 'none' ? '' : 'none'; };
    const h = p.querySelector('.ph'); let sx, sy, ox, oy;
    h.addEventListener('pointerdown', e => { if (e.target.tagName === 'BUTTON') return; h.setPointerCapture(e.pointerId); sx = e.clientX; sy = e.clientY; ox = p.offsetLeft; oy = p.offsetTop; p.style.zIndex = 40 + (++pz); });
    h.addEventListener('pointermove', e => { if (sx === undefined) return; p.style.left = ox + e.clientX - sx + 'px'; p.style.top = oy + e.clientY - sy + 'px'; });
    h.addEventListener('pointerup', () => sx = undefined);
  }
  const PANEL_ZOOM = {};
  const TOOLS = {
    hundred: ['🔢 100 square', () => panel('p-hundred', '100 square: pick a colour, then click or drag over squares', b => {
      const COLS = ['#ffe08a', '#a8d5a2', '#9cc3f0', '#f4a6a6', '#ffbf80', '#d4b3f0'];
      let pick = COLS[0], down = false, mode = null;
      let t = '<div class="hpal">' + COLS.map((c, k) => `<button class="sw${k ? '' : ' on'}" data-c="${c}" style="background:${c}"></button>`).join('') +
        '<button class="sw er" data-c="" title="Eraser">⌫</button><button class="clr">Clear all</button></div><table class="hs">';
      for (let r = 0; r < 10; r++) { t += '<tr>'; for (let c = 1; c <= 10; c++) t += `<td>${r * 10 + c}</td>`; t += '</tr>'; }
      b.innerHTML = t + '</table>';
      b.querySelectorAll('.sw').forEach(sw => sw.onclick = () => { pick = sw.dataset.c; b.querySelectorAll('.sw').forEach(x => x.classList.toggle('on', x === sw)); });
      const paint = td => { td.style.background = mode; td.dataset.c = mode; };
      b.querySelectorAll('td').forEach(td => {
        td.addEventListener('pointerdown', e => { e.preventDefault(); down = true; mode = (td.dataset.c === pick && pick) ? '' : pick; paint(td); });
        td.addEventListener('pointerenter', () => { if (down) paint(td); });
      });
      document.addEventListener('pointerup', () => down = false);
      b.querySelector('.hs').addEventListener('pointerdown', e => { if (e.target.tagName === 'TD') e.target.releasePointerCapture && e.target.releasePointerCapture(e.pointerId); });
      b.querySelector('.clr').onclick = () => b.querySelectorAll('td').forEach(td => { td.style.background = ''; td.dataset.c = ''; });
    }, 60, 60)],
    multchart: ['✖️ Times chart', () => panel('p-mult', 'Multiplication chart: click a top number to go DOWN its column', b => {
      let t = '<table class="mc"><tr><td class="h">×</td>';
      for (let c = 1; c <= 12; c++) t += `<td class="h" data-c="${c}">${c}</td>`;
      t += '</tr>';
      for (let r = 1; r <= 12; r++) { t += `<tr><td class="h" data-r="${r}">${r}</td>`; for (let c = 1; c <= 12; c++) t += `<td data-rr="${r}" data-cc="${c}">${r * c}</td>`; t += '</tr>'; }
      b.innerHTML = t + '</table>';
      const cells = [...b.querySelectorAll('td[data-rr]')];
      const clear = () => cells.forEach(x => x.className = '');
      b.querySelectorAll('td[data-c]').forEach(h => h.onclick = () => { clear(); cells.forEach(x => { if (x.dataset.cc === h.dataset.c) x.className = 'col'; }); });
      b.querySelectorAll('td[data-r]').forEach(h => h.onclick = () => { clear(); cells.forEach(x => { if (x.dataset.rr === h.dataset.r) x.className = 'row'; }); });
      cells.forEach(x => x.onclick = () => { clear(); cells.forEach(y => { if (y.dataset.cc === x.dataset.cc && +y.dataset.rr <= +x.dataset.rr) y.className = 'col'; if (y.dataset.rr === x.dataset.rr && +y.dataset.cc <= +x.dataset.cc) y.className = 'row'; }); x.className = 'hit'; });
    }, 60, 40)],
    numberline: ['📏 Number line', () => panel('p-nl', 'Number line', b => {
      b.innerHTML = '<div class="nlctl">From <input type="number" value="0" class="a"> to <input type="number" value="50" class="z"> step <input type="number" value="5" class="s"> <button class="go">Draw</button></div><div class="svg"></div>';
      const draw = () => {
        const a = +b.querySelector('.a').value, z = +b.querySelector('.z').value, s = Math.max(1, +b.querySelector('.s').value);
        const n = Math.max(1, Math.round((z - a) / s)), W = 900, u = (W - 40) / n;
        let g = `<svg width="${W}" height="80"><line x1="20" y1="30" x2="${W - 20}" y2="30" stroke="#222" stroke-width="3"/>`;
        for (let i = 0; i <= n; i++) { const x = 20 + i * u; g += `<line x1="${x}" y1="18" x2="${x}" y2="42" stroke="#222" stroke-width="2"/><text x="${x}" y="68" font-size="18" text-anchor="middle" font-family="Andika">${a + i * s}</text>`; }
        b.querySelector('.svg').innerHTML = g + '</svg>';
      };
      b.querySelector('.go').onclick = draw; draw();
    }, 120, 120)],
    tenframe: ['🔟 Ten frame', () => addPiece('tenframe')],
    rod: ['▮ Ten rod', () => addPiece('rod')],
    cube: ['▪ One cube', () => addPiece('cube')],
    counters: ['🔴 Counter', () => addPiece('red')],
    flat: ['🟩 Hundred flat', () => addPiece('flat')],
    pv100: ['🟢 100', () => addPiece('p100')],
    pv10: ['🟡 10', () => addPiece('p10')],
    pv1: ['🔴 1', () => addPiece('p1')],
    pvchart: ['▥ Place value chart', () => { if (mode === 'sheet') setMode('slides'); (pieces[cur] = pieces[cur] || []).unshift({ k: 'pvchart', x: 380, y: 300 }); store('pieces', pieces); renderPieces(); setTool('point'); }],
    timer: ['⏱ Timer', () => panel('p-timer', 'Timer', b => {
      b.innerHTML = '<div class="timer">0:00</div><div class="tbtns"><button data-m="1">1 min</button><button data-m="2">2</button><button data-m="3">3</button><button data-m="5">5</button><button class="stop">Stop</button></div>';
      let left = 0, iv = null; const out = b.querySelector('.timer');
      const tick = () => { out.textContent = Math.floor(left / 60) + ':' + String(left % 60).padStart(2, '0'); out.classList.toggle('done', left === 0 && iv === null); };
      b.querySelectorAll('[data-m]').forEach(x => x.onclick = () => { clearInterval(iv); left = 60 * x.dataset.m; tick(); iv = setInterval(() => { left--; if (left <= 0) { left = 0; clearInterval(iv); iv = null; } tick(); }, 1000); });
      b.querySelector('.stop').onclick = () => { clearInterval(iv); iv = null; };
    }, window.innerWidth - 360, 60)],
    grid: ['▦ Grid paper', () => { paper.className = paper.className === 'grid' ? '' : 'grid'; }],
    dots: ['⠿ Dot paper', () => { paper.className = paper.className === 'dots' ? '' : 'dots'; }],
  };
  // Lesson-specific tools can be added by a lesson: window.LESSON_TOOLS_EXTRA = { key: [label, fn] }
  Object.assign(TOOLS, window.LESSON_TOOLS_EXTRA || {});
  window.AwsajPlayer = { panel, addPiece, TOOLS };
  const lt = $('lessonTools');
  LESSON_TOOLS.forEach(k => { if (!TOOLS[k]) return; const b = document.createElement('button'); b.className = 'lt'; b.textContent = TOOLS[k][0]; b.onclick = TOOLS[k][1]; lt.appendChild(b); });
  // one tidy Tools menu: this lesson's tools first, then the whole library
  const more = $('more');
  const addTool = (k, cls) => { const b = document.createElement('button'); b.textContent = TOOLS[k][0]; if (cls) b.className = cls;
    b.onclick = () => { TOOLS[k][1](); more.classList.remove('open'); }; more.appendChild(b); };
  const head = t => { const h = document.createElement('div'); h.className = 'mhead'; h.textContent = t; more.appendChild(h); };
  const mine = LESSON_TOOLS.filter(k => TOOLS[k]);
  if (mine.length) { head('This lesson'); mine.forEach(k => addTool(k, 'mine')); }
  head('All tools'); Object.keys(TOOLS).filter(k => !mine.includes(k)).forEach(k => addTool(k));
  $('moreBtn').onclick = e => { e.stopPropagation(); more.classList.toggle('open'); };
  document.addEventListener('click', e => { if (!more.contains(e.target)) more.classList.remove('open'); });

  /* ---------- student sheet view ---------- */
  let sheetLoaded = false, sheetPages = [];
  function redrawSheetPage(i) {
    const pg = sheetPages[i]; if (!pg) return;
    const c = pg.ctx; c.clearRect(0, 0, pg.cv.width, pg.cv.height);
    (sheetInk[i] || []).forEach(s => drawStroke(c, s));
  }
  function visiblePage() {
    const box = $('sheet').getBoundingClientRect(); const mid = box.top + box.height / 3;
    let best = 0, bd = 1e9;
    sheetPages.forEach((pg, i) => { const r = pg.el.getBoundingClientRect(); const d = r.top <= mid && r.bottom >= mid ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid)); if (d < bd) { bd = d; best = i; } });
    return best;
  }
  function scrollToPage(i) {
    i = Math.max(0, Math.min(sheetPages.length - 1, i));
    if (sheetPages[i]) sheetPages[i].el.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function updateSheetCount() { if (mode === 'sheet' && sheetPages.length) $('count').textContent = 'Page ' + (visiblePage() + 1) + ' / ' + sheetPages.length; }
  let followT;
  $('sheet').addEventListener('scroll', () => { updateSheetCount(); clearTimeout(followT);
    followT = setTimeout(() => { const b = $('sheet').getBoundingClientRect();
      // keep the picked problem while any of it is still in view (an arrow key scrolls to it); re-pick only once it has left
      const f = document.querySelector('.sfocus'), fr = f && f.getBoundingClientRect();
      if (fr && fr.bottom > b.top + 8 && fr.top < b.bottom - 8) return;
      focusSheet(sheetSpotAt(b.top + b.height * 0.4)); }, 120); });
  $('sheet').addEventListener('click', e => { if (tool === 'point') focusSheet(sheetSpotAt(e.clientY, e.clientX)); });
  async function loadSheet() {
    if (sheetLoaded) return; sheetLoaded = true;
    const box = $('sheet');
    if (!L.sheet) { box.innerHTML = '<div class="sheetmsg">This lesson has no student sheet yet.</div>'; return; }
    if (/\.html?$/i.test(L.sheet)) {
      try { await loadHtmlSheet(box); } catch (e) { box.innerHTML = `<div class="sheetmsg">The student sheet could not be shown here (${e.message}).<br><a href="${L.sheet}" target="_blank">Open the student sheet</a></div>`; }
      return;
    }
    if (!window.pdfjsLib) { box.innerHTML = `<div class="sheetmsg">The sheet viewer could not load.<br><a href="${L.sheet}" target="_blank">Open the student sheet PDF</a></div>`; return; }
    box.innerHTML = '<div class="sheetmsg">Loading the student sheet…</div>';
    try {
      pdfjsLib.GlobalWorkerOptions.workerSrc = PLAYER_DIR + 'vendor/pdf.worker.min.js';
      const pdf = await pdfjsLib.getDocument(L.sheet).promise;
      box.innerHTML = '';
      for (let n = 1; n <= pdf.numPages; n++) {
        const page = await pdf.getPage(n);
        const vp = page.getViewport({ scale: 1240 / page.getViewport({ scale: 1 }).width });
        const el = document.createElement('div'); el.className = 'spage';
        const base = document.createElement('canvas'); base.width = vp.width; base.height = vp.height;
        const cv = document.createElement('canvas'); cv.className = 'sink' + (tool !== 'point' ? ' active' : ''); cv.width = vp.width; cv.height = vp.height; cv.dataset.page = n - 1;
        el.innerHTML = `<span class="plabel">Page ${n} of ${pdf.numPages}</span>`;
        el.appendChild(base); el.appendChild(cv); box.appendChild(el);
        await page.render({ canvasContext: base.getContext('2d'), viewport: vp }).promise;
        const i = n - 1; sheetPages[i] = { el, cv, ctx: cv.getContext('2d') };
        bindInk(cv, () => sheetInk[i] || [], l => sheetInk[i] = l, () => redrawSheetPage(i), 1240 / 1600 * 1.1, () => store('sheet', sheetInk));
        redrawSheetPage(i);
      }
      updateSheetCount();
      const b0 = box.getBoundingClientRect(); focusSheet(sheetSpotAt(b0.top + b0.height * 0.4));
    } catch (e) {
      box.innerHTML = `<div class="sheetmsg">The student sheet could not be shown here (${e.message}).<br><a href="${L.sheet}" target="_blank">Open the student sheet PDF</a></div>`;
    }
  }
  // A sheet still waiting for its PDF is a web page (sheet.html, laid out by its own script). Each of its A4 pages is shown
  // in its own frame, with an ink canvas on top, so the pens, page count and Print work as they do for a PDF.
  async function loadHtmlSheet(box) {
    box.innerHTML = '<div class="sheetmsg">Loading the student sheet…</div>';
    const fr = document.createElement('iframe');
    fr.style.cssText = 'position:absolute;left:-10000px;top:0;width:210mm;height:297mm;border:0;visibility:hidden';
    fr.src = L.sheet; document.body.appendChild(fr);
    await new Promise((ok, no) => { fr.onload = ok; fr.onerror = () => no(new Error('not found')); });
    const w = fr.contentWindow, d = fr.contentDocument;
    for (let t = 0; t < 150 && !w.__report; t++) await new Promise(r => setTimeout(r, 100));
    const pages = [...d.querySelectorAll('#pages > .page, .page')].filter((x, i, a) => a.indexOf(x) === i);
    if (!pages.length) { fr.remove(); throw new Error('no pages'); }
    const css = [...d.querySelectorAll('style')].map(x => x.outerHTML).join('');
    const base = new URL(L.sheet, location.href).href, lvl = d.body.dataset.level || '';
    const yd = pages.findIndex(pg => pg.querySelector('.sec-youdo'));
    // where each problem sits (as the PDF's map gives it): the arrow keys and the guide follow the sheet's problems
    if (!SMAP.length) pages.forEach((pg, pi) => { const pr = pg.getBoundingClientRect();
      pg.querySelectorAll('[data-q]').forEach(el => { const r = el.getBoundingClientRect();
        SMAP.push({ q: el.dataset.q, p: pi, t: (r.top - pr.top) / pr.height, b: (r.bottom - pr.top) / pr.height, l: (r.left - pr.left) / pr.width, r: (r.right - pr.left) / pr.width }); }); });
    if (yd >= 0) document.querySelectorAll('.slide .lead').forEach(x => { x.innerHTML = x.innerHTML.replace(/Turn to page \d+\./, `Turn to page ${yd + 1}.`); });
    box.innerHTML = '';
    pages.forEach((pg, i) => {
      const el = document.createElement('div'); el.className = 'spage hpage';
      el.innerHTML = `<span class="plabel">Page ${i + 1} of ${pages.length}</span>`;
      const f = document.createElement('iframe'); f.className = 'hframe'; f.tabIndex = -1; f.setAttribute('scrolling', 'no');
      f.srcdoc = `<!doctype html><html><head><meta charset="utf-8"><base href="${base}">${css}<style>html,body{margin:0;padding:0;overflow:hidden;background:#fff}.page{margin:0!important;box-shadow:none!important}</style></head><body data-level="${lvl}">${pg.outerHTML}</body></html>`;
      const cv = document.createElement('canvas'); cv.className = 'sink' + (tool !== 'point' ? ' active' : '');
      cv.width = 1240; cv.height = Math.round(1240 * 296.5 / 210); cv.dataset.page = i;
      el.appendChild(f); el.appendChild(cv); box.appendChild(el);
      sheetPages[i] = { el, cv, ctx: cv.getContext('2d') };
      bindInk(cv, () => sheetInk[i] || [], l => sheetInk[i] = l, () => redrawSheetPage(i), 1240 / 1600 * 1.1, () => store('sheet', sheetInk));
      redrawSheetPage(i);
    });
    fr.remove(); fitHtmlPages(); updateSheetCount();
    // the sheet view may be hidden while it loads, and the guide panel changes its width: fit the pages whenever the box resizes
    if (window.ResizeObserver) new ResizeObserver(() => fitHtmlPages()).observe(box);
  }
  function fitHtmlPages() {
    document.querySelectorAll('.hpage').forEach(el => { const f = el.querySelector('.hframe'); if (f && f.offsetWidth) f.style.transform = `scale(${el.clientWidth / f.offsetWidth})`; });
  }
  window.addEventListener('resize', fitHtmlPages);
  window.addEventListener('beforeprint', () => document.querySelectorAll('.hframe').forEach(f => f.style.transform = 'none'));
  window.addEventListener('afterprint', fitHtmlPages);
  if (L.sheet && /\.html?$/i.test(L.sheet)) { loadSheet(); const a = $('pdfLink'); a.removeAttribute('download'); a.target = '_blank'; a.title = 'Open the student sheet in a new tab (print it from there)'; a.querySelector('button').textContent = '↗ Open sheet'; }
  function setMode(m) {
    closePop(true); mode = m; document.body.classList.toggle('sheetmode', m === 'sheet');
    $('modeSlides').classList.toggle('on', m !== 'sheet'); $('modeSheet').classList.toggle('on', m === 'sheet');
    $('slideBtns').style.display = m === 'sheet' ? 'none' : '';
    $('sheetBtns').style.display = m === 'sheet' ? '' : 'none';
    if (m === 'sheet') { notesEl.style.display = 'none'; loadSheet().then(() => { fitHtmlPages(); updateSheetCount(); renderGuide(); }); }
    else show(cur);
    renderGuide(); store('mode', m);
  }
  $('modeBtn').onclick = () => setMode(mode === 'sheet' ? 'slides' : 'sheet');
  $('modeSlides').onclick = () => setMode('slides'); $('modeSheet').onclick = () => setMode('sheet');
  if (L.sheet) $('pdfLink').href = L.sheet; else $('pdfLink').style.display = 'none';
  $('printBtn').onclick = () => { if (!sheetPages.length) return toast('The sheet is still loading.'); window.print(); };

  /* ---------- Guide D panel ---------- */
  // Shows, for the current slide: "This problem" (L.guideSlides[i]) then the notes for that part of the lesson
  // (L.guide[section]). "Whole guide" lists every part, with a link to the Guide D PDF.
  const G = L.guide || {}, GS = L.guideSlides || [];
  const ORDER = ['Title', 'Warm-up', 'Check', 'Learn', 'I Do', 'We Do', 'You Do', 'Exit', 'Sheet'];
  const PART = { Title: 'Lesson snapshot', Sheet: 'Student sheet' };
  let guideWhole = false;
  // sheet view: which problem the guide is showing (follows scrolling, or a click on a problem)
  const GP = L.guideProblems || {}, SMAP = L.sheetMap || [];
  let sheetQ = null;
  function sheetSpot(page, y) {               // y = fraction down the page; returns the map entry there (or the nearest)
    const on = SMAP.filter(m => m.p === page); if (!on.length) return null;
    const hit = on.filter(m => y >= m.t && y <= m.b);
    if (hit.length) return hit[0];
    return on.reduce((a, m) => Math.min(Math.abs(m.t - y), Math.abs(m.b - y)) < Math.min(Math.abs(a.t - y), Math.abs(a.b - y)) ? m : a);
  }
  function sheetSpotAt(cy, cx) {               // screen point -> map entry
    for (let i = 0; i < sheetPages.length; i++) {
      const r = sheetPages[i].el.getBoundingClientRect();
      if (cy >= r.top && cy <= r.bottom) {
        const y = (cy - r.top) / r.height, x = cx === undefined ? null : (cx - r.left) / r.width;
        if (x !== null) { const exact = SMAP.find(m => m.p === i && y >= m.t && y <= m.b && x >= m.l && x <= m.r); if (exact) return exact; }
        return sheetSpot(i, y);
      }
    }
    return null;
  }
  function stepSheetProblem(d) {
    if (!SMAP.length || !sheetPages.length) return;
    // the sheet's own reading order: page by page, then as the problems are numbered on the page (row by row, left to right)
    const order = SMAP.map((m, k) => k).sort((a, b) => SMAP[a].p - SMAP[b].p || a - b);
    let at = sheetQ ? order.findIndex(k => SMAP[k] === sheetQ) : -1;
    at = at === -1 ? (d > 0 ? 0 : order.length - 1) : Math.max(0, Math.min(order.length - 1, at + d));
    const m = SMAP[order[at]]; focusSheet(m);
    const f = document.querySelector('.sfocus'); if (f) f.scrollIntoView({ block: 'center', behavior: 'smooth' });
  }
  function focusSheet(m) {
    if (!m || (sheetQ && sheetQ.q === m.q && sheetQ.p === m.p && sheetQ.l === m.l)) return;
    sheetQ = m;
    document.querySelectorAll('.sfocus').forEach(x => x.remove());
    const pg = sheetPages[m.p]; if (!pg) return;
    const f = document.createElement('div'); f.className = 'sfocus';
    f.style.top = (m.t * 100) + '%'; f.style.height = ((m.b - m.t) * 100) + '%';
    f.style.left = (m.l * 100) + '%'; f.style.width = ((m.r - m.l) * 100) + '%';
    pg.el.appendChild(f); renderGuide();
  }
  function renderGuide() {
    if (!$('guide').classList.contains('open')) return;
    const link = L.guideUrl ? ` <a href="${L.guideUrl}" target="_blank" rel="noopener">Open the Guide D PDF ↗</a>` : '';
    const btn = `<button id="gWhole" class="gw">${guideWhole ? '◀ Back to this slide' : '📖 Whole guide'}</button>`;
    let html = '';
    if (guideWhole) {
      $('guideTitle').textContent = 'Guide D · whole lesson';
      html = ORDER.filter(k => G[k]).map(k => `<div class="gpart"><div class="gph">${PART[k] || k}</div>${G[k]}</div>`).join('');
    } else if (mode === 'sheet' && sheetQ && GP[sheetQ.q]) {
      const gq = GP[sheetQ.q];
      $('guideTitle').textContent = 'Guide D · Sheet page ' + (sheetQ.p + 1) + ' · ' + gq.label;
      if (gq.html) html += `<div class="gthis"><div class="gph">This problem: ${gq.label}</div>${gq.html}</div>`;
      if (G[gq.sec]) html += `<div class="gpart"><div class="gph">This part of the lesson: ${gq.sec}</div>${G[gq.sec]}</div>`;
      if (G.Sheet) html += `<div class="gpart"><div class="gph">Student sheet</div>${G.Sheet}</div>`;
    } else if (mode === 'sheet') {
      $('guideTitle').textContent = 'Guide D · Student sheet';
      html = (G.Sheet || '') + (G.Title ? `<div class="gpart"><div class="gph">Lesson snapshot</div>${G.Title}</div>` : '');
    } else {
      const sec = secOf(cur), mine = GS[cur] || '';
      $('guideTitle').textContent = 'Guide D · ' + (sec === 'Title' ? 'Lesson snapshot' : sec + ' · slide ' + (cur + 1));
      if (mine) html += `<div class="gthis"><div class="gph">This problem</div>${mine}</div>`;
      if (G[sec]) html += `<div class="gpart"><div class="gph">${sec === 'Title' ? 'Lesson snapshot' : 'This part of the lesson: ' + sec}</div>${G[sec]}</div>`;
    }
    // key teacher wording (anything in curly quotes) stands out in bold
    html = html.replace(/“([^”<]{2,300})”/g, '<b class="kw">“$1”</b>');
    // colour coding: misconceptions (Watch for) in red; ELL and Tier 2 / SPED access in orange
    html = html.replace(/<h4>(Watch for[^<]*)<\/h4>(\s*)<(p|ul)>/g, '<h4 class="cw">$1</h4>$2<$3 class="cw">')
               .replace(/<h4>((?:ELL|Tier 2|SPED)[^<]*)<\/h4>(\s*)<(p|ul)>/g, '<h4 class="ca">$1</h4>$2<$3 class="ca">');
    $('guideBody').innerHTML = btn + (html || '<p>No Guide D notes for this slide.</p>');
    // this problem's tools: each button opens the tool already set up with the problem's numbers
    $('guideBody').querySelectorAll('.gtools').forEach(box => {
      let list = []; try { list = JSON.parse(box.dataset.tools || '[]'); } catch (e) { }
      box.innerHTML = '<span class="gtl">Tools:</span>';
      list.forEach(cfg => {
        const T = (window.AwsajPlayer || {}).TOOLS || {}, t = T[cfg.k], b = document.createElement('button');
        b.className = 'gtb'; b.textContent = cfg.label || (t ? t[0] : cfg.k);
        if (t) b.onclick = () => t[1](cfg); else { b.disabled = true; b.title = 'Coming soon'; }
        box.appendChild(b);
      });
    });
    $('gWhole').onclick = () => { guideWhole = !guideWhole; renderGuide(); $('guideBody').scrollTop = 0; };
    applyGuidePick(false);
    $('guideSrc').innerHTML = (L.guideSrc || '') + link;
  }
  function toggleGuide(on) {
    const g = $('guide'); const open = on === undefined ? !g.classList.contains('open') : on;
    g.classList.toggle('open', open); document.body.classList.toggle('guideopen', open); store('guideOpen', open); fit(); renderGuide();
  }
  $('guideBtn').onclick = () => toggleGuide(); $('guideX').onclick = () => toggleGuide(false);
  if (!Object.keys(G).length && !GS.some(Boolean)) $('guideBtn').style.display = 'none';

  /* ---------- feedback ---------- */
  const QKEY = 'awsaj_feedback_queue';
  const queue = () => { try { return JSON.parse(localStorage.getItem(QKEY) || '[]'); } catch (e) { return []; } };
  const setQueue = q => { try { localStorage.setItem(QKEY, JSON.stringify(q)); } catch (e) { } updateFbCount(); };
  function trkAuth() { try { return JSON.parse(localStorage.getItem('awsaj_trk') || 'null') || {}; } catch (e) { return {}; } }
  function where() {
    if (mode === 'sheet') { const p = visiblePage(); return { view: 'sheet', page: p + 1, label: `Student sheet · page ${p + 1} of ${sheetPages.length || '?'}` }; }
    return { view: 'slide', slide: cur + 1, section: secOf(cur), label: `Slide ${cur + 1} of ${slides.length} · ${secOf(cur)}` };
  }
  async function sendOne(item) {
    const a = trkAuth(); const h = { 'content-type': 'application/json' };
    if (a.token) h.authorization = 'Bearer ' + a.token;
    const r = await fetch(TRACKER + '/api/feedback', { method: 'POST', headers: h, body: JSON.stringify(item) });
    if (!r.ok) throw new Error('tracker ' + r.status);
  }
  async function flush() {
    const q = queue(); if (!q.length) return;
    const left = [];
    for (const it of q) { try { await sendOne(it); } catch (e) { left.push(it); } }
    setQueue(left);
  }
  function updateFbCount() {
    const n = queue().filter(x => x.lesson === L.id).length;
    $('fbCt').innerHTML = n ? `<span class="badge-ct" title="Notes waiting to be sent from this device">${n}</span>` : '';
  }
  let fbWhere = null;
  function openFb() {
    fbWhere = where(); const a = trkAuth();
    $('fbWhere').textContent = (L.gradeName || L.grade || '') + ' · ' + (L.title || '') + ' · ' + fbWhere.label;
    $('fbNameRow').style.display = a.teacher ? 'none' : '';
    $('fbMsg').textContent = ''; $('fbMsg').className = 'msg'; $('fbText').value = '';
    $('fbm').classList.add('open'); setTimeout(() => $('fbText').focus(), 50);
  }
  $('fbBtn').onclick = openFb;
  $('fbCancel').onclick = () => $('fbm').classList.remove('open');
  $('fbSend').onclick = async () => {
    const note = $('fbText').value.trim();
    if (!note) { $('fbMsg').textContent = 'Please write your note first.'; $('fbMsg').className = 'msg err'; return; }
    const a = trkAuth();
    const item = Object.assign({ lesson: L.id, grade: L.grade, title: L.title, kind: $('fbKind').value, note,
      name: a.teacher ? (a.teacher.name || a.teacher.email || '') : $('fbName').value.trim(), at: new Date().toISOString(), url: location.pathname }, fbWhere);
    try { await sendOne(item); $('fbm').classList.remove('open'); toast('Thank you. Your feedback was sent.'); }
    catch (e) { setQueue(queue().concat([item])); $('fbm').classList.remove('open'); toast('Saved on this device. It will be sent when the site can take it.'); }
  };
  updateFbCount(); flush().catch(() => { });

  function fitSvgs(root) {
    root.querySelectorAll('section svg[width][height], #ydpop svg[width][height]').forEach(sv => {
      const cs = getComputedStyle(sv), mw = parseFloat(cs.maxWidth), mh = parseFloat(cs.maxHeight);
      const w = +sv.getAttribute('width'), h = +sv.getAttribute('height');
      if (!w || !h || !(mw > 0) || !(mh > 0) || sv.parentElement.closest('svg')) return;
      const k = Math.min(mw / w, mh / h); sv.style.width = (w * k) + 'px'; sv.style.height = (h * k) + 'px';
    });
  }

  /* ---------- keys ---------- */
  document.addEventListener('keydown', e => {
    if (['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) return;
    if ($('fbm').classList.contains('open')) { if (e.key === 'Escape') $('fbm').classList.remove('open'); return; }
    // all four arrows move through the problems in the student sheet's order (→ ↓ next, ← ↑ back), pen on or off;
    // a slide with no problems moves to the next or last slide. Space, Page Up and Page Down still move a slide or page.
    if (['ArrowRight', 'ArrowDown'].includes(e.key)) { e.preventDefault(); arrowStep(1); }
    else if (['ArrowLeft', 'ArrowUp'].includes(e.key)) { e.preventDefault(); arrowStep(-1); }
    else if (['PageDown', ' '].includes(e.key)) { e.preventDefault(); $('next').click(); }
    else if (e.key === 'PageUp') $('prev').click();
    else if (e.key === 'p') setTool('pen'); else if (e.key === 'h') setTool('hl'); else if (e.key === 'e') setTool('eraser');
    else if (e.key === 'Escape') { if (!closePop()) setTool('point'); }
    else if (e.key === 'Enter' && mode === 'slides' && popTpl().length) { e.preventDefault(); $('pkBig').click(); } else if (e.key === 'n' && mode === 'slides') $('notesBtn').click();
    else if (e.key === 'f') $('fs').click(); else if (e.key === 'a' && mode === 'slides') $('ansBtn').click();
    else if (e.key === 's') $('modeBtn').click(); else if (e.key === 'g') toggleGuide(); else if (e.key === 'k') openFb();
    else if (e.key === 'z' && (e.ctrlKey || e.metaKey)) $('undo').click();
    else if (e.key === '[') setSize(size - 1); else if (e.key === ']') setSize(size + 1);
  });

  const start = parseInt((location.hash.match(/slide=(\d+)/) || [])[1] || load('pos', 0), 10) || 0;
  // drawn (svg) pictures: scale each one up to fill its picture area on the slide, keeping its shape
  fitSvgs(document.querySelector('#stage'));
  show(/slide=/.test(location.hash) ? start - 1 : start);
  if (load('guideOpen', true) && $('guideBtn').style.display !== 'none') toggleGuide(true);   // open by default
  if (/sheet/.test(location.hash) || (!/slides/.test(location.hash) && load('mode', 'slides') === 'sheet')) setMode('sheet');
})();
