/* Magic pen tools for the lesson player (Tim, 27 Nov): two extra pen modes, in the Slides and the Student sheet views,
   with a finger, a stylus (Promethean board) or a mouse.
   🪄 Magic colour: tap a part of a picture (a rod, a cube, a square of a hundred flat, a counter, a fraction part, a bar
      segment, a shape) and it fills with the chosen colour (6 colours). Tap it again with the same colour to clear it.
      Only the smallest shape under the finger is coloured, never text or the page.
   ✨ Magic answer: tap an empty answer box (a write-in box, a number-track box, a choice) and its answer appears in it;
      tap it again to hide it. Choices: the correct one(s) get a ring.
   Both are overlays on the page on screen (the lesson files never change). Clear (🗑) removes them from the slide or
   sheet page at once (no question, Tim 6 Dec); Undo (↶) takes back the last mark, eraser drag or Clear, Redo (↷) does it
   again: one history with the pen (player.js P.hist). Nothing is saved.
   Answers come from the page itself: the sheet's data-an on its boxes (render_sheet2.annotate_answers), otherwise the
   problem's answer on the slides (the "Answer:" line, the answer slides, LESSON.warm4), matched to the problem's boxes
   in order (the same rule as annotate_answers). Loaded by player.js; window.AwsajMagic.audit() counts the coverage. */
(function () {
  'use strict';
  const P = window.AwsajPlayer;
  if (!P || window.AwsajMagic) return;
  const L = window.LESSON || {};
  const $ = id => document.getElementById(id);
  const COLORS = [['#E53935', 'Red'], ['#FB8C00', 'Orange'], ['#FDD835', 'Yellow'], ['#43A047', 'Green'], ['#1E88E5', 'Blue'], ['#D81B60', 'Pink']];
  const ANS = '#6A1B9A';                     // the answers' colour: not a pen colour, not a magic colour
  const TOOL_WORDS = '.wyt .wy-eqn, .wyt .dm-card';      // a kit tool's equation and its step's words
  const PROB_SEL = '.wcell, .acell, .ccell, .ylist > li, .ecell';
  const SHAPES = 'rect,circle,ellipse,polygon,path';
  let mode = null;                           // null, 'color' or 'answer'
  let col = (() => { try { const c = localStorage.getItem('awsajPlayer:magicColor'); return COLORS.some(x => x[0] === c) ? c : COLORS[0][0]; } catch (e) { return COLORS[0][0]; } })();
  // Transparency (Tim, 5 Dec, night): 0 to 90 % (was 80; the pen's range since layout C), remembered on this device; 0 is a solid fill, as before
  const T_MAX = 90;               // the same Transparency range as the pen (Tim, 6 Dec, layout C)
  let trans = (() => { try { const v = localStorage.getItem('awsajPlayer:magicT'); return v === null || isNaN(+v) ? 0 : Math.max(0, Math.min(T_MAX, +v)); } catch (e) { return 0; } })();
  const alpha = () => Math.round((1 - trans / 100) * 100) / 100;
  function setTrans(v) { trans = Math.max(0, Math.min(T_MAX, Math.round(+v) || 0)); try { localStorage.setItem('awsajPlayer:magicT', String(trans)); } catch (e) { } }
  const rgba = (c, a) => { const n = parseInt(c.slice(1), 16); return `rgba(${n >> 16 & 255},${n >> 8 & 255},${n & 255},${a})`; };
  const toast = t => { try { P.nav.toast(t); } catch (e) { } };
  const pmode = () => { try { return P.nav.mode(); } catch (e) { return document.body.classList.contains('sheetmode') ? 'sheet' : 'slides'; } };
  const slides = [...document.querySelectorAll('#stage section')];

  /* ---------- marks (the same CSS on the page and inside each sheet page's frame) ---------- */
  // the answer is showing here: the digits show in their boxes, and a decimal box fills in its one point and puts the spare rings away (0.009 never reads 0 0 0 9)
  const DOTS = ':is(.wcell.wshow,:is(section,.wcell,.acell,.ccell,.ecell,li,.ypi)[data-mg-rev="1"],.ylist.ans li:not(:has(.stephide)),.acell:not(:has(.stephide)),.ccell:has(.aval):not(:has(.stephide)),section:has(>.answer:not([hidden])))';
  const MARK_CSS = `.mg-host{position:relative!important}
.mg-a{position:absolute;left:0;top:0;right:0;bottom:0;display:flex;align-items:center;justify-content:center;font-family:Andika,'Comic Sans MS',sans-serif;font-weight:700;color:${ANS};white-space:nowrap;pointer-events:none;line-height:1;z-index:3;overflow:visible}
[data-mg-red] .mg-a{color:#c62828}:is(section,.wcell,.acell,.ccell,.ecell,li)[data-mg-rev="1"] .jbox .kd.ans{visibility:visible}#stage .ansoff .jbox .kd.ans{visibility:hidden}${DOTS} .jbox .kd.ans{visibility:visible}${DOTS} .jbox>.jp.ans::after{background:#c62828;border-color:#c62828}${DOTS} .jbox>.jp:not(.ans)::after{visibility:hidden}#stage .ansoff .jbox>.jp.ans::after{background:#fff;border-color:#333}#stage .ansoff .jbox>.jp::after{visibility:visible}#stage .ansoff aw-why{--why:hidden}.answer .lpoff{display:none}[data-mg-red] svg [data-mg="txt"]{fill:#c62828}
.wcell.wshow .mga{visibility:visible}
.mg-fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.02;font-size:.78em;margin:0 .12em;text-align:center}.mg-fr>span{padding:0 .1em}.mg-fr>span+span{border-top:.08em solid currentColor}
.mg-a.inl{position:static;display:inline-block;margin-left:.25em;font-size:1em}
.mg-a.blank{background:rgba(255,255,255,.85);border-radius:4px}
.mg-circ{position:relative!important}
#stage .spick.mg-pick,#stage .sch.mg-pick{border-color:${ANS}!important;box-shadow:0 0 0 3px ${ANS}}
#stage :is([data-mg-red],.wcell) .spick.mg-pick,#stage :is([data-mg-red],.wcell) .sch.mg-pick{border-color:#c62828!important;box-shadow:0 0 0 4px #c62828}
#stage .mg-out{text-decoration:line-through;text-decoration-color:#c62828;text-decoration-thickness:.12em}
#stage .mg-hid{visibility:hidden!important}
/* Check and Warm-up boxes with the answer already in the page: a ring (ringa: drawn, ringb and mgr, mgq: round a choice) or words (mgb) that Show answer shows */
:is(.ccell:has(.mg-note),.ccell[data-mg-rev="1"],section[data-mg-rev="1"],.wcell.wshow,:is(.ccell,.acell):has(.aval:not(.stephide))) .ringa{visibility:visible}
:is(.ccell:has(.mg-note),.ccell[data-mg-rev="1"],section[data-mg-rev="1"],.wcell.wshow,:is(.ccell,.acell):has(.aval:not(.stephide))) .ringb{box-shadow:0 0 0 5px #C62828}
.mgr,.mgq{padding:0 .25em;border-radius:.4em;white-space:nowrap}
[data-mg-rev="1"] .mgr,.ccell:not(:has(.stephide)) .mgq{box-shadow:0 0 0 4px #c62828}
:is(.acell,.ccell):has(.stephide) .mgb{visibility:hidden}
#stage .wline:has(.mg-word){line-height:1!important;height:auto!important;width:auto!important;min-width:5em;padding:0 .3em;text-align:center}
#stage .mg-word{display:inline-block;color:#c62828;font-weight:700;line-height:1.15;white-space:nowrap}
#stage svg rect.mg-pick{stroke:${ANS}!important;stroke-width:6!important}
#stage [data-mg-red] svg rect.mg-pick{stroke:#c62828!important}
.mg-circ::after{content:'';position:absolute;left:-12px;top:-10px;right:-12px;bottom:-10px;border:4px solid ${ANS};border-radius:50%;pointer-events:none;z-index:3}
.mg-one{border-radius:.25em;outline:5px solid #c62828;outline-offset:.06em;white-space:nowrap}
.mg-blank{display:inline-block;position:relative}
.mg-note{font-family:Andika,'Comic Sans MS',sans-serif;font-weight:700;color:${ANS};margin-top:.3em;font-size:.95em}
.mg-tx{border-radius:.18em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.mg-tx[data-mg-tx=word]{padding:0 .06em;margin:0 -.06em}`;
  function addCss(doc) {
    if (!doc || doc.getElementById('mgMarkCss')) return;
    const s = doc.createElement('style'); s.id = 'mgMarkCss'; s.textContent = MARK_CSS; (doc.head || doc.documentElement).appendChild(s);
  }
  addCss(document);

  /* ---------- toolbar: 🪄 and ✨ after Clear, the same two on the big touch palette, colours above the 🪄 ---------- */
  const LU = n => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';     // Lucide (vendor/lucide.js)
  const bar = $('bar'), clr = $('clear');
  const bc = document.createElement('button'); bc.id = 'mgColor'; bc.className = 'mgb'; bc.title = 'Magic color: tap part of a picture, a number, a box or a word to color it in (M)';
  bc.innerHTML = LU('paintbrush') + '<i class="mgdot"></i>';
  const ba = document.createElement('button'); ba.id = 'mgAns'; ba.className = 'mgb'; ba.title = 'Magic answer: tap an empty answer box to show its answer';
  ba.innerHTML = LU('scan-eye');
  if (clr && clr.parentNode) { clr.after(bc); bc.after(ba); } else if (bar) { bar.appendChild(bc); bar.appendChild(ba); }
  const palBox = document.createElement('div'); palBox.id = 'mgPal';
  palBox.innerHTML = COLORS.map(([c, n]) => `<button data-mgc="${c}" title="${n}" style="--c:${c}"><i></i></button>`).join('');
  document.body.appendChild(palBox);
  const pen = $('penpal');
  if (pen) pen.insertAdjacentHTML('beforeend', `<button data-mg="color" title="Magic color (M)">${LU('paintbrush')}</button><button data-mg="answer" title="Magic answer">${LU('scan-eye')}</button>` +
    COLORS.map(([c, n]) => `<button class="mgsw" data-mgc="${c}" title="${n}" style="--c:${c}"><i></i></button>`).join(''));

  function sync() {
    document.body.classList.toggle('mg-on', !!mode);
    document.body.classList.toggle('mg-color', mode === 'color');
    document.body.classList.toggle('mg-answer', mode === 'answer');
    bc.classList.toggle('on', mode === 'color'); ba.classList.toggle('on', mode === 'answer');
    bc.style.setProperty('--c', col);
    document.querySelectorAll('[data-mg]').forEach(b => { if (b.tagName === 'BUTTON') b.classList.toggle('on', b.dataset.mg === mode); });
    document.querySelectorAll('[data-mgc]').forEach(b => b.classList.toggle('on', b.dataset.mgc === col));
    // while a magic tool is on, the pointer button is not the one lit
    document.querySelectorAll('#bar [data-tool="point"], #penpal [data-p="point"]').forEach(b => { if (mode) b.classList.remove('on'); });
    if (mode === 'color') placePal();
  }
  function placePal() {
    const r = bc.getBoundingClientRect();
    palBox.style.left = Math.max(4, Math.min(window.innerWidth - palBox.offsetWidth - 4, r.left + r.width / 2 - palBox.offsetWidth / 2)) + 'px';
  }
  // a lesson with only a sheet PDF (no sheet.html): its pages are pictures, so the magic pens are off on the sheet
  const pdfOnlySheet = () => !!L.sheet && !L.sheetHtml && !/\.html?$/i.test(L.sheet) && pmode() === 'sheet';
  function setMagic(m) {
    if (m === mode) m = null;
    // a PDF-only sheet: Magic answer is off; Magic color fills shapes printed on the page and shapes drawn with the pen (S13, Tim 10 Dec; item 7, 14 Dec)
    if (m === 'answer' && pdfOnlySheet()) { toast('Magic answer is off: this lesson\'s sheet is a PDF only.'); m = null; }
    if (m) { try { if (P.tool && P.tool() !== 'point') P.setTool('point'); } catch (e) { } }
    mode = m; sync();
    if (m === 'color') toast(pdfOnlySheet() ? 'Magic color: tap inside a shape on the page or one you drew with the pen. Tap it again to clear it.' : 'Magic color: tap part of a picture, a number, a box or a word. Tap it again to clear it.');
    if (m === 'answer') toast('Magic answer: tap an empty box to show its answer. Tap again to hide it.');
  }
  function off() { if (mode) { mode = null; sync(); try { if (P.setTool && P.tool && P.tool() === 'point') P.setTool('point'); } catch (e) { } } }
  bc.onclick = () => setMagic('color');
  ba.onclick = () => setMagic('answer');
  const pickCol = c => { col = c; try { localStorage.setItem('awsajPlayer:magicColor', c); } catch (e) { } if (mode !== 'color') setMagic('color'); else sync(); };
  palBox.addEventListener('click', e => { const b = e.target.closest('[data-mgc]'); if (b) pickCol(b.dataset.mgc); });
  if (pen) pen.addEventListener('click', e => {               // before the palette's own handler (it would set a pen tool)
    const b = e.target.closest('[data-mg], [data-mgc]'); if (!b) return;
    e.stopPropagation();
    if (b.dataset.mgc) pickCol(b.dataset.mgc); else setMagic(b.dataset.mg);
  }, true);
  // any pen tool, or the pointer, turns the magic off
  new MutationObserver(() => { if (mode && document.body.classList.contains('inking')) off(); }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
  document.addEventListener('click', e => { if (mode && e.target.closest && e.target.closest('#bar [data-tool="point"], #penpal [data-p="point"]')) setTimeout(off, 0); }, true);
  document.addEventListener('keydown', e => {
    if (e.target && /INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    if (e.key === 'Escape' && mode) { off(); }
    else if ((e.key === 'm' || e.key === 'M') && !e.ctrlKey && !e.metaKey && !e.altKey) setMagic(e.shiftKey ? 'answer' : 'color');
  }, true);
  window.addEventListener('resize', () => { if (mode === 'color') placePal(); });

  // the Both view (coach.js): the slide and the student sheet side by side
  const bothOn = () => document.documentElement.classList.contains('ly-both') && pmode() !== 'sheet';

  /* ---------- where a tap lands: the slide, the You Do pop-up, or a sheet page (inside its frame) ---------- */
  function locate(x, y) {
    const el = document.elementFromPoint(x, y); if (!el) return null;
    if (el.closest('#bar, #sbar, #sbMore, #coachRow, #coachPop, #coachPlan, #coachBarH, #penpal, #mgPal, .ap-ui, .rgb, .pm, .rgp-head, #guide, .panel, #ydhead, #fbm, #more, #notes, #toast, #manip')) return null;
    // the Regenerate pop-up over the PDF view (regenbtns.js): its problem card
    const rg = el.closest('#rgpop');
    if (rg) { const ri = rg.querySelector('.rgp-i'); return ri && ri.contains(el) ? { doc: document, x, y, el, kind: 'rg', root: ri } : null; }
    // the steps view (probsteps.js), in place or in its pop-up (also over the sheet): Magic color on its picture
    const ps = el.closest('.ps-layer');
    // Magic color anywhere on the step (its picture, the problem's words and boxes), not on its buttons
    if (ps) return !el.closest('.ps-head, .ps-ctl, button') ? { doc: document, x, y, el, kind: 'steps', root: ps } : null;
    if (pmode() === 'sheet' || el.closest('#sheet .spage')) {      // the PDF view, or the sheet beside the slide (Both)
      const pg = el.closest('#sheet .spage'); if (!pg) return null;
      const fr = pg.querySelector('iframe.hframe'); if (!fr || !fr.contentDocument) return null;
      const r = fr.getBoundingClientRect(); if (!r.width) return null;
      const lx = (x - r.left) * fr.offsetWidth / r.width, ly = (y - r.top) * fr.offsetHeight / r.height;
      const d = fr.contentDocument, t = d.elementFromPoint(lx, ly); if (!t) return null;
      addCss(d);
      return { doc: d, x: lx, y: ly, el: t, kind: 'sheet', page: [...document.querySelectorAll('#sheet .spage')].indexOf(pg), root: d.body };
    }
    const pop = el.closest('#ydpop');
    if (pop && !pop.hidden) return { doc: document, x, y, el, kind: 'pop', root: pop.querySelector('.ypi') || pop };
    const sec = el.closest('#stage section'); if (!sec || !sec.classList.contains('on')) return null;
    return { doc: document, x, y, el, kind: 'slide', root: sec };
  }
  const cur = () => { try { return P.nav.cur(); } catch (e) { return slides.findIndex(s => s.classList.contains('on')); } };
  const popIdx = () => { const m = (($('ydhead') || {}).textContent || '').match(/You Do (\d+) of/); return m ? +m[1] - 1 : -1; };
  const rgOpen = () => { const o = $('rgpop'); return o && !o.hidden ? o.querySelector('.rgp-i') : null; };

  /* ---------- taps: act on pointerup of a short press (a drag still scrolls the sheet) ----------
     Tim (14 Dec): on the board the wand only worked with a hard press. A light finger drifts a few pixels while it
     touches, and the browser took that drift as the start of a scroll: it cancelled the touch (pointercancel), so the
     tap never came. Now, while a magic tool is on, the browser does not scroll under it (touch-action:none in
     magic.css; a one-finger drag still scrolls what it is on, done here), a finger may drift up to TAP_TOUCH px, and a
     tap that just misses a thin line or a small number takes the nearest thing within NEAR px (touch and stylus). */
  const TAP_MOUSE = 16, TAP_TOUCH = 30, TAP_MS = 1500, NEAR = [10, 20];
  const UI_SEL = '#bar, #sbar, #sbMore, #coachRow, #coachPop, #coachPlan, #coachBarH, #penpal, #mgPal, .ap-ui, .rgb, .pm, .rgp-head, .ps-head';
  // player buttons and bars; a kit tool's picture is not one, even where the A+ layout docks the tool inside .ap-ui (Tim 14 Dec item 7)
  // (its equation and its step card too: Tim 23 Dec, the Magic pen works on every surface students see)
  const isUI = el => !!(el && el.closest && el.closest(UI_SEL)) && !el.closest('.wyt .wy-pic, ' + TOOL_WORDS);
  let down = null, swallow = null;
  // the box a one-finger drag scrolls (the Steps view, the You Do pop-up, the Regenerate pop-up); the slide and the
  // A+ sheet move with their own camera (aplus.js), so they are left to it
  function scroller(el) {
    for (let e = el; e && e !== document.body && e.nodeType === 1; e = e.parentElement) {
      if ((e.id === 'sheet' && !bothOn()) || e.id === 'wrap' || e.id === 'stage') return null;
      const cs = getComputedStyle(e);
      if (/(auto|scroll)/.test(cs.overflowY + cs.overflowX) && (e.scrollHeight > e.clientHeight + 2 || e.scrollWidth > e.clientWidth + 2)) return e;
    }
    return null;
  }
  window.addEventListener('pointerdown', e => {
    if (!e.isTrusted && document.body.classList.contains('mg-drag')) return;      // the press handed to a tool (toolDrag)
    if (!mode || e.button > 0) { down = null; return; }
    if (down && !e.isPrimary) return;                        // a second finger (or a palm) does not undo the first
    // where the finger really is (a touch can be "adjusted" onto a nearby button: e.target may be that button)
    const at = document.elementFromPoint(e.clientX, e.clientY);
    if (!at || isUI(at)) { down = null; return; }
    down = { id: e.pointerId, type: e.pointerType, x: e.clientX, y: e.clientY, lx: e.clientX, ly: e.clientY, t: performance.now(), drag: false, sc: e.pointerType === 'mouse' ? null : scroller(at) };
  }, true);
  window.addEventListener('pointermove', e => {
    if (!mode || !down || e.pointerId !== down.id) return;
    const tol = down.type === 'mouse' ? TAP_MOUSE : TAP_TOUCH;
    if (!down.drag && Math.hypot(e.clientX - down.x, e.clientY - down.y) > tol) { down.drag = true; toolDrag(down, e); }
    if (down.drag && down.sc && !down.tool) { down.sc.scrollTop -= e.clientY - down.ly; down.sc.scrollLeft -= e.clientX - down.lx; }
    down.lx = e.clientX; down.ly = e.clientY;
  }, true);
  window.addEventListener('pointercancel', e => { if (down && e.pointerId === down.id) down = null; }, true);
  // a drag that starts on a tool's picture is the tool's own: its pieces move with the Magic pen on too (a tap colors them).
  // The press was held back from the tool (tk.js) until it was clear that it is a drag, so it is given to the tool now
  function toolDrag(d, e) {
    const el = document.elementFromPoint(d.x, d.y); if (!el || !el.closest('.wyt .wy-svg')) return;
    document.body.classList.add('mg-drag');
    el.dispatchEvent(new PointerEvent('pointerdown', { bubbles: true, cancelable: true, composed: true, pointerId: d.id, pointerType: d.type, isPrimary: true, button: 0, buttons: 1, clientX: d.x, clientY: d.y, view: window }));
    d.tool = true;
  }
  const dragEnd = () => { if (document.body.classList.contains('mg-drag')) setTimeout(() => document.body.classList.remove('mg-drag'), 0); };
  window.addEventListener('pointerup', dragEnd, true); window.addEventListener('pointercancel', dragEnd, true);
  // a tap with the wand on a tool's picture does not pick its part (no focus frame round it)
  window.addEventListener('mousedown', e => { if (mode === 'color' && e.target.closest && e.target.closest('.wyt .wy-svg')) e.preventDefault(); }, true);
  // no long-press menu under the wand (a slow, firm tap on a touch board is a long press)
  window.addEventListener('contextmenu', e => { if (mode && e.pointerType !== 'mouse' && !isUI(e.target)) e.preventDefault(); }, true);
  window.addEventListener('pointerup', e => {
    if (!mode || !down || e.pointerId !== down.id) return;
    const d = down; down = null;
    const tol = d.type === 'mouse' ? TAP_MOUSE : TAP_TOUCH;
    if (d.drag || Math.hypot(e.clientX - d.x, e.clientY - d.y) > tol || performance.now() - d.t > TAP_MS) return;
    // the tap is where the finger first touched (a light touch drifts as it lifts)
    const x0 = d.type === 'mouse' ? e.clientX : d.x, y0 = d.type === 'mouse' ? e.clientY : d.y;
    const r0 = tapAt(x0, y0);
    if (r0 === true) { swallow = { t: performance.now(), x: x0, y: y0 }; return; }
    if (d.type === 'mouse') return;
    // just missed: the nearest thing around the tap (rings of 8 points), as a finger is wider than a thin line
    for (const r of NEAR) for (let k = 0; k < 8; k++) {
      const a = k * Math.PI / 4, x = x0 + r * Math.cos(a), y = y0 + r * Math.sin(a);
      const at = document.elementFromPoint(x, y); if (!at || isUI(at)) continue;
      if (tapAt(x, y, true) === true) { swallow = { t: performance.now(), x: x0, y: y0 }; return; }
    }
  }, true);
  // one tap at (x, y): true when it coloured or revealed something, 'stop' on a kit tool's window with nothing to colour. near: a try around a missed tap (no pen-shape fill,
  // which is a whole area and would fill from the wrong place)
  function tapAt(x, y, near) {
    // a kit tool window (lessons/player/tk): the colour belongs to the tool's part (stable id), so it survives redraws
    if (mode === 'color') {
      const at = document.elementFromPoint(x, y), w = at && at.closest && at.closest('.wyt');
      if (w && w._tk) return toolTap(w._tk, at, x, y, near) || (near ? false : 'stop');   // a tap on the tool's own window does nothing else
      // S13: inside a closed shape the teacher drew with the pen (the slide's ink): that shape fills, under the ink
      if (!near) {
        let inked = false;
        try { inked = !!(P.inkApi && P.inkApi.fillAt && !(at && at.closest && at.closest('#bar, #sbar, #penpal, #mgPal, .ap-ui, #guide, .panel')) && P.inkApi.fillAt(x, y, col, alpha())); } catch (err) { console.warn('magic ink', err); }
        if (inked) return true;
      }
    }
    const ctx = locate(x, y); if (!ctx) return false;
    let done = false;
    try { done = mode === 'color' ? colorAt(ctx) : answerAt(ctx); } catch (err) { console.warn('magic', err); }
    return !!done;
  }
  // the click after a handled tap does not also pick a problem, open the pop-up or press a button it was snapped to
  window.addEventListener('click', e => {
    if (!mode || !swallow || performance.now() - swallow.t > 700) return;
    const near = Math.hypot(e.clientX - swallow.x, e.clientY - swallow.y) < 48;
    if (near || !isUI(e.target)) { e.stopPropagation(); e.preventDefault(); }
  }, true);

  /* ---------- history (Undo and Redo): the player's one history for the pen and the Magic pen (player.js P.hist) ---------- */
  // push(ctx, live, undo, redo): live() says the mark's page or pop-up is still there
  function push(ctx, live, undo, redo) { try { P.hist.push(undo, redo, live); } catch (e) { } }
  const stepsOpen = () => { try { return !!(window.AwsajSteps && window.AwsajSteps.state().open); } catch (e) { return false; } };
  const isClear = e => e.target && e.target.closest && e.target.closest('#clear');
  // Clear: the player clears its ink in this same click, then the marks go too (no question; Undo brings both back)
  window.addEventListener('click', e => { if (isClear(e)) { clearHere(); clearTools(); } }, false);
  function visiblePage() {
    const pages = [...document.querySelectorAll('#sheet .spage')], box = $('sheet').getBoundingClientRect(), mid = box.top + box.height / 3;
    let best = 0, bd = 1e9;
    pages.forEach((pg, i) => { const r = pg.getBoundingClientRect(); const d = r.top <= mid && r.bottom >= mid ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid)); if (d < bd) { bd = d; best = i; } });
    return pages[best];
  }
  function clearHere() {
    let root;
    // the steps view is open: Clear wipes the step shown now only (its colors; the player wipes its ink)
    const ps = stepsOpen() && document.querySelector('.ps-layer');
    if (ps) { clearAndRemember(ps); return; }
    const rg = rgOpen(); if (rg) { clearAndRemember(rg); return; }
    if (pmode() === 'sheet') { const pg = visiblePage(), fr = pg && pg.querySelector('iframe.hframe'); root = fr && fr.contentDocument && fr.contentDocument.body; }
    else { const pop = $('ydpop'); root = pop && !pop.hidden ? pop : slides[cur()]; }
    if (root) clearAndRemember(root);
    if (bothOn()) { const pg = visiblePage(), fr = pg && pg.querySelector('iframe.hframe'), b = fr && fr.contentDocument && fr.contentDocument.body; if (b) clearAndRemember(b); }
  }
  function clearAndRemember(root) {
    const u = clearMarks(root); if (!u) return;
    push(null, () => root.isConnected, u.undo, () => clearMarks(root));
  }
  // every mark in root goes; returns { undo } to put them all back (null: there was none)
  function clearMarks(root) {
    const U = [];
    moreRoots(root).forEach(m => { const c = clearMarks(m); if (c) U.push(c.undo); });
    root.querySelectorAll('[data-mg-fill]').forEach(m => { const c = m.getAttribute('data-mg-c'), a = +m.getAttribute('data-mg-a') || 1; unfill(m); U.push(() => fill(m, c, a)); });
    root.querySelectorAll('[data-mg-on]').forEach(m => U.push(hideSlotU(m)));
    const gone = detach([...root.querySelectorAll('[data-mg="cell"], [data-mg="txt"], [data-mg="note"]')]); if (gone.length) U.push(() => reattach(gone));
    const circ = [...root.querySelectorAll('.mg-circ')].filter(x => !x.classList.contains('mg-tok')); circ.forEach(x => x.classList.remove('mg-circ')); if (circ.length) U.push(() => circ.forEach(x => x.classList.add('mg-circ')));
    root.querySelectorAll('.mg-tok, .mg-tx').forEach(m => { const host = m.parentNode; unwrap(m); U.push(() => rewrapEl(host, m)); });
    root.querySelectorAll('[data-mg-bg]').forEach(m => { const c = m.getAttribute('data-mg-c'), a = +m.getAttribute('data-mg-a'); unbox(m); U.push(() => box(m, c, a)); });
    return U.length ? { undo: () => U.slice().reverse().forEach(f => { try { f(); } catch (e) { } }) } : null;
  }
  // take nodes out, and put them back where they were (in reverse, so neighbours find their place)
  function detach(nodes) { const rec = nodes.filter(n => n && n.parentNode).map(n => ({ n, p: n.parentNode, nx: n.nextSibling })); rec.forEach(r => r.n.remove()); return rec; }
  function reattach(rec) { for (let i = rec.length - 1; i >= 0; i--) { const r = rec[i]; if (!r.n.isConnected) r.p.insertBefore(r.n, r.nx && r.nx.parentNode === r.p ? r.nx : null); } }
  // hide a shown answer; returns the undo (its marks back as they were)
  function hideSlotU(slot) {
    const mg = slot._mg, nodes = [].concat(mg || []).concat(slot.querySelectorAll ? [...slot.querySelectorAll('.mg-a')] : []);
    if (slot.nextSibling && slot.nextSibling.dataset && slot.nextSibling.dataset.mg === 'txt') nodes.push(slot.nextSibling);
    slot.removeAttribute('data-mg-on'); slot._mg = null;
    const rec = detach([...new Set(nodes)]);
    return () => { reattach(rec); slot.setAttribute('data-mg-on', '1'); slot._mg = mg; };
  }
  const setFill = (s, c, a) => { if (c) fill(s, c, a == null ? 1 : +a); else unfill(s); };
  const setBox = (e, c, a) => { if (c) box(e, c, +a); else unbox(e); };

  /* ---------- 🪄 magic colour ---------- */
  function outerSvg(el) {
    let s = el.closest && el.closest('svg'); if (!s) return null;
    for (let p = s.parentElement && s.parentElement.closest('svg'); p; p = p.parentElement && p.parentElement.closest('svg')) s = p;
    return s;
  }
  const inDefs = el => !!el.closest('defs, clipPath, mask, pattern, marker, symbol');
  function userPt(el, x, y) { const m = el.getScreenCTM(); if (!m) return null; const p = new DOMPoint(x, y).matrixTransform(m.inverse()); return { x: p.x, y: p.y }; }
  function hits(el, x, y) {
    const p = userPt(el, x, y); if (!p) return false;
    try { return el.isPointInFill(p) || el.isPointInStroke(p); } catch (e) { return false; }
  }
  // a part of a shape that a clip path hides is not there to tap (the shine of a thermometer's tube runs on, unseen, over its bulb)
  function cutAway(el, x, y) {
    for (let p = el; p && p.nodeType === 1 && p.tagName.toLowerCase() !== 'svg'; p = p.parentElement) {
      const m = /url\(["']?#([^"')]+)/.exec(p.getAttribute('clip-path') || p.style.clipPath || ''), c = m && p.ownerDocument.getElementById(m[1]);
      if (!c || c.getAttribute('clipPathUnits') === 'objectBoundingBox') continue;
      const q = userPt(p, x, y), sh = [...c.children].filter(k => k.isPointInFill && !k.hasAttribute('transform'));
      if (!q || !sh.length || sh.length !== c.children.length || c.hasAttribute('transform')) continue;
      try { if (!sh.some(k => k.isPointInFill(q))) return true; } catch (e) { /* not drawn: leave it */ }
    }
    return false;
  }
  /* Magic color (Tim, 5 Dec, night): part of a picture (below), else a number or a word under the finger (a number's digits
     are coloured; a word gets a soft highlight, the whole word), else a box (an answer box, a write-in box, any small
     framed box: it is filled). Tap again with the same colour to clear it. */
  function colorAt(ctx) {
    if (colorPicture(ctx)) return true;
    return colorText(ctx) || colorBox(ctx);
  }
  // the shape under a tap on a problem's other picture: it lives in <aw-more>'s own tree (player.js)
  const inMore = ctx => { const m = ctx.el.matches && ctx.el.matches('aw-more') && ctx.el.shadowRoot, e = m && m.elementFromPoint(ctx.x, ctx.y); return e && m.contains(e) ? { ...ctx, el: e } : ctx; };
  const moreRoots = root => [...root.querySelectorAll('aw-more')].map(m => m.shadowRoot).filter(Boolean);
  function colorPicture(ctx) {
    ctx = inMore(ctx);
    const svg = outerSvg(ctx.el); if (!svg) return false;
    // a number or a word printed in the picture: its letters take the colour
    const tx = ctx.el.closest('text, tspan');
    if (tx && svg.contains(tx) && tx.textContent.trim() && !tx.dataset.mg && hitsBox(tx, ctx.x, ctx.y)) { toggleFill(ctx, tx); return true; }
    if (!ctx.tool && !(svg.getRootNode().host || svg).closest('#stage section, #ydpop, .page, .ps-layer, #rgpop')) return false;
    const sr = svg.getBoundingClientRect(), sa = sr.width * sr.height || 1;
    const all = [...svg.querySelectorAll(SHAPES)].filter(s => !inDefs(s) && !s.closest('[data-mgk="part"]') && (!ctx.tool || seen(s)));
    const real = all.filter(s => !s.dataset.mg);
    // every shape under the tap; the smallest one wins (a counter over its ten-frame square, a part under an outline)
    // S13: a part already coloured by a part fill (below) under the tap: tap it again to clear it, or recolour it
    const pf = [...svg.querySelectorAll('g[data-mgk="part"]')].reverse().find(m => m._hit && m._hit(ctx.x, ctx.y));
    if (pf) { togglePart(ctx, pf); return true; }
    let best = null, shine = null;
    for (let i = all.length - 1; i >= 0; i--) {
      const s = all[i];
      const r = s.getBoundingClientRect(), ar = r.width * r.height; if (!r.width && !r.height) continue;
      if (!hits(s, ctx.x, ctx.y) || cutAway(s, ctx.x, ctx.y)) continue;
      if (real.length >= 3 && ar >= 0.9 * sa) continue;      // a background panel behind the picture
      // a see-through shine on a tool's counter is not a part of its own
      // (nor is one straight stroke on a solid part: the vein of a leaf)
      if (ctx.tool && !best && (faint(s) || oneStroke(s))) { if (!shine) shine = s; continue; }
      if (!best || ar < best.ar * 0.98) best = { s, ar };
      if (solidAt(s, ctx.x, ctx.y)) break;                    // what lies under a solid shape cannot be seen (Tim 23 Dec: the dot under a counter)
    }
    if (!best && shine) best = { s: shine };
    if (!best) return false;
    partFill(ctx, svg, best.s, all);
    return true;
  }

  /* ---------- S13: fill only the closed part under the finger, inside its outline, the outline on top ----------
     The shape under the tap is often bigger than the part the teacher sees: a circle cut into slices by lines, a shape
     with a square grid drawn over it, a bar cut by lines. And an outline drawn last with no fill (fill="none") would be
     filled on top of everything, hiding the lines inside it. So: draw the picture's lines (every stroke: open lines and
     the outlines of unfilled shapes, plus the tapped shape's own outline) to a hidden canvas, flood from the tap inside
     the tapped shape up to those lines, and put that area in as a coloured picture under the lines (never over them).
     When the area is the whole shape and the shape has its own fill, the shape itself is filled, as before. */
  const PART_K = 2;                                  // the part's picture: 2 pixels for each screen pixel (sharp edges)
  // a tool's picture has unseen shapes too (the wide touch areas of its handles) and the pen's ink: never coloured
  const seen = s => { if (s.closest('.wy-ink') || s.dataset.mg) return false; const cs = cssOf(s); return cs.display !== 'none' && cs.visibility !== 'hidden' && (paints(cs, 'fill') || paints(cs, 'stroke')); };
  const oneStroke = s => /^path$/i.test(s.tagName) && /^\s*M[^a-zA-Z]+[LlHhVv][^a-zA-Z]+$/.test(s.getAttribute('d') || '');
  const faint = s => { const cs = cssOf(s); return !paints(cs, 'stroke') && (+cs.fillOpacity * +cs.opacity < 0.6 || /rgba\([^)]*,\s*0?\.[0-5]\d*\)$/.test(cs.fill)); };
  function solidAt(s, x, y) {
    const cs = cssOf(s); if (cs.fill === 'none' || /^rgba|^url/.test(cs.fill) || +cs.fillOpacity < 0.95 || +cs.opacity < 0.95 || cs.visibility === 'hidden' || cs.display === 'none') return false;
    for (let p = s.parentElement; p && p.tagName.toLowerCase() !== 'svg'; p = p.parentElement) if (+cssOf(p).opacity < 0.95) return false;
    const q = userPt(s, x, y); try { return !!q && s.isPointInFill(q); } catch (e) { return false; }
  }
  const cssOf = el => el.ownerDocument.defaultView.getComputedStyle(el);
  const paints = (cs, k) => cs[k] !== 'none' && !/rgba\([^)]*,\s*0\)$/.test(cs[k]) && +cs[k + 'Opacity'] > 0.05 && +cs.opacity > 0.05;
  const before = (a, b) => !!(a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING);
  // a line of the picture: anything drawn with a stroke. Tim (10 Dec, option B): the outline of a filled counter on a
  // plate is a line too, so only the open space tapped fills, not the whole plate under its counters.
  function isLine(el, s) {
    if (el === s) return true;
    const cs = cssOf(el); if (cs.display === 'none' || cs.visibility === 'hidden' || !paints(cs, 'stroke') || !(parseFloat(cs.strokeWidth) > 0)) return false;
    const t = el.tagName.toLowerCase();
    // an open curve is a drawing detail (the shine on a counter, a smile), not a cut: the part stays whole
    if (t === 'path') { const d = el.getAttribute('d') || ''; if (/[CcSsQqTtAa]/.test(d) && !/[Zz]\s*$/.test(d.trim())) return false; }
    return true;
  }
  // the picture drawn on a canvas, each element as role(el) says: 'line' (its stroke only), 'solid' (its fill only) or hidden
  function raster(svg, role, W, H) {
    const cl = svg.cloneNode(true), O = [...svg.querySelectorAll('*')], C = [...cl.querySelectorAll('*')];
    cl.setAttribute('width', W); cl.setAttribute('height', H); cl.removeAttribute('style'); cl.removeAttribute('class');
    cl.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
    if (!cl.getAttribute('viewBox')) { const r = svg.getBoundingClientRect(), m = svg.getScreenCTM(); if (m) cl.setAttribute('viewBox', `${-m.e + r.left} ${-m.f + r.top} ${r.width / m.a} ${r.height / m.d}`); }
    O.forEach((o, i) => {
      const c = C[i]; if (!c) return;
      const t = o.tagName.toLowerCase();
      if (/^(text|tspan|image|foreignobject|use|style|script)$/.test(t) || (o.dataset && o.dataset.mg)) { c.setAttribute('display', 'none'); return; }
      if (!/^(rect|circle|ellipse|polygon|polyline|line|path)$/.test(t) || inDefs(o)) return;
      const r = role(o), cs = cssOf(o);
      let st = 'opacity:1;fill-opacity:1;stroke-opacity:1;';
      if (r === 'line') st += `fill:none;stroke:#000;stroke-width:${cs.strokeWidth};stroke-linecap:${cs.strokeLinecap};stroke-linejoin:${cs.strokeLinejoin};stroke-dasharray:none;`;
      else if (r === 'solid') st += 'fill:#000;stroke:none;';
      else st = 'display:none;';
      c.setAttribute('style', st);
    });
    const url = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(new XMLSerializer().serializeToString(cl));
    return new Promise((ok, no) => {
      const im = new Image(); im.onload = () => {
        const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
        const g = cv.getContext('2d'); g.drawImage(im, 0, 0, W, H);
        const d = g.getImageData(0, 0, W, H).data, a = new Uint8ClampedArray(W * H);
        for (let i = 0; i < a.length; i++) a[i] = d[i * 4 + 3];
        ok(a);
      }; im.onerror = no; im.src = url;
    });
  }
  async function partFill(ctx, svg, s, all) {
    if (ctx.tool && s.isConnected) ctx.key0 = Object.assign(keyOf(ctx.tool, s), { el: s });
    const sr = svg.getBoundingClientRect(), W = Math.max(1, Math.round(sr.width * PART_K)), H = Math.max(1, Math.round(sr.height * PART_K));
    const sFilled = paints(cssOf(s), 'fill'), sb = s.getBoundingClientRect();
    // the lines that can cut the part: drawn after the tapped shape, or under it when it lets them show (no fill,
    // or a see-through fill: a grid drawn under a pale shape)
    const see = !sFilled || +cssOf(s).fillOpacity < 0.95 || +cssOf(s).opacity < 0.95;
    // where the colour goes: right after the filled part under the tap, with a copy of that part's outline on top; for
    // an outline with no fill, right after the filled shape under it, else first in the picture (under every line)
    let anchor = s;
    if (!sFilled) anchor = all.find(el => !(el.dataset && el.dataset.mg) && paints(cssOf(el), 'fill') && hits(el, ctx.x, ctx.y) && el.getBoundingClientRect().width * el.getBoundingClientRect().height <= sb.width * sb.height * 1.02)
      // an outline drawn on a bigger filled shape (the ring on a coin): right after that shape, or the colour lies under it, unseen
      || all.slice().reverse().find(el => !(el.dataset && el.dataset.mg) && before(el, s) && paints(cssOf(el), 'fill') && hits(el, ctx.x, ctx.y)) || null;
    // a solid shape drawn over that one hides it: the colour goes on the solid one (the bulb of a thermometer, over its red line)
    if (!sFilled && anchor) all.forEach(el => { if (!(el.dataset && el.dataset.mg) && before(anchor, el) && before(el, s) && solidAt(el, ctx.x, ctx.y)) anchor = el; });
    // a line under the solid shape the colour goes on is hidden by it (the rod under a bead): it cuts nothing
    const base = anchor && anchor !== s && solidAt(anchor, ctx.x, ctx.y) ? anchor : null;
    const lines = new Set(all.concat([...svg.querySelectorAll('line, polyline')]).filter(el => !inDefs(el) && !(el.dataset && el.dataset.mg) && isLine(el, s) && (el === s || (base ? before(base, el) : see || before(s, el)))));
    // the lines drawn over the colour: it can go under them, up to their middle (no white seam at the edge)
    const up = new Set([...lines].filter(el => el === s ? (anchor === s || !anchor || before(anchor, s)) : (!anchor || before(anchor, el))));
    // where the picture stands NOW, with sr: the page can move while the picture is read (a tool that lays itself out again)
    const par = anchor ? anchor.parentNode : svg, M = par.getScreenCTM && par.getScreenCTM();
    let inA, lnA, upA;
    try { [inA, lnA, upA] = await Promise.all([raster(svg, el => el === s ? 'solid' : null, W, H), raster(svg, el => lines.has(el) ? 'line' : null, W, H), raster(svg, el => up.has(el) ? 'line' : null, W, H)]); }
    catch (e) { toggleFill(ctx, s); return; }
    const tx = Math.round((ctx.x - sr.left) * PART_K), ty = Math.round((ctx.y - sr.top) * PART_K);
    // flood from the tap: inside the shape, not on a line (a tap on a line itself: the nearest open pixel)
    const open = i => inA[i] > 127 && lnA[i] < 128;
    let seed = -1;
    for (let r = 0; r <= 4 * PART_K && seed < 0; r++) for (let dy = -r; dy <= r && seed < 0; dy++) for (let dx = -r; dx <= r; dx++) {
      const x = tx + dx, y = ty + dy; if (x < 0 || y < 0 || x >= W || y >= H) continue;
      if (open(y * W + x)) { seed = y * W + x; break; }
    }
    if (seed < 0) { toggleFill(ctx, s); return; }
    const reg = new Uint8Array(W * H), st = [seed]; reg[seed] = 1; let n = 0, inside = 0;
    while (st.length) {
      const i = st.pop(), x = i % W; n++;
      if (x > 0 && !reg[i - 1] && open(i - 1)) { reg[i - 1] = 1; st.push(i - 1); }
      if (x < W - 1 && !reg[i + 1] && open(i + 1)) { reg[i + 1] = 1; st.push(i + 1); }
      if (i >= W && !reg[i - W] && open(i - W)) { reg[i - W] = 1; st.push(i - W); }
      if (i < W * (H - 1) && !reg[i + W] && open(i + W)) { reg[i + W] = 1; st.push(i + W); }
    }
    for (let i = 0; i < inA.length; i++) if (inA[i] > 127) inside++;
    let x0 = W, y0 = H, x1 = 0, y1 = 0;
    const box = i => { const x = i % W, y = (i - x) / W; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; };
    for (let i = 0; i < reg.length; i++) if (reg[i]) box(i);
    const whole = n >= 0.95 * inside;
    // a rod of squares (a ten in base ten: one long bar cut into 5 or more squares) is coloured whole, as before
    const long = Math.max(sb.width, sb.height) / Math.max(1, Math.min(sb.width, sb.height));
    const rw = (x1 - x0 + 1), rh = (y1 - y0 + 1), sq = rw / rh > 0.7 && rw / rh < 1.4;
    const rod = long >= 4 && sq && n <= 0.22 * inside;
    if ((whole || rod) && sFilled) { toggleFill(ctx, s); return; }
    // the colour: the area, grown under the lines drawn over it (up to 3 screen pixels), then 1 soft pixel at the edge
    for (let k = 0; k < 3 * PART_K; k++) {
      const add = [];
      for (let y = Math.max(0, y0 - 1); y <= Math.min(H - 1, y1 + 1); y++) for (let x = Math.max(0, x0 - 1); x <= Math.min(W - 1, x1 + 1); x++) {
        const i = y * W + x; if (reg[i] || upA[i] < 64 || inA[i] < 8) continue;
        // only while the line gets darker (towards its middle): never past it into the next part
        const up = j => reg[j] && upA[i] >= upA[j] - 8;
        if ((x > 0 && up(i - 1)) || (x < W - 1 && up(i + 1)) || (y > 0 && up(i - W)) || (y < H - 1 && up(i + W))) add.push(i);
      }
      if (!add.length) break;
      add.forEach(i => { reg[i] = 2; box(i); });
    }
    const bx = Math.max(0, x0 - 1), by = Math.max(0, y0 - 1), bw = Math.min(W - 1, x1 + 1) - bx + 1, bh = Math.min(H - 1, y1 + 1) - by + 1;
    const m = new Uint8ClampedArray(bw * bh);
    for (let y = 0; y < bh; y++) for (let x = 0; x < bw; x++) {
      const i = (y + by) * W + x + bx;
      if (reg[i]) { m[y * bw + x] = 255; continue; }
      if (inA[i] < 8) continue;
      const nb = (x + bx > 0 && reg[i - 1]) || (x + bx < W - 1 && reg[i + 1]) || (y + by > 0 && reg[i - W]) || (y + by < H - 1 && reg[i + W]);
      if (nb) m[y * bw + x] = Math.min(inA[i], 255 - lnA[i]);
    }
    const doc = svg.ownerDocument, NS = 'http://www.w3.org/2000/svg';
    if (!M || !par.isConnected) return;
    const gp = doc.createElementNS(NS, 'g'), im = doc.createElementNS(NS, 'image');
    gp.dataset.mg = 'cell'; gp.dataset.mgk = 'part'; gp.style.pointerEvents = 'none'; gp._base = s; gp.appendChild(im);
    gp._m = { m, bw, bh, im };
    const I = M.inverse();
    im.setAttribute('transform', `matrix(${I.a} ${I.b} ${I.c} ${I.d} ${I.e} ${I.f})`);
    im.setAttribute('x', sr.left + bx / PART_K); im.setAttribute('y', sr.top + by / PART_K);
    im.setAttribute('width', bw / PART_K); im.setAttribute('height', bh / PART_K); im.setAttribute('preserveAspectRatio', 'none');
    // the tapped part's own outline, drawn again over the colour (the outline stays on top)
    if (anchor === s && paints(cssOf(s), 'stroke')) {
      const o = s.cloneNode(false), cs = cssOf(s);
      ['id', 'class', 'data-mg-fill', 'data-mg-c', 'data-mg-a'].forEach(k => o.removeAttribute(k));
      o.setAttribute('style', `fill:none;stroke:${cs.stroke};stroke-width:${cs.strokeWidth};stroke-opacity:${cs.strokeOpacity};stroke-linejoin:${cs.strokeLinejoin};stroke-linecap:${cs.strokeLinecap};stroke-dasharray:${cs.strokeDasharray}`);
      gp.appendChild(o);
    }
    gp._hit = (x, y) => { const r = im.getBoundingClientRect(); if (!r.width) return false; const px = Math.floor((x - r.left) / r.width * bw), py = Math.floor((y - r.top) / r.height * bh); return px >= 0 && py >= 0 && px < bw && py < bh && m[py * bw + px] > 127; };
    paintPart(gp, col, alpha());
    if (ctx.tool) { toolPart(ctx, gp, s, anchor); return; }
    if (anchor) anchor.after(gp); else { const f = [...svg.children].find(c => !/^(defs|style|title|desc)$/i.test(c.tagName)); svg.insertBefore(gp, f || null); }
    const p2 = gp.parentNode, nx = gp.nextSibling;
    push(ctx, () => p2.isConnected, () => gp.remove(), () => { if (!gp.isConnected) p2.insertBefore(gp, nx && nx.parentNode === p2 ? nx : null); });
  }
  // gp: a part's group (its picture and its outline copy)
  function paintPart(gp, c, a) {
    const { m, bw, bh, im } = gp._m, cv = document.createElement('canvas'); cv.width = bw; cv.height = bh;
    const g = cv.getContext('2d'), d = g.createImageData(bw, bh), n = parseInt(c.slice(1), 16);
    for (let i = 0; i < m.length; i++) { if (!m[i]) continue; d.data[i * 4] = n >> 16 & 255; d.data[i * 4 + 1] = n >> 8 & 255; d.data[i * 4 + 2] = n & 255; d.data[i * 4 + 3] = Math.round(m[i] * a); }
    g.putImageData(d, 0, 0);
    im.setAttribute('href', cv.toDataURL()); gp.setAttribute('data-mg-c', c); gp.setAttribute('data-mg-a', a);
  }
  function togglePart(ctx, im) {
    if (ctx.tool) { toolToggle(ctx.tool, im._mk); return; }
    const was = im.getAttribute('data-mg-c'), wa = +im.getAttribute('data-mg-a'), par = im.parentNode, next = im.nextSibling;
    const gone = was === col, nc = col, na = alpha();
    const put = () => { if (!im.isConnected) par.insertBefore(im, next && next.parentNode === par ? next : null); };
    if (gone) im.remove(); else paintPart(im, nc, na);
    push(ctx, () => par.isConnected, () => { put(); paintPart(im, was, wa); }, () => { if (gone) im.remove(); else { put(); paintPart(im, nc, na); } });
  }
  function fill(s, c, a) {
    if (!s.hasAttribute('data-mg-fill')) s.setAttribute('data-mg-fill', s.getAttribute('style') || '');
    if (a == null) a = alpha();
    s.style.setProperty('fill', c, 'important'); s.style.setProperty('fill-opacity', String(a), 'important');
    s.setAttribute('data-mg-c', c); s.setAttribute('data-mg-a', a);
  }
  function unfill(s) {
    const o = s.getAttribute('data-mg-fill'); if (o === null) return;
    if (o) s.setAttribute('style', o); else s.removeAttribute('style');
    s.removeAttribute('data-mg-fill'); s.removeAttribute('data-mg-c'); s.removeAttribute('data-mg-a');
  }
  function toggleFill(ctx, s) {
    if (ctx.tool) {        // the tool may have drawn its picture again while the part was worked out: its name was taken first
      const key = s.isConnected ? keyOf(ctx.tool, s) : ctx.key0 && ctx.key0.el === s ? ctx.key0 : null;
      if (key) toolToggle(ctx.tool, { t: 'fill', key: Object.assign({}, key, { el: null }) }); return;
    }
    const was = s.getAttribute('data-mg-c'), wa = s.getAttribute('data-mg-a');
    if (was === col) unfill(s); else fill(s, col);
    const now = s.getAttribute('data-mg-c'), na = s.getAttribute('data-mg-a');
    push(ctx, () => s.isConnected, () => setFill(s, was, wa), () => setFill(s, now, na));
  }
  function hitsBox(el, x, y) { const r = el.getBoundingClientRect(); return hitsRect(r, x, y, 2); }
  const hitsRect = (b, x, y, p) => x >= b.left - p && x <= b.right + p && y >= b.top - p && y <= b.bottom + p;

  // ----- a number or a word: the run of digits (with a decimal point or a thousands comma inside it) or of letters -----
  const isD = ch => /[0-9]/.test(ch), isL = ch => /[A-Za-zÀ-ɏ؀-ۿ]/.test(ch);
  function caretAt(doc, x, y) {
    if (doc.caretRangeFromPoint) { const r = doc.caretRangeFromPoint(x, y); return r ? { node: r.startContainer, off: r.startOffset } : null; }
    if (doc.caretPositionFromPoint) { const p = doc.caretPositionFromPoint(x, y); return p ? { node: p.offsetNode, off: p.offset } : null; }
    return null;
  }
  const NO_TEXT = 'svg, script, style, template, button, input, textarea, select, .mg-a, .answer, .badge, .num, .ps-head';
  // the number or word under the tap: its text node, where it starts and ends in it, and if it is a number
  function wordAt(ctx) {
    const d = ctx.doc, c = caretAt(d, ctx.x, ctx.y); if (!c || !c.node || c.node.nodeType !== 3) return null;
    const n = c.node, t = n.data, par = n.parentNode;
    if (!par || par.closest(NO_TEXT) || !ctx.root.contains(n)) return null;
    // the character really under the finger (the caret is between two of them, or on the nearest one of the line)
    let i = -1; const r = d.createRange();
    for (const k of [c.off, c.off - 1]) {
      if (k < 0 || k >= t.length || !(isD(t[k]) || isL(t[k]))) continue;
      r.setStart(n, k); r.setEnd(n, k + 1);
      const b = r.getBoundingClientRect(); if (b.width && hitsRect(b, ctx.x, ctx.y, 3)) { i = k; break; }
    }
    if (i < 0) return null;
    const num = isD(t[i]), inRun = (k, ch) => num ? isD(ch) || (/[.,]/.test(ch) && isD(t[k - 1] || '') && isD(t[k + 1] || ''))
      : isL(ch) || (/['’-]/.test(ch) && isL(t[k - 1] || '') && isL(t[k + 1] || ''));
    let a = i, b = i + 1;
    while (a > 0 && inRun(a - 1, t[a - 1])) a--;
    while (b < t.length && inRun(b, t[b])) b++;
    return { n, a, b, num, par };
  }
  function colorText(ctx) {
    const w = wordAt(ctx); if (!w) return false;
    const d = ctx.doc, { n, a, b, num, par } = w, r = d.createRange();
    // tapped again: the word or number is coloured already (its span holds just that word)
    if (par.classList && par.classList.contains('mg-tx')) {
      const was = par.getAttribute('data-mg-c'), wa = +par.getAttribute('data-mg-a');
      if (was === col) {
        const host = par.parentNode; unwrap(par);
        push(ctx, () => host.isConnected, () => rewrapEl(host, par), () => unwrap(par));
      } else { const na = alpha(), nc = col; paintTx(par, nc, na); push(ctx, () => par.isConnected, () => paintTx(par, was, wa), () => paintTx(par, nc, na)); }
      return true;
    }
    r.setStart(n, a); r.setEnd(n, b);
    const sp = d.createElement('span'); sp.className = 'mg-tx'; sp.dataset.mgTx = num ? 'num' : 'word';
    try { r.surroundContents(sp); } catch (e) { return false; }
    paintTx(sp, col, alpha());
    const host = sp.parentNode;
    push(ctx, () => host.isConnected, () => unwrap(sp), () => rewrapEl(host, sp));
    return true;
  }
  function paintTx(sp, c, a) {
    sp.setAttribute('data-mg-c', c); sp.setAttribute('data-mg-a', a);
    if (sp.dataset.mgTx === 'num') { const v = rgba(c, Math.max(0.2, a)); sp.style.setProperty('color', v, 'important'); sp.style.setProperty('-webkit-text-fill-color', v, 'important'); }
    else sp.style.setProperty('background-color', rgba(c, Math.round(a * 0.55 * 100) / 100), 'important');
  }
  function rewrapEl(host, sp) {                      // Undo of a clear or an erase: the same span round the same word again (its first match)
    if (sp.isConnected) return;
    const txt = sp.textContent, w = host.ownerDocument.createTreeWalker(host, NodeFilter.SHOW_TEXT);
    while (w.nextNode()) {
      const n = w.currentNode, k = n.data.indexOf(txt); if (k < 0 || n.parentNode.closest('.mg-tx, .mg-tok')) continue;
      const r = host.ownerDocument.createRange(); r.setStart(n, k); r.setEnd(n, k + txt.length);
      try { r.surroundContents(sp); } catch (e) { } return;
    }
  }

  // ----- a box: an answer box, a write-in box, a cell of a table, any small framed box -----
  // choice cards too (Yes / No, True / False, A B C, < = >, multiple-choice options): a tap inside the card fills it
  // a box cut into digit spaces by dashed lines (.jd on the slides, .dc on the sheets): only the space tapped (Tim 23 Dec)
  const BOX_SEL = '.jbox:not(.ps-abox) > .jd, .box, .sbox, .jbox, .mg-blank, .cq, .choices .ch, .sch, .pp-choices li, .pp-choices b, .pp-circle > span, .pp-box, .pp-fbox, .rg-ch, .dc, .rg-dc, .bubble, .oval, input, textarea';
  const SIDES = ['Top', 'Right', 'Bottom', 'Left'];
  function boxOf(ctx) {
    const rr = ctx.root.getBoundingClientRect(), ra = Math.max(1, rr.width * rr.height), win = ctx.doc.defaultView;
    for (let e = ctx.el; e && e !== ctx.root && e.nodeType === 1 && ctx.root.contains(e); e = e.parentElement) {
      if (e.closest('svg') || e.matches('.mg-a, .mg-tx')) continue;
      const r = e.getBoundingClientRect(); if (!r.width || !r.height) continue;
      const small = r.width * r.height < ra * 0.15;
      if (!small) return null;               // bigger than a box: a panel, a problem card, the page
      if (e.matches(BOX_SEL)) return e;
      const cs = win.getComputedStyle(e);
      const framed = SIDES.every(sd => (parseFloat(cs['border' + sd + 'Width']) || 0) >= 1 && cs['border' + sd + 'Style'] !== 'none' && !/rgba\(.*,\s*0\)$/.test(cs['border' + sd + 'Color']));
      if (framed && e.tagName !== 'IMG') return e;
    }
    return null;
  }
  function colorBox(ctx) {
    const e = boxOf(ctx); if (!e) return false;
    const was = e.getAttribute('data-mg-c'), wa = e.getAttribute('data-mg-a');
    if (was === col) unbox(e); else box(e, col, alpha());
    const now = e.getAttribute('data-mg-c'), na = e.getAttribute('data-mg-a');
    push(ctx, () => e.isConnected, () => setBox(e, was, wa), () => setBox(e, now, na));
    return true;
  }
  function box(e, c, a) {
    if (!e.hasAttribute('data-mg-bg')) e.setAttribute('data-mg-bg', e.getAttribute('style') || '');
    e.style.setProperty('background', rgba(c, a), 'important');
    e.setAttribute('data-mg-c', c); e.setAttribute('data-mg-a', a);
  }
  function unbox(e) {
    const o = e.getAttribute('data-mg-bg'); if (o === null) return;
    if (o) e.setAttribute('style', o); else e.removeAttribute('style');
    e.removeAttribute('data-mg-bg'); e.removeAttribute('data-mg-c'); e.removeAttribute('data-mg-a');
  }

  /* ---------- 🪄 Magic color on the kit tools (lessons/player/tk), in Show me and in Try it (Tim, 23 Dec: "my magic pen is not
     working on this tool surface", the Bar model) ----------
     A tap colours, in this order: a closed loop drawn with the pen on the tool; the tool's own part (def.setCol, saved with
     the tool), when the tool really shows the colour; else whatever shape or number is under the finger, as on a slide. The
     equation over the picture and the step's words take colours too. A tool draws its picture again at every change, so
     the colours that are not the tool's own are kept in a list (one for each step of Show me, one for Try it) and put back
     after each drawing. Undo, Redo, Clear and the Eraser of the pen rail work on them. */
  const toolOf = T => { if (T._mgFor !== T.start) { T._mgFor = T.start; T._mg = {}; T._mgIds = new Set(); } return T._mg; };
  const stepKey = T => T.stp ? (T.stp.demo ? 'd' : 's') + T.stp.i : 'try';
  const toolLive = T => () => !!(T.root && T.root.isConnected);
  const GEO = ['x', 'y', 'width', 'height', 'cx', 'cy', 'r', 'rx', 'ry', 'x1', 'y1', 'x2', 'y2', 'points', 'd', 'transform'];
  const ours = e => !!(e.dataset && e.dataset.mg) || !!(e.closest && e.closest('.wy-ink'));
  const kidsOf = e => [...e.children].filter(c => !ours(c));
  function geoOf(el, svg) {
    let k = el.tagName + '|' + (/^(text|tspan)$/.test(el.tagName) ? el.textContent : '');
    GEO.forEach(a => { const v = el.getAttribute(a); if (v != null) k += '|' + a + v; });
    for (let p = el.parentElement; p && p !== svg; p = p.parentElement) { const t = p.getAttribute('transform'); if (t) k += '^' + t; }
    return k;
  }
  // how the picture is built (its tags, in order), without our own marks and the ink
  const builtOf = svg => { const w = e => e.tagName + (e.children.length ? '(' + kidsOf(e).map(w).join() + ')' : ''); return w(svg); };
  // a shape of the picture, to find again after the tool draws it again: the same shape in the same place, else (the
  // picture only changed size) the same place in a picture built the same way
  function keyOf(T, el) {
    const svg = T.svg(), g = geoOf(el, svg), same = [...svg.querySelectorAll(el.tagName)].filter(e => !ours(e) && geoOf(e, svg) === g);
    const path = []; for (let e = el; e && e !== svg; e = e.parentElement) path.unshift(kidsOf(e.parentElement).indexOf(e));
    return { g, n: Math.max(0, same.indexOf(el)), tag: el.tagName, path, built: builtOf(svg) };
  }
  function findKey(T, k) {
    const svg = T.svg(); if (!svg) return null;
    const same = [...svg.querySelectorAll(k.tag)].filter(e => !ours(e) && geoOf(e, svg) === k.g);
    if (same[k.n]) return same[k.n];
    if (builtOf(svg) !== k.built) return null;
    let e = svg; for (const i of k.path) { e = e && kidsOf(e)[i]; } return e && e.tagName === k.tag ? e : null;
  }
  const sameMark = (a, b) => a.t === b.t && (a.t === 'part' ? a === b : a.t === 'fill' ? a.key.g === b.key.g && a.key.n === b.key.n : a.w === b.w && a.text === b.text && String(a.at) === String(b.at));
  // change the list shown now, and put the change in the player's one history
  function toolSet(T, k, next) {
    const M = toolOf(T), was = M[k] || [], put = l => { toolOf(T)[k] = l; toolPaint(T); };
    put(next); push(null, toolLive(T), () => put(was), () => put(next));
  }
  function toolToggle(T, m) {
    const k = stepKey(T), L = (toolOf(T)[k] || []), i = L.findIndex(x => sameMark(x, m)), c = col, a = alpha();
    if (i >= 0 && L[i].c === c) return toolSet(T, k, L.filter((x, j) => j !== i));
    if (i >= 0) return toolSet(T, k, L.map((x, j) => { if (j !== i) return x; const y = Object.assign({}, x, { c, a }); if (y.gp) y.gp = repart(y.gp, y); return y; }));
    toolSet(T, k, L.concat([Object.assign(m, { c, a })]));
  }
  function repart(gp, m) { const g = gp.cloneNode(true); g._m = Object.assign({}, gp._m, { im: g.querySelector('image') }); g._hit = null; g._mk = m; g._src = gp._src || gp; paintPart(g, m.c, m.a); return g; }
  // a part of a shape (a square of a grid cut by lines): its coloured area, kept with the shape it lies on
  function toolPart(ctx, gp, s, anchor) {
    const T = ctx.tool; if (!s.isConnected) return;
    const at = anchor || s, bb = at.getBBox(), m = { t: 'part', key: keyOf(T, at), under: !!anchor, bb: [bb.x, bb.y, bb.width, bb.height], gp };
    gp._mk = m; toolToggle(T, m);
  }
  function toolStrip(T) {
    const r = T.root;
    r.querySelectorAll('.wy-svg [data-mg-fill]').forEach(unfill); r.querySelectorAll('.wy-svg [data-mgk="part"]').forEach(g => g.remove());
    r.querySelectorAll('.mg-tx').forEach(unwrap); r.querySelectorAll('[data-mg-bg]').forEach(unbox);
  }
  const areaOf = (T, w) => T.root.querySelector(w === 'eq' ? '.wy-eqn' : '.dm-card');
  function toolPaint(T) {
    if (!T._mgMo) { T._mgMo = new MutationObserver(() => toolPaint(T)); T._mgMo.observe(T.root, { childList: true, subtree: true }); }
    toolStrip(T);
    (toolOf(T)[stepKey(T)] || []).forEach(m => { try {
      if (m.t === 'fill') { const e = findKey(T, m.key); if (e) fill(e, m.c, m.a); }
      else if (m.t === 'part') {
        const e = findKey(T, m.key); if (!e) return;
        const b = e.getBBox(), o = m.bb, sx = o[2] ? b.width / o[2] : 1, sy = o[3] ? b.height / o[3] : 1, g = m.gp;
        if (Math.abs(sx - 1) + Math.abs(sy - 1) + Math.abs(b.x - o[0]) + Math.abs(b.y - o[1]) > 0.01) g.setAttribute('transform', `translate(${b.x} ${b.y}) scale(${sx} ${sy}) translate(${-o[0]} ${-o[1]})`); else g.removeAttribute('transform');
        const im = g.querySelector('image'), M = g._m.m, w = g._m.bw, h = g._m.bh;
        g._hit = (x, y) => { const r = im.getBoundingClientRect(); if (!r.width) return false; const px = Math.floor((x - r.left) / r.width * w), py = Math.floor((y - r.top) / r.height * h); return px >= 0 && py >= 0 && px < w && py < h && M[py * w + px] > 127; };
        if (m.under) e.after(g); else { const svg = T.svg(); svg.insertBefore(g, [...svg.children].find(c => !/^(defs|style|title|desc)$/i.test(c.tagName)) || null); }
      } else {
        const A = areaOf(T, m.w); if (!A || A.textContent !== m.text) return;
        if (m.t === 'box') { let e = A; m.at.forEach(i => { e = e && e.children[i]; }); if (e && e !== A) box(e, m.c, m.a); return; }
        const w = document.createTreeWalker(A, NodeFilter.SHOW_TEXT); let p = 0;
        while (w.nextNode()) { const n = w.currentNode, L = n.data.length; if (m.at[0] >= p && m.at[1] <= p + L) {
          const r = document.createRange(), sp = document.createElement('span'); r.setStart(n, m.at[0] - p); r.setEnd(n, m.at[1] - p);
          sp.className = 'mg-tx'; sp.dataset.mgTx = m.num ? 'num' : 'word'; r.surroundContents(sp); paintTx(sp, m.c, m.a); return; } p += L; }
      }
    } catch (e) { console.warn('magic tool', e); } });
    T._mgMo.takeRecords();
  }
  // is the colour on what is under the finger? (a tool may keep a colour and not show it there: a part hidden as "?")
  function colourAt(T, x, y) {
    const svg = T.svg(), n = parseInt(col.slice(1), 16), rgb = `rgb(${n >> 16 & 255}, ${n >> 8 & 255}, ${n & 255})`; if (!svg) return false;
    for (const e of [...svg.querySelectorAll(SHAPES + ',text')].reverse()) {
      const word = /^text$/i.test(e.tagName); if (inDefs(e) || !seen(e) || !(word ? hitsBox(e, x, y) : hits(e, x, y))) continue;
      const cs = cssOf(e); if (cs.fill === rgb || cs.stroke === rgb) return true;
      if (!word && solidAt(e, x, y)) return false;            // under a solid shape: not seen
    }
    return false;
  }
  // a colour can also shade the part (fraction bars, grids). What it changed in the tool is kept, so that taking the
  // colour off puts the part back as it was, and not shaded in the tool's own colour
  const plainOf = T => { const o = Object.assign({}, T.s); delete o.col; delete o.ink; try { return JSON.parse(JSON.stringify(o)); } catch (e) { return {}; } };
  function leaves(a, b, path, out) {
    if (a && b && typeof a === 'object' && typeof b === 'object') new Set([...Object.keys(a), ...Object.keys(b)]).forEach(k => leaves(a[k], b[k], path.concat(k), out));
    else if (a !== b) out.push([path, a, b]);
    return out;
  }
  function setNative(T, id, c) {
    const W = T._mgWas = T._mgFor === T.start && T._mgWas || new Map(), was = plainOf(T), had = T.getColour(id);
    T.setColour(id, c || null);
    if (c) { if (!had) W.set(id, leaves(was, plainOf(T), [], [])); return; }
    let n = 0;
    (W.get(id) || []).forEach(([path, o, v]) => {
      let q = T.s; for (const k of path.slice(0, -1)) q = q && q[k]; const k = path[path.length - 1]; if (!q || typeof q !== 'object') return;
      let x = q[k];
      if (x === v) x = o;
      else if (typeof x === 'string' && typeof o === 'string' && x.length === v.length && o.length === v.length) x = [...x].map((ch, i) => v[i] !== o[i] && ch === v[i] ? o[i] : ch).join('');     // one part of a row: "110"
      if (x === q[k]) return; if (x === undefined) delete q[k]; else q[k] = x; n++;
    });
    W.delete(id); if (n) T.draw();
  }
  // the tool's own colour on its own part; false when the tool does not show it (a part still hidden as "?")
  function toolNative(T, id, x, y) {
    const was = T.getColour(id), c = was === col ? null : col;
    if (!T.def.setCol) return false;
    let shown = false;
    try { setNative(T, id, c); toolStrip(T); shown = !c || colourAt(T, x, y); } catch (e) { console.warn('magic tool', e); }
    if (!shown) { T.hist.pop(); try { if (was) { T.def.setCol(T, id, was); T.draw(); } else { setNative(T, id, null); T.hist.pop(); } } catch (e) { } toolPaint(T); return false; }
    toolOf(T); T._mgIds.add(id); toolPaint(T);
    const set = v => { T._mgIds.add(id); setNative(T, id, v || null); };
    push(null, toolLive(T), () => set(was), () => set(c));
    return true;
  }
  function toolTap(T, at, x, y, near) {
    if (!near && T.inkFillAt && T.inkFillAt(x, y, col)) return true;
    const ctx = { doc: document, x, y, el: at, tool: T, kind: 'tool', root: T.root };
    const words = at.closest(TOOL_WORDS);
    if (words) return !near && toolWord(ctx, words);
    let svg = T.svg(); if (!svg || !at.closest('.wy-pic')) return false;
    if (!svg.contains(at)) ctx.el = svg;                       // the pen's sheet over the picture
    // Show me draws its own pictures (not the tool's parts): coloured as on a slide, step by step
    if (!T.stp) {
      // the tool's part under the finger, or under a handle that lies over it
      let id = T.partAt(at);
      if (!id) for (const e of document.elementsFromPoint(x, y)) if (svg.contains(e) && (id = T.partAt(e))) break;
      if (id && toolNative(T, id, x, y)) return true;
      if (id) { svg = T.svg(); ctx.el = svg; }                 // the tool drew its picture again: the shapes are new ones
    }
    if (colorPicture(ctx)) return true;
    // a number or a word printed with no shape round it (a number line's numbers): the letters take the colour
    const tx = [...svg.querySelectorAll('text')].reverse().find(t => t.textContent.trim() && seen(t) && hitsBox(t, x, y)); if (!tx) return false;
    toggleFill(ctx, tx); return true;
  }
  function toolWord(ctx, A) {
    const T = ctx.tool, w = A.classList.contains('wy-eqn') ? 'eq' : 'card', text = A.textContent, W = wordAt(ctx);
    if (W && A.contains(W.n)) {
      const r = document.createRange(); r.selectNodeContents(A); r.setEnd(W.n, W.a); const a = r.toString().length;
      toolToggle(T, { t: 'tx', w, text, at: [a, a + W.b - W.a], num: W.num }); return true;
    }
    const e = boxOf(ctx); if (!e || e === A || !A.contains(e)) return false;
    toolStrip(T);                                             // the box's place, without the spans of coloured words
    const path = []; for (let p = e; p !== A; p = p.parentElement) path.unshift([...p.parentElement.children].indexOf(p));
    toolToggle(T, { t: 'box', w, text, at: path }); return true;
  }
  const toolsOn = () => [...document.querySelectorAll('.wyt')].filter(r => r._tk && r.offsetParent && r.isConnected).map(r => r._tk);
  // Clear on the pen rail and on the bar: the colours and the pen lines on the open tool go too
  function clearTools() {
    toolsOn().forEach(T => {
      const k = stepKey(T), L = toolOf(T)[k] || []; if (L.length) toolSet(T, k, []);
      const ids = T.stp ? [] : [...T._mgIds].map(id => [id, T.getColour(id)]).filter(x => x[1]);
      if (ids.length) { const all = on => ids.forEach(([id, c]) => setNative(T, id, on ? c : null)); all(false); push(null, toolLive(T), () => all(true), () => all(false)); }
      const ink = T.s.ink || [];
      if (ink.length && T.setInk) { T.setInk([]); push(null, toolLive(T), () => T.setInk(ink), () => T.setInk([])); }
    });
  }
  // the tool's own Clear and Start again: its colours go with the rest
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('.wyt .wy-bar [data-t="clear"], .wyt [data-t="reset"]'), w = b && b.closest('.wyt'), T = w && w._tk; if (!T || !T._mg) return;
    T._mg = {}; T._mgIds.clear(); if (T._mgMo) toolPaint(T);
  });
  // the Eraser over a tool; true when the pointer is on one
  function eraseTool(x, y, rad) {
    const at = document.elementFromPoint(x, y), w = at && at.closest && at.closest('.wyt'), T = w && w._tk; if (!T) return false;
    const k = stepKey(T), L = toolOf(T)[k] || [];
    if (L.length) {
      const keep = L.filter(m => { const e = m.t === 'part' ? m.gp.querySelector('image') : m.t === 'fill' ? findKey(T, m.key) : null; return !(e && e.isConnected && hitsRect(e.getBoundingClientRect(), x, y, m.t === 'part' ? 0 : rad || 8)); });
      if (keep.length < L.length) toolSet(T, k, keep);
    }
    if (!T.stp && T._mgIds.size) for (const e of document.elementsFromPoint(x, y)) {
      const id = T.svg() && T.svg().contains(e) && T.partAt(e), c = id && T._mgIds.has(id) && T.getColour(id); if (!c) continue;
      setNative(T, id, null); push(null, toolLive(T), () => setNative(T, id, c), () => setNative(T, id, null)); break;
    }
    return true;
  }

  /* ---------- the Eraser rubs out Magic color too: every mark under the eraser on this slide, pop-up or sheet page ---------- */
  function eraseRoots(x, y) {
    const out = [];
    const ps = stepsOpen() && document.querySelector('.ps-layer');
    const rg = rgOpen(); if (rg && !ps) return [{ root: rg, x, y }];
    if (ps) { const r = ps.getBoundingClientRect(); if (hitsRect(r, x, y, 0)) out.push({ root: ps, x, y }); return out; }
    if (pmode() === 'sheet' || (bothOn() && x >= $('sheet').getBoundingClientRect().left)) {
      document.querySelectorAll('#sheet .spage').forEach(pg => {
        const fr = pg.querySelector('iframe.hframe'); if (!fr || !fr.contentDocument || !fr.contentDocument.body) return;
        const r = fr.getBoundingClientRect(); if (!r.width || !hitsRect(r, x, y, 0)) return;
        out.push({ root: fr.contentDocument.body, x: (x - r.left) * fr.offsetWidth / r.width, y: (y - r.top) * fr.offsetHeight / r.height });
      });
      return out;
    }
    const pop = $('ydpop'); out.push({ root: pop && !pop.hidden ? pop : slides[cur()], x, y });
    return out;
  }
  function eraseAt(x, y, rad) {
    let n = 0;
    eraseRoots(x, y).forEach(({ root, x: lx, y: ly }) => {
      if (!root) return;
      root.querySelectorAll('[data-mg-fill], [data-mg="cell"], [data-mg-bg], .mg-tx').forEach(m => {
        if (!hitsRect(m.getBoundingClientRect(), lx, ly, rad || 8)) return;
        n++;
        if (m.hasAttribute('data-mg-fill')) { const c = m.getAttribute('data-mg-c'), a = +m.getAttribute('data-mg-a') || 1; unfill(m); push(null, () => m.isConnected, () => fill(m, c, a), () => unfill(m)); }
        else if (m.dataset.mg === 'cell') { const par = m.parentNode, rec = detach([m]); push(null, () => par.isConnected, () => reattach(rec), () => m.remove()); }
        else if (m.hasAttribute('data-mg-bg')) { const c = m.getAttribute('data-mg-c'), a = +m.getAttribute('data-mg-a'); unbox(m); push(null, () => m.isConnected, () => box(m, c, a), () => unbox(m)); }
        else { const host = m.parentNode; unwrap(m); push(null, () => host.isConnected, () => rewrapEl(host, m), () => unwrap(m)); }
      });
    });
    return n;
  }
  let erasing = null;
  const eraserOn = () => { try { return P.tool && P.tool() === 'eraser'; } catch (e) { return false; } };
  const eraseR = () => { try { return Math.max(6, (P.penW ? P.penW() : 8) * 1.2); } catch (e) { return 10; } };
  window.addEventListener('pointerdown', e => {
    if (!eraserOn() || e.button > 0) return;
    const t = e.target, tw = t && t.closest && t.closest('.wyt .wy-pen') && t.closest('.wyt');
    if (tw && tw._tk) { erasing = e.pointerId; eraseTool(e.clientX, e.clientY, eraseR()); return; }
    if (!t || !t.matches || !t.matches('#ink, canvas.sink, .ps-layer canvas')) return;
    erasing = e.pointerId; eraseAt(e.clientX, e.clientY, eraseR());
  }, true);
  window.addEventListener('pointermove', e => { if (erasing === e.pointerId && eraserOn() && !eraseTool(e.clientX, e.clientY, eraseR())) eraseAt(e.clientX, e.clientY, eraseR()); }, true);
  const stopErase = e => { if (erasing === e.pointerId) erasing = null; };
  window.addEventListener('pointerup', stopErase, true); window.addEventListener('pointercancel', stopErase, true);

  /* ---------- ✨ magic answer ---------- */
  // a problem's words: stacked fractions read "3/4", no pictures, no answers
  function textOf(el) {
    if (!el) return '';
    const c = el.cloneNode(true);
    c.querySelectorAll('svg, img, .answer, .aval, .a, .badge, .num, .dtag, .mg-a, style, template').forEach(x => x.remove());
    c.querySelectorAll('.sfrac').forEach(f => { const n = f.querySelector('.fn'), d = f.querySelector('.fd'); f.replaceWith(' ' + (n ? n.textContent : '') + '/' + (d ? d.textContent : '') + ' '); });
    c.querySelectorAll('br, p, div, li').forEach(x => x.after(' '));
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  const norm = s => String(s || '').toLowerCase().replace(/[’‘`]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, ' ').replace(/^[\s.]+|[\s.]+$/g, '').trim();
  const key20 = s => norm(s).replace(/[^a-z0-9]/g, '').slice(0, 24);
  const clean = s => String(s || '').replace(/^\s*Answers?:\s*/i, '').replace(/^\s*=\s*/, '').trim();

  // ----- the problem's answer, from the slides -----
  const prompt = el => { const p = el.querySelector('.prompt, .cpr, .qtxt, .wtxt, .ctxt, .etxt, .atxt, .q, .cq'); return textOf(p || el).replace(/^★+\s*/, ''); };
  function cellAns(si, k, cls) {             // the answer of the k-th problem box on slide si (its own, or the answer slide's)
    const sl = slides[si]; if (!sl) return '';
    const cells = [...sl.querySelectorAll(PROB_SEL)], c = cells[k];
    if (c && c.matches('.wcell') && Array.isArray(L.warm4) && L.warm4[k] && L.warm4[k].a != null) return String(L.warm4[k].a).replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
    if (c && c.matches('.ecell')) {
      const a = clean(textOf(sl.querySelector('.answer'))), parts = a.split(/\s+\|\s+/);
      return parts.length === cells.length ? parts[k] : cells.length === 1 ? a : '';
    }
    const own = c && c.querySelector('.aval, .a'); if (own) return clean(textOf(own));
    for (let j = si + 1; j < slides.length && j <= si + 2; j++) {
      if (slides[j].dataset.sec !== sl.dataset.sec) break;
      const cs = [...slides[j].querySelectorAll(PROB_SEL)];
      if (cs.length === cells.length && cs[k]) { const a = cs[k].querySelector('.aval, .a'); if (a) return clean(textOf(a)); }
    }
    return '';
  }
  function slideAns(ctx, prob) {
    if (ctx.kind === 'pop') {
      const si = cur(), k = popIdx();
      // a box of a Warm-up, Check or Exit slide shown big ("Check 1 of 3"): that box's answer
      const pe = $('ydpop'), hm = (($('ydhead') || {}).textContent || '').match(/(\d+) of \d+/);
      if (pe && pe.classList.contains('ypcell') && hm) return cellAns(si, +hm[1] - 1);
      for (let j = si + 1; j < slides.length && j <= si + 2; j++) { const li = slides[j].querySelectorAll('.ylist.ans > li')[k]; if (li) { const a = li.querySelector('.a'); return a ? clean(textOf(a)) : ''; } }
      return '';
    }
    const sec = prob.closest('section'), si = slides.indexOf(sec);
    if (prob !== sec) { const k = [...sec.querySelectorAll(PROB_SEL)].indexOf(prob); return k >= 0 ? cellAns(si, k) : ''; }
    return clean(textOf(sec.querySelector('.answer')));
  }
  function slideProblemText(si, k) {
    const sl = slides[si]; if (!sl) return '';
    if (k == null) return prompt(sl);
    const c = sl.querySelectorAll(PROB_SEL)[k]; return c ? prompt(c) : '';
  }
  let textIdx = null;                        // every slide problem by its words (for a sheet problem the map cannot place)
  function byText(t) {
    if (!textIdx) {
      textIdx = new Map();
      const add = (t, a) => { const k = key20(t); if (!k || !a) return; textIdx.set(k, textIdx.has(k) && textIdx.get(k) !== a ? null : a); };
      slides.forEach((sl, si) => {
        const cells = [...sl.querySelectorAll(PROB_SEL)];
        if (cells.length) cells.forEach((c, k) => add(prompt(c), cellAns(si, k)));
        else if (sl.querySelector('.answer')) add(prompt(sl), clean(textOf(sl.querySelector('.answer'))));
        sl.querySelectorAll('.ylist.ans > li').forEach(li => add(textOf(li.querySelector('.q')), clean(textOf(li.querySelector('.a')))));
      });
    }
    const k = key20(t); return k ? textIdx.get(k) || '' : '';
  }
  const sameText = (a, b) => { a = key20(a); b = key20(b); if (!a || !b) return true; const n = Math.min(a.length, b.length, 16); return a.slice(0, n) === b.slice(0, n); };
  const plain = a => String(a || '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');   // a warm-up answer is kept as HTML
  function sheetAns(prob) {
    const q = prob.getAttribute('data-q') || '', m = q.match(/^([a-z]+)-(\d+)$/), toc = (window.AwsajNav && window.AwsajNav.toc) || [];
    if (m && m[1] === 'hw') return String(((L.guideProblems || {})[q] || {}).pans || '');   // Homework (homework.js): the paper's own answer
    const words = prompt(prob);
    if (m && m[1] === 'warm' && Array.isArray(L.warm4) && L.warm4[+m[2]]) return plain(L.warm4[+m[2]].a);
    let it = null;
    toc.forEach(pt => pt.items.forEach(x => { if (!it && x.key && x.key === q) it = x; }));
    if (!it && !m) {                         // older sheets: one data-q for the whole part ("warm"): the n-th box
      const same = [...prob.ownerDocument.querySelectorAll(`[data-q="${q}"]`)], n = same.indexOf(prob);
      const items = []; toc.forEach(pt => pt.items.forEach(x => { if (x.key === q) items.push(x); }));
      it = items[n] || null;
      if (q === 'warm' && Array.isArray(L.warm4) && L.warm4[n]) return plain(L.warm4[n].a);
    }
    if (it && it.slide != null) {
      const a = it.pick != null ? cellAns(it.slide, it.pick) : clean(textOf(slides[it.slide] && slides[it.slide].querySelector('.answer')));
      if (a && (m && /^(pre|mastery)$/.test(m[1]) || sameText(words, slideProblemText(it.slide, it.pick)))) return a;   // a check's slide words differ from the sheet's
    }
    return byText(words);
  }

  // ----- the answer spaces of a problem, in reading order -----
  function wrapBlanks(prob) {                 // older slides print "___": a span over it holds the answer
    if (prob.dataset.mgWrapped) return; prob.dataset.mgWrapped = '1';
    const w = prob.ownerDocument.createTreeWalker(prob, NodeFilter.SHOW_TEXT, { acceptNode: n => /_{3,}/.test(n.data) && !n.parentNode.closest('svg, .answer, template, style') ? 1 : 3 });
    const ns = []; while (w.nextNode()) ns.push(w.currentNode);
    ns.forEach(n => {
      const f = prob.ownerDocument.createDocumentFragment();
      n.data.split(/(_{3,})/).forEach(part => { if (!part) return; if (/^_{3,}$/.test(part)) { const s = prob.ownerDocument.createElement('span'); s.className = 'mg-blank'; s.textContent = part; f.appendChild(s); } else f.appendChild(prob.ownerDocument.createTextNode(part)); });
      n.replaceWith(f);
    });
  }
  const WHITE = /^(white|#fff|#ffffff)$/i;
  // a cell with no color and no edge that lies under a filled box drawn after it (the rows of a picture graph): a number written there
  // cannot be seen, so it is not an answer box
  const hidden = c => { if (c.getAttribute('fill-opacity') !== '0' || (c.getAttribute('stroke') || 'none') !== 'none' || c.tagName.toLowerCase() !== 'rect') return false;
    const n = (e, a) => +e.getAttribute(a) || 0, x = n(c, 'x') + n(c, 'width') / 2, y = n(c, 'y') + n(c, 'height') / 2;
    for (let e = c.nextElementSibling; e; e = e.nextElementSibling) if (e.tagName.toLowerCase() === 'rect' && !e.dataset.mg && !/^(none|transparent)$/i.test(e.getAttribute('fill') || '') && e.getAttribute('fill-opacity') !== '0' && x > n(e, 'x') && x < n(e, 'x') + n(e, 'width') && y > n(e, 'y') && y < n(e, 'y') + n(e, 'height')) return true;
    return false; };
  function svgCells(svg, line) {                   // write-in cells of a picture students write on (number tracks, part-whole)
    // several pictures joined into one (render_html.py join_svgs): each one keeps its own cells
    if (svg.hasAttribute('data-pics')) return [...svg.children].flatMap(c => c.tagName.toLowerCase() === 'svg' ? svgCells(c, line) : []);
    const marked = !!svg.querySelector('[data-cell="1"]');
    if (!line && !marked && !svg.hasAttribute('data-write')) return [];
    const cells = [...svg.querySelectorAll('rect, circle')].filter(c => {
      if (inDefs(c) || c.dataset.mg || hidden(c)) return false;
      const dc = c.getAttribute('data-cell'); if (line ? dc !== '0' : dc === '0' || (marked && dc !== '1')) return false;   // line: the boxes of a number sentence drawn beside the picture
      if (!marked) {
        if (!WHITE.test(c.getAttribute('fill') || '') || !c.hasAttribute('stroke')) return false;
        if (c.tagName.toLowerCase() === 'rect') { const w = +c.getAttribute('width'), h = +c.getAttribute('height'); if (!(h >= 18 && h <= 160 && w >= 18 && w <= 180 && w / h >= 0.4 && w / h <= 2.6)) return false; }
        else { const r = +c.getAttribute('r'); if (!(r >= 12 && r <= 90)) return false; }
      }
      return true;
    });
    const texts = [...svg.querySelectorAll('text')].filter(t => !t.dataset.mg && t.textContent.trim() && t.textContent.trim() !== '?').map(t => t.getBoundingClientRect());
    const empty = cells.map(c => ({ c, r: c.getBoundingClientRect() })).filter(({ r }) => r.width &&
      !texts.some(t => { const cx = t.left + t.width / 2, cy = t.top + t.height / 2; return cx > r.left && cx < r.right && cy > r.top && cy < r.bottom; }));
    if (empty.length > 30) return [];          // a grid to shade or draw on, not answer boxes
    // reading order: rows top to bottom, each row left to right
    empty.sort((a, b) => Math.abs(a.r.top - b.r.top) > Math.min(a.r.height, b.r.height) * 0.55 ? a.r.top - b.r.top : a.r.left - b.r.left);
    return empty.map(e => e.c);
  }
  // the words printed right before and after an answer space on its line ("100 = [ ] tens": "100 =" and "tens")
  function around(slot) {
    if (slot.matches('.cq')) return { before: textOf(slot), after: '' };
    const line = slot.parentNode.closest('p, .frame, .u, li, .cband, .atxt, .ctxt, .wtxt, .etxt, .say') || slot.parentNode;
    const d = slot.ownerDocument, r = d.createRange();
    const part = (a, b) => { const c = d.createElement('div'); c.appendChild(a); c.querySelectorAll('.aval').forEach(x => x.remove()); c.querySelectorAll('.box, .sbox, .mg-blank').forEach(x => x.replaceWith(' \u25a1 ')); return textOf(c); };
    r.setStart(line, 0); r.setEndBefore(slot); const bf = part(r.cloneContents());
    r.setStartAfter(slot); r.setEnd(line, line.childNodes.length); const af = part(r.cloneContents());
    return { before: bf.split('\u25a1').pop().trim(), after: af.split('\u25a1')[0].trim(), full: bf.trim() };
  }
  const esc = t => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const flat = t => String(t).replace(/[−–]/g, '-').replace(/\u00a0/g, ' ').replace(/\s+/g, ' ').trim();
  const VAL = '(\\d[\\d,]*(?:\\.\\d+)?(?:\\s*\\/\\s*\\d+)?)(?![\\d.])(?!\\s*[×x+\\-÷*]\\s*\\d)';   // a value, not the start of a sum
  // an answer space in a stacked fraction ("2/4 = [ ]/8"): the answer's fraction with the same printed part
  function byFraction(slot, ans) {
    const f = slot.closest('.sfrac'); if (!f) return undefined;
    const fn = f.querySelector('.fn'), fd = f.querySelector('.fd'); if (!fn || !fd) return null;
    const isBox = e => !!e.querySelector('.box, .sbox, .mg-blank');
    const part = e => isBox(e) ? '(\\d+)' : esc(textOf(e).replace(/\s+/g, ''));
    const re = new RegExp('(?:^|[^\\d/])' + part(fn) + '\\s*/\\s*' + part(fd) + '(?![\\d])', 'g'), a = flat(ans), found = new Set();
    const which = fn.contains(slot) ? 1 : isBox(fn) ? 2 : 1; let m;
    while ((m = re.exec(a))) if (m[which]) found.add(m[which]);
    if (found.size > 1) {                       // several: the one after the same words ("3/4 = [ ]/8")
      const bf = flat(around(f).before).split(/\s+/).slice(-3).join(' ');
      if (!/\d/.test(bf)) return null;
      const re2 = new RegExp(esc(bf).replace(/ /g, '\\s*') + '\\s*' + re.source.replace('(?:^|[^\\d/])', ''), 'g'), f2 = new Set();
      while ((m = re2.exec(a))) if (m[which]) f2.add(m[which]);
      return f2.size === 1 ? [...f2][0] : null;
    }
    return found.size === 1 ? [...found][0] : null;
  }
  function byContext(slot, ans) {
    const fv = byFraction(slot, ans); if (fv !== undefined) return fv;
    const { before, after, full } = around(slot), a = flat(ans);
    // the words before it on the line (an earlier space on the line stands for any number: "17 ÷ 3 = [ ] r [ ]")
    for (const bx of [full, before]) {
      const b = flat(bx).slice(-24).replace(/^\S*\s/, s => bx.length > 24 ? '' : s), found = new Set();
      if (!/[a-z0-9]/i.test(b.replace(/\u25a1/g, '')) || b.replace(/\u25a1/g, '').trim().length < 2) continue;
      const re = new RegExp(esc(b).replace(/ /g, '\\s*').replace(/\u25a1/g, '\\d[\\d,.]*') + '\\s*' + VAL, 'gi'); let m;
      while ((m = re.exec(a))) found.add(m[1].replace(/,$/, '').replace(/\s+/g, ''));
      if (found.size === 1) return [...found][0];
      if (found.size > 1) return null;
    }
    const found = new Set();
    const w = (flat(after).match(/^[a-z]{3,}/i) || [])[0];
    if (w) {
      const re = new RegExp('(?:^|[^\\d/.])' + VAL + '\\s*' + esc(w) + '\\b', 'gi'); let m;
      while ((m = re.exec(a))) found.add(m[1].replace(/,$/, '').replace(/\s+/g, ''));
      if (found.size === 1) return [...found][0];
    }
    return null;
  }
  function slotsOf(prob, sheet) {
    if (!sheet) wrapBlanks(prob);
    const boxes = [...prob.querySelectorAll(sheet ? '.box, .calcA .cq' : '.sbox, .mg-blank, .box')].filter(b => !b.parentNode.closest('.box, .sbox, .answer, template'));
    const cells = []; prob.querySelectorAll('svg').forEach(s => { if (s.parentElement.closest('svg')) return; cells.push(...svgCells(s)); });
    // the problem's other pictures (<aw-more>, player.js): each one's cells are a group of their own
    const more = []; prob.querySelectorAll('aw-more').forEach(m => { if (!m.shadowRoot || m.closest('.answer')) return;
      m.shadowRoot.querySelectorAll('svg').forEach(s => { if (s.parentElement && s.parentElement.closest('svg')) return; const c = svgCells(s), l = c.length ? [] : svgCells(s, true); if (c.length || l.length) more.push({ svg: s, cells: c.length ? c : l, line: !c.length }); }); });
    return { boxes, cells, more };
  }
  // an answer line drawn as a picture ("4/10 = [ ]/[ ] + [ ]/[ ]", "Each interval is [ ]/[ ]", "[ ], [ ], [ ]"): the answer's own
  // number sentence, words, fraction or list that fits it. No clear fit: nothing here (never a guess)
  function lineVals(more, ans, vals) {
    const clause = ans.split(/\s*[·;|]\s*|\.\s+/).filter(c => nums(c).length);
    more.forEach((g, gi) => {
      const items = []; g.svg.querySelectorAll('rect, circle, text').forEach(e => { if (g.cells.includes(e)) items.push({ c: e }); else if (e.tagName.toLowerCase() === 'text' && !e.dataset.mg && e.textContent.trim()) items.push({ t: e.textContent.trim() }); });
      const n = g.cells.length, put = v => g.cells.forEach((c, i) => vals.set(c, v[i])), one = L => L.length && L.every(v => v.join() === L[0].join()) ? L[0] : null;
      const inOrder = items.filter(x => x.c).every((x, i) => x.c === g.cells[i] || n > 2);
      if (items.some(x => x.t && /^\d\.(\s|$)/.test(x.t)) || !inOrder) return;      // "1. [ ]   2. [ ]": two answers, each with its own working
      // the printed numbers with the spaces between them, as they come in the answer
      const pat = []; items.forEach(x => { if (x.c) pat.push(x); else fracNums(x.t).forEach(k => pat.push({ k })); });
      if (pat.some(p => p.k)) {
        const a = fracNums(ans), hits = [];
        for (let i = 0; i + pat.length <= a.length; i++) if (pat.every((p, j) => p.c || p.k === a[i + j])) hits.push(g.cells.map(c => a[i + pat.findIndex(p => p.c === c)]));
        // the answer gives only what goes in the spaces ("8/5 = 1 3/5"): the same order as on the line
        const m = fracNums(noParen(ans)); if (!hits.length && m.length === n && words(noParen(ans)) <= 1) { let q = 0; items.forEach(x => { if (x.c) vals.set(x.c, m[q++]); }); return; }
        const v = one(hits); if (v) put(v);
        return;
      }
      const b = n === 2 ? g.cells.map(c => c.getBoundingClientRect()) : null, stack = b && Math.abs(b[0].left - b[1].left) < 4 && b[1].top > b[0].top + 4;
      if (stack) {                               // one fraction: after the same words, else the only fraction in the answer
        const A = /\d\s*\/\s*\d/.test(ans) ? flat(ans) : flat(ans).replace(/(\d+) (half|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth)s?\b/gi, (x, a, w) => a + '/' + (['half', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth'].indexOf(w.toLowerCase()) + 2));   // "5 sevenths"
        const w = items.filter(x => x.t).map(x => x.t).join(' '), at = w ? A.toLowerCase().indexOf(flat(w).toLowerCase()) : -1;
        const fr = [...(at < 0 ? A : A.slice(at + flat(w).length)).matchAll(/(\d+)\s*\/\s*(\d+)/g)].map(m => [m[1], m[2]]);
        const v = at < 0 ? one(fr) : fr[0]; if (v) put(v);
        return;
      }
      const fit = clause.filter(c => nums(c).length === n && !/[=/]/.test(c));   // a list: this picture's own part of the answer
      if (fit.length && fit.length === more.length) put(nums(fit[gi]));
    });
  }
  // ----- tokens: numbers (as render_sheet2.annotate_answers), fractions as two numbers, or a short word answer -----
  const NUM = /(^|[^\d/])(\d[\d,]*(?:\.\d+)?(?::\d\d)?)(?![\d/])/g;
  const nums = s => { const o = []; let m; NUM.lastIndex = 0; while ((m = NUM.exec(s))) o.push(m[2].replace(/,$/, '')); return o; };
  const fracNums = s => { const o = []; String(s).replace(/(\d[\d,]*(?:\.\d+)?)(?:\s*\/\s*(\d+))?/g, (x, a, b) => { o.push(a.replace(/,$/, '')); if (b) o.push(b); }); return o; };
  const noParen = s => String(s).replace(/\([^)]*\)/g, ' ').replace(/\s+/g, ' ').trim();
  const words = t => (String(t).match(/[a-z]{2,}/gi) || []).length;
  function assign(n, ans, seen) {
    if (!n || !ans) return null;
    const main = noParen(ans);
    for (const src of [main, ans]) {
      const fr = /\d\s*\/\s*\d/.test(src);    // fractions in the answer: only an exact count of numbers maps
      for (const tk of fr ? [fracNums] : [nums]) {
        const toks = tk(src); if (!toks.length) continue;
        const nw = toks.slice();
        if (!fr) for (const s of seen) { if (nw.length <= n) break; const i = nw.indexOf(s); if (i >= 0) nw.splice(i, 1); }
        if (n === 1 && (!fr || nw.length === 1)) return [nw[nw.length - 1]];
        if (nw.length === n && words(src) <= n + 3) return nw;   // a list of answers, not an explanation full of numbers
      }
    }
    const tm = main.match(/^\D*?(\d{1,2}):(\d\d)\b(?!.*\d)/);   // a time in two boxes ("[ ] : [ ]")
    if (n === 2 && tm) return [tm[1], tm[2]];
    const w = main.replace(/[.!]$/, '').trim();
    if (!nums(w).length) {                       // words ("hexagon", "half past 7"), a sign ("<"), a list of words
      if (n === 1 && w.length <= 28) return [w];
      const parts = w.split(/\s*(?:,|·|;|\|)\s*/).filter(Boolean);
      if (parts.length === n && parts.every(p => p.length <= 20)) return parts;
    }
    return null;
  }
  // number sentences: "6 + 1 = 7. 7 marbles" gives 6, 1, 7 for "[ ] + [ ] = [ ]", never 1 + 7 = 7 (the page builder has the
  // same rule: render_sheet2._true_answers)
  const N1 = '\\d[\\d,]*(?:\\.\\d+)?', SUM1 = N1 + '(?:\\s*[-+×÷]\\s*' + N1 + ')*';
  const SENT = new RegExp('(?:^|[a-z.:;?!]\\s)\\s*(' + SUM1 + '(?:\\s*=\\s*' + SUM1 + ')+)(?!\\s*[-+×÷=/%²³(]|[\\d,.]*\\d|\\s*r\\b|\\s*\\?|\\s*(?:tens?|ones?|hundreds?|thousands?|tenths?|hundredths?)\\b)', 'gi');
  function sumOf(x) {                            // × and ÷ first, then + and −
    const t = x.replace(/,/g, '').match(/\d+(?:\.\d+)?|[-+×÷]/g), s = [+t[0]];
    for (let i = 1; i < t.length; i += 2) { const v = +t[i + 1]; if (t[i] === '×') s.push(s.pop() * v); else if (t[i] === '÷') s.push(s.pop() / v); else s.push(t[i] === '-' ? -v : v); }
    return s.reduce((a, b) => a + b, 0);
  }
  function badLines(boxes, vals) {               // the lines of these boxes that make a false number sentence
    const SEL = '.box, .sbox, .mg-blank', lines = new Set(boxes.map(b => b.parentNode.closest('p, .frame, .u, li, .cband, .atxt, .ctxt, .wtxt, .etxt, .say') || b.parentNode));
    return [...lines].filter(l => {
      const c = l.cloneNode(true), was = [...l.querySelectorAll(SEL)];
      [...c.querySelectorAll(SEL)].forEach((x, i) => x.replaceWith(' ' + (/^\d/.test(vals.get(was[i]) || '') ? vals.get(was[i]) : '\u25a1') + ' '));
      c.querySelectorAll('.jbox').forEach(x => x.replaceWith(' ' + (x.getAttribute('data-an') || x.textContent.replace(/\s+/g, '')) + ' '));      // one box per digit
      c.querySelectorAll('.sfrac').forEach(x => x.replaceWith(' / ')); c.querySelectorAll('.answer, template, svg').forEach(x => x.remove());
      const t = flat(textOf(c)); let m; SENT.lastIndex = 0;
      while ((m = SENT.exec(t))) {
        const v = m[1].split('=').map(sumOf), q = m[1].replace(/,/g, '').match(/^(\d+)\s*÷\s*(\d+)\s*=\s*(\d+)$/);
        if (q && Math.floor(q[1] / q[2]) === +q[3]) continue;      // the quotient of a problem with a remainder
        if (/\bof\s*$/.test(t.slice(0, m.index + m[0].indexOf(m[1])))) continue;                        // "1/4 of 8 = 2"
        if (!/[-+×÷]/.test(m[1])) return true;                     // "9 = 9" or "5 = 9" is no sentence: the space holds words or letters ("x + 5 = 9")
        if (v.some(x => Math.abs(x - v[0]) > 1e-9)) return true;
      }
      return false;
    });
  }
  const cache = new WeakMap();
  // the words or numbers just left and right of an answer space, on its own line (in a sentence or in a drawing)
  function sides(s) {
    if (!(s instanceof SVGElement) && !(s.closest && s.closest('svg'))) { const a = around(s); return [a.before, a.after]; }
    const sv = s.closest('svg'), r = s.getBoundingClientRect(), near = { l: null, r: null };
    if (!sv || !r.width) return ['', ''];
    sv.querySelectorAll('text').forEach(x => { if (x.dataset.mg || !x.textContent.trim()) return; const q = x.getBoundingClientRect(), y = q.top + q.height / 2;
      if (y < r.top - r.height * .3 || y > r.bottom + r.height * .3) return;
      if (q.right <= r.left + 2) { if (!near.l || q.right > near.l.e) near.l = { e: q.right, t: x.textContent }; }
      else if (q.left >= r.right - 2) { if (!near.r || q.left < near.r.e) near.r = { e: q.left, t: x.textContent }; } });
    return [near.l ? near.l.t : '', near.r ? near.r.t : ''];
  }
  // "405 [ ] 450", answer "405 < 450": each space between two values takes the sign only, never a number (null: not a compare problem)
  const asksSign = prob => /<\s*(,|or)\s*>|>\s*(,|or)\s*<|<\s*(,|or)?\s*=|=\s*,\s*[<>]/.test(prompt(prob));
  // the sign's circle in a picture whose other spaces are marked ("1/2 = [ ]/8", then "1/2 ( ) 3/8"): svgCells reads the marked ones only
  const signRings = prob => [...prob.querySelectorAll('svg[data-write] circle:not([data-cell])')].filter(c => c.closest('svg').querySelector('[data-cell="1"]') && !c.dataset.mg && !inDefs(c) && !c.closest('.answer') &&
    WHITE.test(c.getAttribute('fill') || '') && c.hasAttribute('stroke') && +c.getAttribute('r') >= 12 && sides(c).every(x => /\d/.test(x)));
  function signsFor(prob, ans, slots) {
    if (!slots.length) return null;
    const ask = asksSign(prob), main = flat(noParen(ans || '')), sg = main.match(/[<>=]/g) || [];
    if (ask && slots.length === 1 && !sg.length && /^(=?\s*\((both|the same)\b|\.\s)/i.test(flat(ans || ''))) return ['='];   // the answer line's "= (both are 6)": its = is not kept
    const lead = ask && slots.length === 1 && /^([<>=])\s*:/.exec(main); if (lead) return [lead[1]];      // ">: 7 hundreds > 5 hundreds"
    const sq = x => flat(x).replace(/\s+/g, '').toLowerCase(), parts = main.split(/[<>=]/).map(sq);
    if (sg.length === slots.length && slots.every((s, i) => {
      const [a, b] = sides(s).map(sq); if (/[<>=]$/.test(a) || /^[<>=]/.test(b)) return false;
      if (ask && slots.length === 1) return true;
      return a && b && parts[i] && parts[i + 1] && (a.endsWith(parts[i]) || parts[i].endsWith(a)) && (b.startsWith(parts[i + 1]) || parts[i + 1].startsWith(b));
    })) return sg;
    // one circle for the sign, and spaces for the working ("2/3 = [ ]/6", then "5/6 ( ) 2/3"): the answer's last comparison is the circle's
    if (!ask) return null;
    const mid = s => { const [a, b] = sides(s).map(sq); return !!a && /\d/.test(b) && !/[<>=]$/.test(a) && !/^[<>=]/.test(b); };   // between two values
    const cl = main.split(/\s*(?:,(?!\d)|;|·|\.(?!\d)|\bso\b|\bbecause\b)\s*/).filter(Boolean), at = cl.map(c => (c.match(/[<>=]/g) || []).length === 1).lastIndexOf(true);
    const one = cl.filter(c => (c.match(/[<>=]/g) || []).length === 1);
    if (slots.length > 1 && one.length === slots.length && slots.every(mid)) return one.map(c => c.match(/[<>=]/)[0]);      // "19 < 90 · 80 > 9", printed as "8 tens ( ) 9 ones"
    let ring = slots.length === 1 ? slots.filter(s => { const [a, b] = sides(s).map(sq); return !/[<>=]$/.test(a) && !/^[<>=]/.test(b); }) : slots.filter(s => /^(circle|ellipse)$/i.test(s.tagName)); if (!ring.length) ring = slots.filter(mid);
    if (at < 0 || ring.length !== 1) return null;
    const rest = cl.filter((c, i) => i !== at).join(' ; '), fr = x => (x.match(/\d+\s*\/\s*\d+/g) || []).map(sq), said = fr(cl[at]), free = [...new Set(fr(rest))].filter(x => !said.includes(x)), n = nums(rest);
    return slots.map(s => {
      if (s === ring[0]) return cl[at].match(/[<>=]/)[0];
      const sv = s.closest && s.closest('svg'), r = s.getBoundingClientRect();
      const low = sv && [...sv.querySelectorAll('text')].find(x => { if (x.dataset.mg) return false; const q = x.getBoundingClientRect(), y = q.top + q.height / 2; return Math.abs(q.left + q.width / 2 - r.left - r.width / 2) < r.width / 2 && y > r.bottom && y - r.bottom < r.height * 1.5; });
      if (low) { const k = free.findIndex(x => x.endsWith('/' + low.textContent.trim())); return k < 0 ? '' : free.splice(k, 1)[0].split('/')[0]; }
      return slots.length === 2 && n.length ? n[0] : '';      // no clear value: the space stays empty, never a guess
    });
  }
  function solve(prob, ans, sheet) {
    const kept = cache.get(prob); if (kept && [...kept.boxes, ...kept.cells].every(s => s.isConnected)) return kept;      // new numbers in the slide bring new boxes (newnums.js)
    const S = slotsOf(prob, sheet), vals = new Map();
    S.cells = S.cells.filter(c => c.getAttribute('opacity') !== '0');      // an unseen box only says "no boxes on this drawing"
    const seen = nums(textOf(prob));
    const pre = b => b.getAttribute && b.getAttribute('data-an');
    [...S.boxes, ...S.cells].forEach(b => { if (pre(b)) vals.set(b, pre(b)); });      // the builder wrote the answer on the space
    // a space in a stacked fraction takes the answer's fraction with the same printed part ("2/4 = [ ]/8")
    S.boxes.forEach(b => { if (!vals.has(b) && b.closest('.sfrac')) { const v = byFraction(b, ans || ''); vals.set(b, v || ''); } });
    const own = b => S.boxes.includes(b) && !pre(b);
    if (asksSign(prob)) { const c = signRings(prob).filter(x => !S.cells.includes(x)); if (c.length === 1) S.cells.push(c[0]); }
    const open = S.more.length ? [] : [...S.cells, ...S.boxes].filter(b => !vals.has(b)), signs = signsFor(prob, ans, open);
    if (signs) open.forEach((b, i) => vals.set(b, signs[i]));
    const tryMap = (list, a) => {
      const v = assign(list.length, a, seen); if (!v) return false;
      const free = list.filter(s => !vals.has(s)), put = w => list.forEach((s, i) => { if (free.includes(s)) vals.set(s, w[i]); }), bx = free.filter(own);
      const ok = () => !bx.length || !badLines(bx, vals).length;
      put(v); if (ok()) return true;
      const t = nums(a);                         // the numbers next to each other in the answer that make it true
      for (let i = 0; i + list.length <= t.length; i++) { put(t.slice(i, i + list.length)); if (ok()) return true; }
      free.forEach(s => vals.delete(s)); return false;
    };
    const fill = cells => {
      const all = [...cells, ...S.boxes].filter(b => !b.closest || !b.closest('.sfrac'));   // the picture comes first on the page
      if (ans && all.length && !all.every(s => vals.has(s))) {
        if (!tryMap(all, ans)) {
          const rest = S.boxes.filter(b => !vals.has(b) && !b.closest('.sfrac'));
          let a2 = noParen(ans); S.boxes.forEach(b => { if (pre(b)) a2 = a2.replace(new RegExp('(^|[^\\d])' + pre(b).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\d])'), '$1 '); });
          if (cells.length && !tryMap(cells, ans)) tryMap(cells, a2);
          if (rest.length) tryMap(rest, cells.length ? ans : a2) || tryMap(rest, a2);
        }
      }
      if (ans) {
        S.boxes.forEach(b => { if (!vals.has(b)) { const v = byContext(b, ans); if (v) vals.set(b, v); } });
        const free = cells.filter(c => !vals.has(c));
        if (free.length >= 2 && free.length === cells.length && !/\d\s*\/\s*\d/.test(ans)) {      // one number, one digit per cell (a column method)
          const t = nums(noParen(ans)).filter(x => !seen.includes(x)), dg = t.join('').replace(/\D/g, '');
          if (dg.length === free.length && t.length <= 3 && words(noParen(ans)) <= 3) free.forEach((c, i) => vals.set(c, dg[i]));
        }
      }
    };
    if (!S.more.length) fill(S.cells);
    else {
      if (ans) lineVals(S.more, ans, vals);
      // the picture's empty parts are the parts of the sum below it ("32 × 3 = [90] + [6] = [96]": 90 and 6)
      const sum = S.more.find(g => g.line && /^[^+]*(=|^)[^=]*\+[^=]*(=[^=+]*)?$/.test([...g.svg.querySelectorAll('text')].map(t => t.textContent.trim()).join(' ')) && g.cells.every(c => vals.has(c)));
      if (sum) {
        const ks = [...sum.svg.querySelectorAll('rect, text')], end = ks.map(k => k.textContent.trim()).lastIndexOf('='), plus = ks.findIndex(k => k.textContent.trim() === '+');
        const parts = sum.cells.filter(c => end < plus || ks.indexOf(c) < end);
        if (parts.length === S.cells.length && S.cells.every(c => !vals.has(c))) S.cells.forEach((c, i) => vals.set(c, vals.get(parts[i])));
      }
      S.more = S.more.filter(g => !g.line || g.cells.every(c => vals.has(c)));      // a number sentence is filled whole or not at all
      const left = S.more.flatMap(g => g.cells).filter(c => !vals.has(c)), first = [...S.cells, ...S.boxes].filter(b => !vals.has(b));
      if (first.length || !left.length) fill(S.cells);
      if (left.length && !first.every(b => vals.has(b))) { first.forEach(b => vals.delete(b)); fill([...S.cells, ...left]); if (!first.every(b => vals.has(b))) { [...first, ...left].forEach(b => vals.delete(b)); fill(S.cells); } }
      else if (left.length && !first.length) fill(left);
      S.cells.concat(left).forEach(c => { if (/=.*\w|\w.*=/.test(vals.get(c) || '')) vals.delete(c); });   // a whole number sentence never goes in one space
      S.cells = [...S.cells, ...S.more.flatMap(g => g.cells)];
    }
    badLines(S.boxes.filter(own), vals).forEach(l => S.boxes.forEach(b => { if (own(b) && l.contains(b)) vals.delete(b); }));   // never show a wrong number
    // a space drawn over (or under) a printed part of a fraction takes only its own part: "[ ]/12" gets 8, not 8/12
    S.cells.forEach(c => {
      const m = /^(\d+)\s*\/\s*(\d+)$/.exec(vals.get(c) || ''), sv = m && c.closest('svg'); if (!sv || pre(c)) return;
      const r = c.getBoundingClientRect(), cx = r.left + r.width / 2; if (!r.width) return;
      sv.querySelectorAll('text').forEach(x => { if (x.dataset.mg) return; const v = x.textContent.trim(), q = x.getBoundingClientRect(), mid = q.left + q.width / 2, y = q.top + q.height / 2;
        if (Math.abs(mid - cx) > r.width / 2) return;
        if (v === m[2] && y > r.bottom && y - r.bottom < r.height * 1.5) vals.set(c, m[1]);
        else if (v === m[1] && y < r.top && r.top - y < r.height * 1.5) vals.set(c, m[2]); });
    });
    // "2/5 = [ ] tenths" takes the number of tenths: 4, not 4/10
    S.boxes.forEach(b => { const m = /^(\d+)\/(\d+)$/.exec(vals.get(b) || ''), w = m && !(b instanceof SVGElement) && PARTS[m[2]]; if (w && new RegExp('^' + w + '\\b', 'i').test(flat(around(b).after))) vals.set(b, m[1]); });
    const ch = choicesOf(prob, sheet, ans);
    const r = { vals, boxes: S.boxes, cells: S.cells, choices: ch.all, right: ch.right, ans: ans || '' };
    // a number below 0 keeps its sign ("5 − 8 = [ ]", answer −3): only when the answer's numbers are the spaces' numbers, one by one
    const fa = flat(noParen(ans || '')), sg = [...fa.matchAll(/(^|[\s,;=])(-?)(\d[\d,]*(?:\.\d+)?)/g)], sl = [...S.boxes, ...S.cells];
    const one = sg.length === 1;
    if (sg.some(m => m[2]) && (one || sg.length === sl.length) && nums(fa).length === sg.length && sl.length && sl.every((b, i) => (vals.get(b) || (one ? sg[0][3] : '')) === sg[one ? 0 : i][3].replace(/,$/, '')))
      sl.forEach((b, i) => { if ((vals.get(b) || (sl.length === 1 && /^-\d[\d,.]*$/.test(fa))) && sg[one ? 0 : i][2] && (b instanceof SVGElement || !/-$/.test(flat(around(b).before)))) vals.set(b, '\u2212' + (vals.get(b) || fa.slice(1))); });
    cache.set(prob, r); return r;
  }
  // ----- choices: the sheet's choice boxes; on the slides, the words of a "Circle ..." problem's frame -----
  function items(ans) {
    const o = noParen(ans).split(/\s*(?:,(?!\d{3})|·|;|\||\band\b|\bor\b|\.(?=\s|$))\s*/i).map(norm).map(s => s.replace(/^(circle|(?:tick|check(?: off)?)|choose)\s+/, '')).filter(Boolean);
    return o.concat(o.map(s => s.replace(/^(the|a|an)\s+/, '')).filter(s => !o.includes(s)));   // "the pear" is the choice "pear"
  }
  function choicesOf(prob, sheet, ans) {
    const it = ans ? items(ans) : [], whole = norm(noParen(ans || ''));
    if (sheet) {
      const all = [...prob.querySelectorAll('.choices .ch, .pick')];
      if (!all.length || !ans) return { all, right: [] };
      const txt = c => norm(textOf(c)), bare = t => t.replace(/^\(?[a-d]\)\s*/, ''), letter = t => (t.match(/^\(?([a-d])\)/) || [])[1];
      let right = all.filter(c => { const t = txt(c); return it.includes(t) || it.includes(bare(t)) || (letter(t) && it.includes(letter(t))); });
      if (!right.length) {
        const starts = all.filter(c => { const t = bare(txt(c)); return t && new RegExp('^' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![a-z0-9])').test(whole); });
        if (starts.length === 1) right = starts;
      }
      return { all, right };
    }
    if (!ans || !/\b(circle|choose|(?:tick|check(?: off)?)|which|pick|true or false|yes or no|odd one)\b/i.test(prompt(prob))) return { all: [], right: [] };
    const frames = [...prob.querySelectorAll('.frame')].filter(f => !f.querySelector('.sbox, .mg-blank'));
    return { all: frames, right: frames.length ? it : [] };
  }

  // ----- show / hide -----
  function fitText(host, span, inside) {   // inside: words stay inside the box's lines, on more than one line where that is easier to read (Show answer)
    const h = host.clientHeight || 30;
    const around = parseFloat(host.ownerDocument.defaultView.getComputedStyle(host.parentNode).fontSize) || 0;   // the line's own type size
    let fs = Math.max(10, h * 0.78, Math.min(around * 0.8, h * 1.3)); span.style.fontSize = fs + 'px';
    // shrink a long answer to the box's width (measured on screen: the text's own width, not its box's)
    const r = span.ownerDocument.createRange(); r.selectNodeContents(span);
    const B = host.getBoundingClientRect(), W = B.width, words = inside && /[a-z]{2}/i.test(span.textContent), snug = words || LIST.test(span.textContent), max = snug ? 0.94 : 1.1, to = snug ? 0.92 : 1.05;
    for (let n = 0; n < 6 && W; n++) { const tw = r.getBoundingClientRect().width; if (tw <= W * max) break; fs *= Math.max(0.5, W * to / tw); span.style.fontSize = fs + 'px'; }
    if (!words || !/\s/.test(span.textContent) || fs > h * 0.42) return;
    span.style.whiteSpace = 'normal'; span.style.textAlign = 'center';
    for (let q = h * 0.42; q > fs * 1.15; q *= 0.92) { span.style.fontSize = q + 'px'; const b = r.getBoundingClientRect(); if (b.width <= W * 0.94 && b.height <= B.height * 0.94) return; }
    span.style.whiteSpace = ''; span.style.fontSize = fs + 'px';
  }
  // words with a fraction in them ("1/2 > 1/3"): the top number stands over the bottom number, as everywhere on the slides
  function fracText(e, v) {
    const d = e.ownerDocument; e.textContent = '';
    String(v).split(/(\d+\/\d+)(?![\d/])/).forEach((x, i) => { if (i % 2) { const f = d.createElement('span'); f.className = 'mg-fr'; x.split('/').forEach(n => { const s = d.createElement('span'); s.textContent = n; f.appendChild(s); }); e.appendChild(f); } else if (x) e.appendChild(d.createTextNode(x)); });
  }
  function showSlot(slot, v, like) {            // like: the picture's own numbers set the size (Show answer)
    const d = slot.ownerDocument;
    slot.setAttribute('data-mg-on', '1');
    if (slot instanceof d.defaultView.SVGElement) {
      const t = d.createElementNS('http://www.w3.org/2000/svg', 'text'), bb = slot.getBBox();
      const cx = bb.x + bb.width / 2, cy = bb.y + bb.height / 2;
      t.setAttribute('x', cx); t.setAttribute('y', cy); t.setAttribute('text-anchor', 'middle'); t.setAttribute('dominant-baseline', 'central');
      t.setAttribute('font-family', 'Andika, sans-serif'); t.setAttribute('font-weight', '700'); t.setAttribute('fill', like ? '#c62828' : ANS);
      if (slot.getAttribute('transform')) t.setAttribute('transform', slot.getAttribute('transform'));
      let fs = Math.min(bb.height * 0.62, bb.width * 0.62); if (like) { const z = [...slot.ownerSVGElement.querySelectorAll('text')].filter(x => !x.dataset.mg && /\d/.test(x.textContent)).map(x => parseFloat(getComputedStyle(x).fontSize) || 0); if (z.length) fs = Math.min(fs, Math.max(...z)); }
      const fr = like && /^(?:(\d+) )?(\d+)\/(\d+)$/.exec(v);   // 2 3/8 as the pictures print it: the top number over the bottom number
      if (fr) {
        const w = Math.max(fr[2].length, fr[3].length) * 0.6 + 0.3, W = (fr[1] ? fr[1].length * 0.6 + 0.15 : 0) + w, z = Math.min(fs, bb.width * 0.86 / W, bb.height * 0.9 / 2.1);
        if (z > bb.height * 0.2) {
          const g = d.createElementNS('http://www.w3.org/2000/svg', 'g'), x0 = cx - W * z / 2, xf = x0 + (W - w / 2) * z;
          const put = (x, y, q, a) => { const e = t.cloneNode(); e.setAttribute('x', x); e.setAttribute('y', y); e.setAttribute('text-anchor', a || 'middle'); e.setAttribute('font-size', z); e.removeAttribute('transform'); e.dataset.mg = 'txt'; e.textContent = q; g.appendChild(e); };
          if (fr[1]) put(x0, cy, fr[1], 'start');
          put(xf, cy - z * 0.56, fr[2]); put(xf, cy + z * 0.58, fr[3]);
          const ln = d.createElementNS('http://www.w3.org/2000/svg', 'rect'); ln.dataset.mg = 'txt';
          for (const [k, q] of [['x', xf - w * z / 2], ['y', cy - z * 0.035], ['width', w * z], ['height', z * 0.07], ['fill', '#c62828']]) ln.setAttribute(k, q);
          g.appendChild(ln); if (slot.getAttribute('transform')) g.setAttribute('transform', slot.getAttribute('transform'));
          g.dataset.mg = 'txt'; g.style.pointerEvents = 'none'; slot.after(g); slot._mg = g; return;
        }
      }
      const tl = like && /^tally (\d+)$/.exec(v);   // "tally 8": a gate of 5 and 3 marks
      if (tl) {
        const N = +tl[1], X = i => i % 5 + Math.floor(i / 5) * 5.6, W = X(N - 1) - (N % 5 ? 0 : 1) || 1, z = Math.min(bb.height * 0.62, bb.width * 0.84 / W * 3), st = Math.min(z / 3, bb.width * 0.84 / W), x0 = cx - W * st / 2, y0 = cy - z / 2;
        let p = ''; for (let i = 0; i < N; i++) p += i % 5 < 4 ? `M${x0 + X(i) * st} ${y0}v${z}` : `M${x0 + (X(i) - 4.5) * st} ${y0 + z * 0.78}L${x0 + (X(i) - 0.5) * st} ${y0 + z * 0.22}`;
        const e = d.createElementNS('http://www.w3.org/2000/svg', 'path');
        for (const [k, q] of [['d', p], ['fill', 'none'], ['stroke', '#c62828'], ['stroke-width', z * 0.09], ['stroke-linecap', 'round']]) e.setAttribute(k, q);
        if (slot.getAttribute('transform')) e.setAttribute('transform', slot.getAttribute('transform'));
        e.dataset.mg = 'txt'; e.style.pointerEvents = 'none'; slot.after(e); slot._mg = e; return;
      }
      t.setAttribute('font-size', fs);
      t.textContent = v; t.dataset.mg = 'txt'; t.style.pointerEvents = 'none'; slot.after(t); slot._mg = t;
      const sr = slot.getBoundingClientRect();          // the "?" printed in the space goes while its answer shows
      slot._mgq = [...slot.closest('svg').querySelectorAll('text')].filter(q => { if (q.dataset.mg || q.textContent.trim() !== '?') return false; const r = q.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2; return x > sr.left && x < sr.right && y > sr.top && y < sr.bottom; });
      slot._mgq.forEach(q => { q.style.visibility = 'hidden'; });
      const tw = t.getBBox().width; if (tw > bb.width * 0.9) t.setAttribute('font-size', fs * bb.width * 0.88 / tw);
      return;
    }
    if (slot.matches('.cq')) { const s = d.createElement('span'); s.className = 'mg-a inl'; s.textContent = v; slot.appendChild(s); slot._mg = s; return; }
    const dcs = slot.matches('.dstrip') ? [...slot.querySelectorAll('.dc')] : [];
    const digits = String(v).replace(/[^\d]/g, '').split('');
    if (dcs.length && digits.length === dcs.length) {
      slot._mg = dcs.map((c, i) => { c.classList.add('mg-host'); const s = d.createElement('span'); s.className = 'mg-a'; s.textContent = digits[i]; c.appendChild(s); fitText(c, s); return s; });
      return;
    }
    slot.classList.add('mg-host');
    const s = d.createElement('span'); s.className = 'mg-a' + (slot.matches('.mg-blank') ? ' blank' : ''); fracText(s, v); slot.appendChild(s);
    if (like && !slot.matches('.mg-blank')) growTo(slot, s, v);
    fitText(slot, s, like); slot._mg = s;
    if (s.querySelector('.mg-fr')) {      // a stacked fraction: the box is taller while its answer shows; what stands round it does not move
      const h = slot.offsetHeight, c = getComputedStyle(slot), m = [parseFloat(c.marginTop) || 0, parseFloat(c.marginBottom) || 0]; slot._mgh = ['height', 'marginTop', 'marginBottom'].map(k => [k, slot.style[k]]);
      slot.style.height = h * 1.5 + 'px'; slot.style.marginTop = m[0] - h * .25 + 'px'; slot.style.marginBottom = m[1] - h * .25 + 'px';
      const f = parseFloat(s.style.fontSize) || 0, q = slot.clientHeight * .54; if (f > q) s.style.fontSize = q + 'px';
    }
  }
  const LIST = /\d, \d.*, |^\d+, \d+$|\d to \d/;      // 3, 4, 5 or 1,231 to 1,234: more than one answer (never 1,234)
  // a word or a long number in a small box of a sentence: the box gets wider while its answer shows, so the answer is easy to read
  function growTo(slot, s, v) {
    const r = slot.getBoundingClientRect(), k = slot.offsetWidth / (r.width || 1); if (!slot.offsetWidth || v.length < 3) return;
    const h = slot.clientHeight || 30; s.style.fontSize = Math.max(10, h * 0.78, Math.min((parseFloat(getComputedStyle(slot.parentNode).fontSize) || 0) * 0.8, h * 1.3)) + 'px';
    const g = slot.ownerDocument.createRange(); g.selectNodeContents(s); const need = g.getBoundingClientRect().width * k * 1.08 + 14; if (need <= slot.offsetWidth) return;
    const old = slot.style.width, sec = slot.closest('section, .ypi') || slot.parentNode, line = slot.parentNode, S = sec.getBoundingClientRect(), top = line.getBoundingClientRect().height;
    const e = slot.ownerDocument.createRange(); slot._mgw = old;
    // every answer of a "find all" problem in one box: the box takes the whole list, and the whole line gets smaller if it must
    const fr = LIST.test(v) && slot.closest('.frame');
    if (fr) {
      const z0 = fr._mgz ? fr._mgz.at : +getComputedStyle(fr).zoom || 1, w0 = parseFloat(fr.style.width) || 0, H = fr.getBoundingClientRect().height, B = (fr.closest('.fillin') || sec).getBoundingClientRect();
      if (!fr._mgz) fr._mgz = { zoom: fr.style.zoom, width: fr.style.width };
      slot.style.width = need + 'px';
      for (const z of [1, 0.93, 0.86, 0.8, 0.74, 0.68, 0.62, 0.56, 0.5, 0.45, 0.4]) {
        fr.style.zoom = fr._mgz.at = z0 * z; if (w0) fr.style.width = w0 / z + 'px';
        e.selectNodeContents(fr); const b = e.getBoundingClientRect();
        if (b.right <= B.right + 4 && b.left >= B.left - 4 && b.height <= H * 1.05) return;
      }
      slot.style.width = old; Object.assign(fr.style, { zoom: fr._mgz.zoom, width: fr._mgz.width }); fr._mgz = null;
    }
    for (const f of [1, 0.85, 0.7, 0.58, 0.47, 0.38]) {   // no room at full size: the widest box that fits, with smaller words
      if (need * f <= slot.offsetWidth) break;
      slot.style.width = need * f + 'px'; e.selectNodeContents(line); const b = e.getBoundingClientRect();
      if (!(b.right > S.right - 4 || b.left < S.left + 4 || b.bottom > S.bottom - 2 || line.getBoundingClientRect().height > top * 1.05)) return;
      slot.style.width = old;
    }
    slot._mgw = undefined;
  }
  function hideSlot(slot) {
    slot.removeAttribute('data-mg-on'); if (slot._mgh) { slot._mgh.forEach(([k, v]) => { slot.style[k] = v; }); slot._mgh = null; }
    if (slot._mgw !== undefined) { slot.style.width = slot._mgw; slot._mgw = undefined; }
    const fr = slot.closest('.frame'); if (fr && fr._mgz && !fr.querySelector('[data-mg-on]')) { fr.style.zoom = fr._mgz.zoom; fr.style.width = fr._mgz.width; fr._mgz = null; }
    [].concat(slot._mg || []).forEach(x => x.remove()); slot._mg = null; (slot._mgq || []).forEach(q => { q.style.visibility = ''; }); slot._mgq = null;
    slot.querySelectorAll && slot.querySelectorAll('.mg-a').forEach(x => x.remove());
    if (slot.nextSibling && slot.nextSibling.dataset && slot.nextSibling.dataset.mg === 'txt') slot.nextSibling.remove();
  }
  function unwrap(s) { const p = s.parentNode; if (!p) return; s.replaceWith(s.ownerDocument.createTextNode(s.textContent)); p.normalize(); }
  function ringWords(frames, words) {        // slides: a ring round each right word in the frame
    const made = [];
    frames.forEach(f => {
      const w = f.ownerDocument.createTreeWalker(f, NodeFilter.SHOW_TEXT); const ns = []; while (w.nextNode()) ns.push(w.currentNode);
      ns.forEach(n => {
        const t = n.data.replace(/[’‘]/g, "'"); let best = null;
        words.forEach(x => { if (!x) return; const re = new RegExp('(^|[^\\w,])(' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/'/g, "['’‘]") + ')(?![\\w]|,\\d)', 'gi');
          let m; while ((m = re.exec(t))) { const at = m.index + m[1].length; if (!best || at < best.at) best = { at, len: m[2].length }; } });
        let node = n;
        while (best) {
          const mid = node.splitText(best.at), rest = mid.splitText(best.len);
          const s = f.ownerDocument.createElement('span'); s.className = 'mg-tok mg-circ'; mid.replaceWith(s); s.appendChild(mid); made.push(s);
          node = rest; const t2 = node.data.replace(/[’‘]/g, "'"); best = null;
          words.forEach(x => { if (!x) return; const re = new RegExp('(^|[^\\w,])(' + x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/'/g, "['’‘]") + ')(?![\\w]|,\\d)', 'gi');
            const m = re.exec(t2); if (m) { const at = m.index + m[1].length; if (!best || at < best.at) best = { at, len: m[2].length }; } });
        }
      });
    });
    return made;
  }
  // the Steps view (probsteps.js): the problem's answer (from its slide or sheet problem) in the box tapped, or under
  // the problem's words when no box was tapped. Tap again to hide it.
  function stepsAnswer() {
    let q = ''; try { q = window.AwsajSteps.state().problem; } catch (e) { }
    if (!q) return '';
    const el = document.querySelector(`#stage [data-q="${q}"]`);
    if (el) { const pr = el.matches(PROB_SEL) ? el : el.closest(PROB_SEL) || el.closest('section'); if (pr) { const a = slideAns({ kind: 'slide' }, pr); if (a) return a; } }
    for (const f of document.querySelectorAll('#sheet iframe.hframe')) { const d = f.contentDocument, e = d && d.querySelector(`[data-q="${q}"]`); if (e) { const a = sheetAns(e); if (a) return a; } }
    return '';
  }
  function stepsAnswerAt(ctx) {
    const box = boxOf(ctx);
    if (box && box.hasAttribute('data-mg-on')) { const v = stepsAnswer(); hideSlot(box); push(ctx, () => box.isConnected, () => showSlot(box, v), () => hideSlot(box)); return true; }
    const old = ctx.root.querySelector('[data-mg="note"]');
    if (old && !box) { old.remove(); return true; }
    const a = stepsAnswer();
    if (!a) { toast('No answer is stored for this problem.'); return true; }
    if (box) { showSlot(box, a); push(ctx, () => box.isConnected, () => hideSlot(box), () => showSlot(box, a)); return true; }
    // under the problem's words (its own line, so the words keep their width)
    const q = ctx.root.querySelector('.ps-q'), sc = ctx.root.querySelector('.ps-scroll') || ctx.root;
    const n = document.createElement('div'); n.className = 'mg-note'; n.dataset.mg = 'note'; n.textContent = 'Answer: ' + a;
    n.style.cssText = 'padding:0 .8em;font-size:var(--psf,28px)';
    if (q) q.after(n); else sc.prepend(n);
    const np = n.parentNode, nx = n.nextSibling;
    push(ctx, () => np.isConnected, () => n.remove(), () => { if (!n.isConnected) np.insertBefore(n, nx && nx.parentNode === np ? nx : null); });
    return true;
  }
  // a Regenerate card (regenbtns.js, in the pop-up over the slides or the PDF view): its own key, drawn by regenview.js in place of the
  // problem (Show answer, or a tap with Magic answer). The key's line for the teacher ("Common mistake: ...") stays off the board
  const rgCard = () => [...document.querySelectorAll('#ydpop .rgv, #rgpop .rgv')].find(c => c._rg && !c.closest('[hidden]')) || null;
  const rgOn = card => !!card._rgq;
  function regenAnswerAt(ctx, card) {
    const V = window.AwsajRegenView, pr = card._rg, body = card.querySelector('.rg-body');
    if (!V || !pr || !body) return false;
    if (rgOn(card)) { body.replaceChildren(...card._rgq); card._rgq = null; }
    else {
      let k; try { k = document.createElement('div'); k.innerHTML = V.problemHTML(pr, { key: true, scale: 1, avail: 760 }); } catch (e) { return false; }
      k.querySelectorAll('.rg-keynote').forEach(x => { if (/^(?:Key|Common mistake):/.test(x.textContent.trim())) x.remove(); });
      const plain = document.createElement('div'); plain.innerHTML = V.problemHTML(pr, { scale: 1, avail: 760 });
      if (plain.innerHTML === k.innerHTML && pr.answer != null) { const n = document.createElement('div'); n.className = 'mg-note'; n.textContent = 'Answer: ' + pr.answer; k.appendChild(n); }      // nothing in the problem shows its answer
      card._rgq = [...body.childNodes]; body.replaceChildren(...k.childNodes);
    }
    try { V.fit(card); const P = window.AwsajPlayer; if (P && P.fitPop && card.closest('#ydpop')) P.fitPop(); } catch (e) { }
    return true;
  }
  function answerAt(ctx) {
    if (ctx.kind === 'steps') return stepsAnswerAt(ctx);
    const rgc = ctx.el.closest && ctx.el.closest('.rgv');
    if (rgc) return regenAnswerAt(ctx, rgc);
    const el = ctx.el, sheet = ctx.kind === 'sheet';
    const prob = sheet ? el.closest('[data-q]') : (el.closest(PROB_SEL) || (ctx.kind === 'pop' ? ctx.root : el.closest('section')));
    if (!prob) return false;
    const ans = sheet ? sheetAns(prob) : slideAns(ctx, prob);
    const R = solve(prob, ans, sheet);
    // which space was tapped: a box, a cell of the picture, a choice
    let slot = R.boxes.find(b => b === el || b.contains(el)) || (sheet && el.closest('.calcA .cband') ? R.boxes.find(b => b.matches('.cq') && el.closest('.cband').contains(b)) : null);
    if (!slot && el.closest('svg, aw-more')) slot = R.cells.find(c => hits(c, ctx.x, ctx.y));
    if (slot) {
      if (slot.hasAttribute('data-mg-on')) { const v = R.vals.get(slot); hideSlot(slot); push(ctx, () => slot.isConnected, () => showSlot(slot, v), () => hideSlot(slot)); return true; }
      const v = R.vals.get(slot);
      if (v == null || v === '') { toast(R.ans ? 'No magic answer for this box. The answer: ' + R.ans : 'No answer is stored for this problem.'); return true; }
      showSlot(slot, v); push(ctx, () => slot.isConnected, () => hideSlot(slot), () => showSlot(slot, v)); return true;
    }
    // a paper's key view (paper.js): its choices and circle-the-answer words know the right one (.pp-right)
    const pch = el.closest('.pp-choices, .pp-circle');
    if (pch) {
      const rt = [...pch.querySelectorAll('.pp-right')]; if (!rt.length) { toast('The answer shows in the key view.'); return true; }
      const on = rt.some(c => c.classList.contains('mg-circ')); rt.forEach(c => c.classList.toggle('mg-circ', !on));
      push(ctx, () => pch.isConnected, () => rt.forEach(c => c.classList.toggle('mg-circ', on)), () => rt.forEach(c => c.classList.toggle('mg-circ', !on))); return true;
    }
    const tapCh = sheet ? R.choices.find(c => c === el || c.contains(el)) || (el.closest('.choices') && R.choices.length ? el : null) : R.choices.find(f => f.contains(el));
    if (tapCh) {
      if (sheet) {
        if (!R.right.length) { toast(R.ans ? 'The answer: ' + R.ans : 'No answer is stored for this problem.'); return true; }
        const on = R.right.some(c => c.classList.contains('mg-circ'));
        R.right.forEach(c => c.classList.toggle('mg-circ', !on));
        push(ctx, () => prob.isConnected, () => R.right.forEach(c => c.classList.toggle('mg-circ', on)), () => R.right.forEach(c => c.classList.toggle('mg-circ', !on)));
        return true;
      }
      const old = [...prob.querySelectorAll('.mg-tok')];
      const unring = () => prob.querySelectorAll('.mg-tok').forEach(unwrap), ring = () => { unring(); ringWords(R.choices, R.right); };
      if (old.length) { old.forEach(unwrap); push(ctx, () => prob.isConnected, ring, unring); return true; }
      const made = ringWords(R.choices, R.right);
      if (!made.length) { toast('The answer: ' + R.ans); return true; }
      push(ctx, () => prob.isConnected, unring, ring); return true;
    }
    return false;
  }

  /* ---------- coverage (for testing): every answer space on the sheet and the slides, and how many get an answer ---------- */
  function audit() {
    const out = { sheet: { boxes: 0, ok: 0, choices: 0, chOk: 0, html: 0, htmlOk: 0 }, slides: { boxes: 0, ok: 0, choices: 0, chOk: 0 }, miss: [] };
    document.querySelectorAll('#sheet iframe.hframe').forEach((fr, pi) => {
      const d = fr.contentDocument; if (!d) return;
      d.querySelectorAll('[data-q]').forEach(prob => {
        const R = solve(prob, sheetAns(prob), true), n = R.boxes.length + R.cells.length;
        const ok = [...R.boxes, ...R.cells].filter(s => R.vals.get(s) != null && R.vals.get(s) !== '').length;
        out.sheet.boxes += n; out.sheet.ok += ok;
        out.sheet.html += R.boxes.length; out.sheet.htmlOk += R.boxes.filter(s => R.vals.get(s) != null && R.vals.get(s) !== '').length;
        if (R.choices.length) { out.sheet.choices++; if (R.right.length) out.sheet.chOk++; }
        if (ok < n || (R.choices.length && !R.right.length)) out.miss.push({ p: pi + 1, q: prob.getAttribute('data-q'), n, ok, ch: R.choices.length, chOk: R.right.length, ans: R.ans.slice(0, 80), text: prompt(prob).slice(0, 60) });
      });
    });
    return out;
  }
  function auditSlide(i) {                   // the current slide (the caller shows each in turn)
    const sl = slides[i], o = { boxes: 0, ok: 0, choices: 0, chOk: 0 };
    if (!sl || /^(Title|Learn|Where we are)$/.test(sl.dataset.sec) || /answers/i.test((sl.querySelector('.bar span') || {}).textContent || '')) return o;
    const cells = [...sl.querySelectorAll(PROB_SEL)].filter(c => !c.matches('.ylist > li'));
    const probs = cells.length ? cells : [sl];
    probs.forEach(pr => {
      const R = solve(pr, slideAns({ kind: 'slide' }, pr), false), n = R.boxes.length + R.cells.length;
      o.boxes += n; o.ok += [...R.boxes, ...R.cells].filter(s => R.vals.get(s) != null && R.vals.get(s) !== '').length;
      if (R.choices.length) { o.choices++; if (R.right.length && ringWords(R.choices, R.right).length) { o.chOk++; pr.querySelectorAll('.mg-tok').forEach(unwrap); } }
    });
    return o;
  }


  /* ---------- Show answer (Tim, 5 Dec, night): the answer of every problem on screen, on any slide, warm-up, check, homework,
     pop-up or sheet (PDF view) page that has one. A slide with its own answer line (.answer) shows that line, as before;
     otherwise the answers go into the problems' boxes (as Magic answer does), the right choice gets a ring, and a problem
     with no box shows "Answer: ..." under it. Disabled only when no problem on screen has an answer. ---------- */
  const isSheet = () => pmode() === 'sheet';
  // Show answer works on the problem in focus only, and each problem keeps its own answer shown or hidden, so moving to the
  // next problem never brings answers up (Tim, 26 Dec). On the whole slide or page it works on all of them.
  const oneNow = () => { const A = window.AwsajAplus; return !(A && A.ready && A.one) || A.one(isSheet()); };
  function oneAt() {
    const P = window.AwsajPlayer; if (!P || !P.probs || !P.pick || isSheet() || P.popOpen()) return -1;
    const k = P.pick(); return k >= 0 && P.probs().length > 1 && oneNow() ? k : -1;
  }
  const STEP_SEL = '.aval, .ylist.ans .a';
  // S.cells: each problem is shown and hidden on its own; S.steps: the answers of an answers slide; S.line: the slide's answer line
  function ansScope() {
    if (isSheet()) {
      if (pdfOnlySheet()) return null;
      // just after Next the sheet is still scrolling: the answers belong on the page it is going to, not the one it leaves
      const nav = (window.AwsajPlayer || {}).nav, go = nav && nav.sheetGoing ? nav.sheetGoing() : -1;
      const pages = [...document.querySelectorAll('#sheet .spage')], pg = (go >= 0 && pages[go]) || visiblePage(), fr = pg && pg.querySelector('iframe.hframe'), d = fr && fr.contentDocument;
      if (!d || !d.body) return null;
      addCss(d);
      const all = [...d.body.querySelectorAll('[data-q]')].filter(q => !q.parentElement.closest('[data-q]')), Q = nav && nav.sheetQ && nav.sheetQ();
      const one = Q && pages[Q.p] === pg && oneNow() ? all.filter(q => q.dataset.q === Q.q) : [], probs = one.length ? one : all;
      return { kind: 'sheet', root: d.body, probs, cells: probs };
    }
    const pop = $('ydpop');
    if (pop && !pop.hidden) { const r = pop.querySelector('.ypi') || pop, st = [...r.querySelectorAll(STEP_SEL)]; return { kind: 'pop', root: r, probs: [r], steps: st.length ? st : null }; }
    const sec = slides[cur()]; if (!sec) return null;
    const cells = [...sec.querySelectorAll(PROB_SEL)], k = oneAt(), one = k >= 0 ? cells[k] : null;
    if (/answers/i.test((sec.querySelector('.bar span') || {}).textContent || '')) {
      const st = [...(one || sec).querySelectorAll(STEP_SEL)].filter(x => sec.contains(x));
      return { kind: 'slide', root: sec, probs: [], line: sec.querySelector('.answer'), steps: st.length ? st : null };
    }
    const line = sec.querySelector('.answer'), parts = line && cells.length > 1 ? lineParts(line, cells.length) : null;
    const probs = one ? [one] : cells.length ? cells : [sec];
    return { kind: 'slide', root: sec, probs, line, parts, all: cells, one: parts ? k : -1, cells: line ? null : probs };
  }
  // an exit ticket's answer line holds the answers of its two problems ("Answer: 48 and 84 | 360"): a part for each
  function lineParts(line, n) {
    let p = [...line.querySelectorAll(':scope > .lp')]; if (p.length) return p.length === n ? p : null;
    const m = line.innerHTML.match(/^(\s*Answer:\s*)?([\s\S]*)$/), t = m[2].split(/(\s\|\s)/); if (t.length !== 2 * n - 1) return null;
    line.innerHTML = (m[1] || '') + t.map((x, i) => `<span class="${i % 2 ? 'lps' : 'lp'}">${x}</span>`).join('');
    p = [...line.querySelectorAll(':scope > .lp')]; return p.length === n ? p : null;
  }
  // the exit ticket with the answers of problems `on` (their places) shown, the others hidden
  function showParts(S, on) {
    hideIn(S.root); S.all.forEach(c => c.classList.remove('ansoff')); S.line.hidden = !on.length;
    const cut = on.length && on.length < S.parts.length;
    S.parts.forEach((p, i) => p.classList.toggle('lpoff', !!cut && !on.includes(i)));
    S.line.querySelectorAll('.lps').forEach(x => x.classList.toggle('lpoff', !!cut));
    if (!on.length) return;
    fillLine(S);
    if (S.all.some(c => c.classList.contains('nn-on'))) S.all.forEach((c, i) => { if (on.includes(i) && !c.querySelector('.mg-pick') && cellShow(c)) { S.root.setAttribute('data-mg-red', '1'); S.root.setAttribute('data-mg-rev', '1'); } });      // new numbers in one of its problems (newnums.js)
    if (cut) S.all.forEach((c, i) => { if (!on.includes(i)) { hideIn(c); c.classList.add('ansoff'); } });
  }
  const partsOn = S => (S.line.hidden ? [] : S.all.map((c, i) => i).filter(i => !S.all[i].classList.contains('ansoff')));
  const probAns = (S, p) => { try { return S.kind === 'sheet' ? sheetAns(p) : slideAns({ kind: S.kind }, p); } catch (e) { return ''; } };
  // a paper's student view (paper.js): Show answer opens the key view at this question, the answer shown there
  // (not when the question slide carries its own answer line, as a warm-up paper's .pp-wans does: that line shows)
  const ownLine = () => { const sec = slides[cur()]; return !!(sec && sec.querySelector('.answer')); };
  const keyUrl = () => { const pp = L.paper; return pp && !pp.key && pp.keyUrl && !isSheet() && !ownLine() ? pp.keyUrl : ''; };
  const onQuestion = () => { const sec = slides[cur()]; return !!sec && sec.dataset.sec === 'Question'; };
  function ansHas() {
    const rg = rgCard(); if (rg) return !!window.AwsajRegenView;
    if (keyUrl()) return onQuestion();
    const S = ansScope(); if (!S) return false;
    if (S.steps || (S.line && S.kind === 'slide')) return true;
    return S.probs.some(p => !!probAns(S, p));
  }
  const isRev = p => p.getAttribute('data-mg-rev') === '1';
  function ansShown() {
    const rg = rgCard(); if (rg) return rgOn(rg);
    const S = ansScope(); if (!S) return false;
    if (S.steps) return !S.steps.some(x => x.classList.contains('stephide'));
    if (S.parts) { const on = partsOn(S); return S.one >= 0 ? on.includes(S.one) : on.length === S.all.length; }
    if (S.line && S.kind === 'slide') return !S.line.hidden;
    if (S.cells) return S.cells.some(isRev) && S.cells.every(p => isRev(p) || !probAns(S, p));
    return S.root.getAttribute('data-mg-rev') === '1';
  }
  // the spaces of one fraction or mixed number ("5 eighths − 2 eighths = [ ]": 3 eighths; "19/15 = [ ] [ ]/15": 1 and 4). True when all are filled
  const PARTS = ['', '', 'hal(?:f|ves)', 'thirds?', '(?:fourth|quarter)s?', 'fifths?', 'sixths?', 'sevenths?', 'eighths?', 'ninths?', 'tenths?', '', 'twelfths?']; PARTS[100] = 'hundredths?'; PARTS[1000] = 'thousandths?';
  // several drawn boxes and an answer such as "1 3/4" or "4/5, 4/7": the value of each box by its PLACE (top over bottom, a whole number
  // beside its fraction, then left to right and row by row), never by its order in the drawing. null when the places do not fit the answer
  function byPlace(all, main) {
    const want = []; main.replace(/(?:(\d+) )?(\d+)\s*\/\s*(\d+)|(\d[\d,]*(?:\.\d+)?)/g, (x, w, n, d, k) => { if (n) { if (w) want.push({ v: [w], by: true }); want.push({ v: [n, d] }); } else want.push({ v: [k.replace(/,$/, '')] }); });
    const B = all.map(s => { const r = s.getBoundingClientRect(); return { s, r, x: r.left + r.width / 2, y: r.top + r.height / 2 }; }); if (B.some(b => !b.r.width || !b.r.height)) return null;
    const under = b => B.filter(c => c !== b && Math.abs(c.x - b.x) < Math.min(b.r.width, c.r.width) * .3 && c.r.top > b.r.top + b.r.height * .7 && c.r.top - b.r.bottom < b.r.height * 1.2).sort((c, d) => c.r.top - d.r.top)[0];
    const units = [], used = new Set(), pairs = want.some(u => u.v.length === 2);
    B.sort((a, b) => a.r.top - b.r.top).forEach(b => { if (used.has(b)) return; used.add(b); const c = pairs && under(b); if (c && !used.has(c)) { used.add(c); units.push({ b: [b, c], x: b.x, top: b.r.top, end: c.r.bottom, l: Math.min(b.r.left, c.r.left), r: b.r.right }); } else units.push({ b: [b], x: b.x, top: b.r.top, end: b.r.bottom, l: b.r.left, r: b.r.right }); });
    // rows: units whose heights overlap
    const rows = []; units.sort((a, b) => a.top - b.top).forEach(u => { const m = (u.top + u.end) / 2, row = rows.find(w => m > w.top && m < w.end || (w.top + w.end) / 2 > u.top && (w.top + w.end) / 2 < u.end); if (row) { row.u.push(u); row.top = Math.min(row.top, u.top); row.end = Math.max(row.end, u.end); } else rows.push({ u: [u], top: u.top, end: u.end }); });
    const line = rows.flatMap(w => w.u.sort((a, b) => a.x - b.x));
    if (line.length !== want.length || line.some((u, i) => u.b.length !== want[i].v.length)) return null;
    if (want.some((w, i) => w.by && (line[i + 1].l - line[i].r > (line[i].r - line[i].l) * 1.5 || line[i + 1].l < line[i].r - 2 || line[i].top > line[i + 1].end || line[i].end < line[i + 1].top))) return null;      // the whole number stands beside its fraction
    // a table with gaps in more than one row and column: its key may go row by row or column by column ("4, 10, 9, 32" for bicycles and
    // wheels), so it fills only when both ways are the same, or when the numbers go up (or down) row by row, as on a number track
    const cols = rows.length > 1 ? [...line].sort((a, b) => Math.abs(a.x - b.x) < Math.min(a.r - a.l, b.r - b.l) * .5 ? a.top - b.top : a.x - b.x) : line, num = want.map(w => (w.v.length === 1 ? +w.v[0].replace(/,/g, '') : NaN));
    if (cols.some((u, i) => u !== line[i]) && !num.every((k, i) => !i || k > num[i - 1]) && !num.every((k, i) => !i || k < num[i - 1])) return null;
    const out = new Map(); line.forEach((u, i) => u.b.forEach((b, k) => out.set(b.s, want[i].v[k]))); return all.map(s => out.get(s));
  }
  function wholeFrac(all, main) {
    main = main.replace(/[\u00bc-\u00be\u2150-\u215e]/g, c => ' ' + c.normalize('NFKD').replace('\u2044', '/')).replace(/\s+/g, ' ').trim();      // 1⅞
    const m = main.match(/^((?:(\d+) )?(\d+)\s?\/\s?(\d+))(?: = .*)?$/), w = !m && main.match(/^(\d+) ([a-z]+)(?: = .*)?$/i), wd = w ? PARTS.findIndex(x => x && new RegExp('^' + x + '$', 'i').test(w[2])) : -1;
    if (!m && !(w && wd > 0) || !all.length || all.some(s => s.hasAttribute('data-an'))) return false;
    const say = m ? m[1] : w[1] + ' ' + w[2], whole = m ? m[2] : undefined, top = m ? m[3] : w[1], low = m ? m[4] : String(wd);
    const line = all.filter(s => !(s instanceof SVGElement)), pic = all.filter(s => s instanceof SVGElement), put = [];
    if (line.length > 1) return false;
    if (line.length) {
      const b = line[0], { before, after } = around(b);
      if (b.closest('.sfrac') || /[\d/]$/.test(flat(before)) || /[a-z\d/]/i.test(flat(after))) return false;
      put.push([b, say]);
    }
    if (pic.length) {
      const svg = pic[0].closest('svg'); if (pic.some(c => c.closest('svg') !== svg)) return false;
      const R = pic.map(c => ({ c, r: c.getBoundingClientRect() })).sort((a, b) => a.r.left + a.r.width / 2 - b.r.left - b.r.width / 2), txt = [...svg.querySelectorAll('text')].map(t => t.textContent.trim());
      if (whole) { const first = R.shift(); if (R.some(x => x.r.left < first.r.right - 2)) return false; put.push([first.c, whole]); }
      R.sort((a, b) => a.r.top - b.r.top);
      if (R.length === 2 && Math.abs(R[0].r.left + R[0].r.width / 2 - R[1].r.left - R[1].r.width / 2) < 6) put.push([R[0].c, top], [R[1].c, low]);
      else if (R.length === 1 && txt.includes(low)) { const d = [...svg.querySelectorAll('text')].find(t => t.textContent.trim() === low && t.getBoundingClientRect().top > R[0].r.top + 4 && Math.abs(t.getBoundingClientRect().left + t.getBoundingClientRect().width / 2 - R[0].r.left - R[0].r.width / 2) < R[0].r.width / 2); if (!d) return false; put.push([R[0].c, top]); }
      else return false;
    }
    put.forEach(([s, v]) => { showSlot(s, v, true); s.setAttribute('data-mg-rev', '1'); });
    return true;
  }
  // the choices that the answer names, or none when it does not name them exactly
  function rightPills(pills, a) {
    const main = flat(noParen(a)), bare = t => t.replace(/^\(?[a-e]\)\s*/, ''), txt = pills.map(c => norm(textOf(c)));
    // True or False (Yes or No) asked for each of 2 or more sums: "True. False (4 + 5 = 9). True." gives one ring for each, in order
    const two = txt.length > 3 && txt.length % 2 === 0 && /^(true|yes)$/.test(txt[0]) && /^(false|no)$/.test(txt[1]) && txt.every((t, i) => t === txt[i % 2]);
    if (two) { const say = (noParen(String(a)).toLowerCase().match(/\b(?:true|false|yes|no)\b/g) || []); return say.length === txt.length / 2 && say.every(w => w === txt[0] || w === txt[1]) ? say.map((w, k) => pills[2 * k + (w === txt[0] ? 0 : 1)]) : []; }
    // "a) 2 × 7" for the choice 2 × 7 or the choice a, and "(0, 0)": the answer names one choice exactly
    const m = /^([a-e])\)\s*(.+)$/.exec(String(a).trim()), one = [m ? m[2] : String(a), m ? m[1] : ''].map(w => w && pills.filter((c, i) => txt[i] === norm(w))).find(r => r && r.length === 1);
    if (one) return one;
    // "wheel, door, window": every part names a choice, so all of them are right
    const list = main.split(/\s*,(?!\d{3})\s*|\s+and\s+/i).filter(Boolean).map(w => pills.filter((c, i) => txt[i] === norm(w)));
    if (list.length > 1 && list.every(r => r.length === 1) && new Set(list.map(r => r[0])).size === list.length) return list.map(r => r[0]);
    // the same words said another way: "the egg, at the top" for egg, "5 quarters" for 5 fourths (quarters)
    const plain = t => norm(String(t).replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\(.*$|,(?!\d{3}).*$/, '')).replace(/^the /, '').replace(/quarter/g, 'fourth'), same = pills.filter(c => plain(textOf(c)) === plain(a));
    if (same.length === 1) return same;
    const want = main.split(/\s*(?:,(?!\d{3})|;|\band\b)\s*/i).map(norm).filter(Boolean), it = items(a);
    const right = pills.filter((c, i) => txt[i] && (it.includes(txt[i]) || it.includes(bare(txt[i])))), got = right.map(c => norm(textOf(c)));
    return !right.length || right.length === pills.length || new Set(got).size !== got.length || right.length !== want.length ? [] : right;
  }
  // the answers slides (Warm-up answers, Check answers): the right choice has a red ring while its answer shows (player.css .mg-key)
  function ringKeys() {
    document.querySelectorAll('#stage :is(.acell, .ccell)').forEach(c => {
      const v = c.querySelector('.aval'), pills = [...c.querySelectorAll('.sch, .spick')]; if (!v || !pills.length) return;
      rightPills(pills, textOf(v).trim().replace(/^=\s*/, '')).forEach(x => x.classList.add('mg-key'));
    });
  }
  // a white part of a bar or a shape beside its shaded parts is not a space to write in
  function partOf(e) {
    if (!(e instanceof SVGElement) || e.getAttribute('data-cell') === '1') return false;
    const r = e.getBoundingClientRect(), T = [...e.ownerSVGElement.querySelectorAll('text')].map(t => t.getBoundingClientRect());
    return [...e.ownerSVGElement.querySelectorAll(e.tagName)].some(o => { if (o === e || WHITE.test(o.getAttribute('fill') || 'none')) return false; const q = o.getBoundingClientRect();
      return Math.abs(q.width - r.width) < 1.5 && Math.abs(q.height - r.height) < 1.5 && !T.some(t => t.left + t.width / 2 > q.left && t.left + t.width / 2 < q.right && t.top + t.height / 2 > q.top && t.top + t.height / 2 < q.bottom); });
  }
  // the spaces that a class can see (a problem that its picture writes too keeps its words hidden, data-dup), when the answer has one plain
  // reading for them: a fraction, a sign between two numbers, a number and its remainder, or one number
  function seenFill(p, a) {
    const see = e => e.getClientRects().length > 0, pair = String(a).trim().match(/^\(?([−-]?\d+)(?:, | and )([−-]?\d+)\)?$/);
    let main = flat(noParen(a)).replace(/^[a-e]\)\s*/, ''), all = slotsIn(p).filter(see);
    if (!all.length) all = [...p.querySelectorAll('svg')].flatMap(v => !v.parentElement.closest('svg') && /=/.test(textOf(v)) ? svgCells(v, true) : []).filter(see);
    if (!all.length || all.some(s => s.hasAttribute('data-mg-on'))) return false;
    const own = all.filter(s => s.hasAttribute('data-an')), mix = main.match(/^(\d+) (\d+\/\d+)$/), rest = all.filter(s => !own.includes(s));
    if (own.length && (!rest.length || wholeFrac(rest, main))) { own.forEach(s => { showSlot(s, s.getAttribute('data-an'), true); s.setAttribute('data-mg-rev', '1'); }); return true; }
    if (wholeFrac(all, main)) return true;
    // "2 1/6 = 1 [ ]/6": the whole number is there already
    if (mix && all.length === 1 && [...p.querySelectorAll('svg text')].some(t => see(t) && t.textContent.trim().split(/\s+/).pop() === mix[1]) && wholeFrac(all, mix[2])) return true;
    const sign = all.length === 1 && main.match(/^(\S+) ([<>=]) (\S+)$/), rem = all.length === 2 && main.match(/^(\d+) r (\d+)$/);
    const pic = [...p.querySelectorAll('svg text, .ctxt, .atxt, .wtxt')].filter(see).map(t => t.textContent).join(' ');
    // "[ ] tenths": 7 tenths
    const unit = all.length === 1 && main.match(/^(\d+) ([a-z]+)$/i); if (unit && new RegExp('\\b' + unit[2] + '\\s*$', 'i').test(pic)) main = unit[1];
    // a column sum: one box for each digit, side by side under the line
    const R = all.map(s => s.getBoundingClientRect()), inRow = all.length > 1 && /^\d[\d,]*$/.test(main) && R.every((r, i) => Math.abs(r.top - R[0].top) < r.height * .2 && (!i || r.left > R[i - 1].left && r.left - R[i - 1].right < r.width * 1.2));
    const v = pair && all.length === 2 ? [pair[1], pair[2]] : sign && !/[<>=]/.test(pic) ? [sign[2]] : rem ? [rem[1], rem[2]] : all.length === 1 && (/^\d[\d,.]*$/.test(main) || all[0].matches('.sbox') && /^\d+(, \d+)+$/.test(main)) ? [main]
      : inRow && main.replace(/,/g, '').length === all.length ? [...main.replace(/,/g, '')]
      : all.length > 1 && /^\d+(, \d+)+$/.test(main) && main.split(', ').length === all.length ? main.split(', ') : null;
    if (!v || all.some(partOf)) return false;
    if (all.length > 1 && !rem && !pair && all.some(s => s instanceof SVGElement)) { const q = inRow ? v : byPlace(all, main); if (!q || q.join() !== v.join()) return false; }
    if (pair && all.length === 2 && all.every(s => s instanceof SVGElement)) { const [x, y] = all.map(s => s.getBoundingClientRect()); if (y.left < x.right - 2 && y.top < x.bottom - 2) return false; }
    all.forEach((s, i) => { showSlot(s, v[i], true); s.setAttribute('data-mg-rev', '1'); });
    return true;
  }
  // You Do answers: each row is one of the You Do slides again. When its picture and choices are the same as on that slide, the
  // row gets the slide's own checked numbers, rings and drawn parts (show_answers.json, showpic). Nothing alike, or two slides alike: false
  function twinFill(c) {
    const SP = window.AwsajShowPic; if (!SP || !SP.drawAs || !(SP.pics(c).length || SP.choices(c).length)) return false;
    const g = SP.hash(c), ask = e => flat(prompt(e)).replace(/[^a-z\d]+/gi, '').toLowerCase(), q = ask(c), here = c.closest('section');
    let T = slides.filter(s => s !== here && s.dataset.sec === here.dataset.sec && s.querySelector('.answer') && !s.querySelector('.ylist.ans, .nn-on') && SP.hash(s) === g);
    if (T.length > 1 || !SP.pics(c).length) T = T.filter(s => ask(s) === q || ask(s).includes(q) || q.includes(ask(s)));
    if (T.length !== 1) return false;
    const s = T[0], key = slideKey(s), d = SHOWN[key]; let did = false;
    // the slide is out of sight now, so its spaces cannot be counted: the pictures are the same, so the row's own count tells. The
    // slide's extra pictures (aw-more, last in the list) are not in the row
    const v = d && (Array.isArray(d) ? d : d.v || []), n = slotsIn(c).length, m = shapesIn(c).length, more = s.querySelector('aw-more') && !c.querySelector('aw-more');
    if (v && (n === v.length || (more && n < v.length)) && (!d.at || more || m === shapesIn(s).length)) { putList(c, { ...(Array.isArray(d) ? {} : d), v: v.slice(0, n), at: Object.fromEntries(Object.entries(d.at || {}).filter(([i]) => +i < m)) }); did = !!c.querySelector('[data-mg-on], .mg-pick'); }
    if (SP.drawAs(c, s, key)) { c.setAttribute('data-mg-red', '1'); c.setAttribute('data-mg-rev', '1'); did = true; }
    return did;
  }
  // the answers slides again: the drawn boxes of the problem fill in while its answer shows (boxes with a place for each digit hold theirs already)
  function keyFill(v, on) {
    const c = v.matches('.aval') ? v.closest('.acell, .ccell') : v.closest('.ylist.ans > li'); if (!c) return;
    if (!on) { hideIn(c); return; }
    if (c.querySelector('.ringa') && !c.matches('.ccell')) return;
    try { if (c.matches('li') && twinFill(c)) return; } catch (e) { hideIn(c); }
    if (c.matches('li')) {      // You Do answers: the red ring round the right choice
      const pills = [...c.querySelectorAll('.q .sch, .q .spick')]; let right = pills.length ? rightPills(pills, textOf(v).trim().replace(/^=\s*/, '')) : [];
      // "No. 40 hundredths is more", "False: ...": the first word is the choice, when the problem asks it once ("8 · 16 · Yes, both are even": the part that says it)
      const w = !right.length && pills.length === 2 && (L => L.length === 1 && L[0])(textOf(v).split(/\s·\s/).map(x => /^(yes|no|true|false)\b/i.exec(x.trim())).filter(Boolean)); if (w) right = pills.filter(x => norm(textOf(x)) === norm(w[1]));
      if (pills.length) { if (right.length && right.length < pills.length) { right.forEach(x => x.classList.add('mg-pick')); c.setAttribute('data-mg-red', '1'); } return; }
      if (ringOne(c, textOf(v).trim())) { c.setAttribute('data-mg-red', '1'); return; }      // choices in the drawing
    }
    const held = [...c.querySelectorAll('.jbox')].some(b => b.getClientRects().length);
    try { const t = textOf(v).trim().replace(/^=\s*/, '') || '=', ring = !c.matches('li') && !c.querySelector('.sch, .spick') && ringOne(c, t); let did = ![...c.querySelectorAll('.ringa')].some(drawnText) && (seenFill(c, t) || (!held && cellFill(c, t)));      // (a number that the page holds drawn shows by itself)
      const box = [...c.querySelectorAll('.sbox')]; if (!did && c.querySelector('.ringa') && box.length === 1 && /^[-−]?(?:\d+ )?\d+(?:\/\d+)?$/.test(t)) { showSlot(box[0], t, true); box[0].setAttribute('data-mg-rev', '1'); did = true; }      // its picture holds the answer drawn: the space in the words
      // a Check problem: the same values in the same spaces as on its question slide (revealIn)
      if (!did && !held && c.matches('.ccell') && !/\/|\bor\b/.test(t.replace(/\s*\(.*?\)/g, '')) && ![...c.querySelectorAll('.ringa')].some(drawnText)) { const R = solve(c, t, false), S = [...R.boxes, ...R.cells], got = S.filter(s => R.vals.get(s)); if (!R.choices.length && got.length === S.length) got.forEach(s => { if (!s.hasAttribute('data-mg-on')) showSlot(s, R.vals.get(s), s instanceof SVGElement && /^\d+\/\d+$/.test(R.vals.get(s))); s.setAttribute('data-mg-rev', '1'); did = true; }); }
      if (did || ring) c.setAttribute('data-mg-red', '1'); } catch (e) { }      // (the same ring as on the slide before it)
  }
  const drawnText = e => /\S/.test(e.textContent) || (e.matches('use') && /\S/.test((e.ownerDocument.getElementById((e.getAttribute('href') || '').slice(1)) || {}).textContent || ''));
  // a Check or Warm-up problem without choice boxes: the red ring round its right choice (showpic.js), only when the answer names just one
  const ringOne = (p, a) => { try { return !!window.AwsajShowPic && window.AwsajShowPic.ringOne(p, a); } catch (e) { return false; } };
  function cellShow(p, S) {
    const a = probAns(S || { kind: 'slide' }, p); if (!a) return false;
    const right = rightPills([...p.querySelectorAll('.sch, .spick')].filter(x => !x.closest('.wansv')), a);
    if (right.length) { right.forEach(c => c.classList.add('mg-pick')); return true; }
    if (p.matches('.wcell') && p.querySelector('.ringa, .ringb')) return true;      // the page holds the answer drawn: it shows now (MARK_CSS)
    const r = ringOne(p, a); return cellFill(p, a) || r;
  }
  // a warm-up problem that holds its answer in its own boxes: its drawn number track fills too
  const cellTrack = p => { const a = probAns({ kind: 'slide' }, p); return !!a && cellFill(p, String(a).trim().replace(/^=\s*/, '')); };
  function cellFill(p, a) {
    const main = flat(noParen(a)), sq = s => String(s).replace(/\s+/g, '').toLowerCase();
    const pills = [...p.querySelectorAll('.sch, .spick')].filter(x => !x.closest('.wansv'));
    if (pills.length) return false;
    // new numbers in the box (newnums.js): each space holds its own answer
    const own = p.classList.contains('nn-on') ? [...p.querySelectorAll('.sbox, svg [data-cell="1"]')] : [];
    if (own.length && own.every(b => b.hasAttribute('data-an'))) { own.forEach(b => { if (!b.hasAttribute('data-mg-on')) showSlot(b, b.getAttribute('data-an'), true); b.setAttribute('data-mg-rev', '1'); }); return true; }
    if (seenFill(p, a)) return true;
    const R = solve(p, a, false), all = [...R.boxes, ...R.cells]; if (!all.length) return false;
    let v = all.map(s => R.vals.get(s) || ''), unit = false;
    const sign = all.length === 1 && (/^[<>=]$/.test(v[0]) || /<[^<>]*>|compare/i.test(prompt(p))) && (main.match(/[<>=]/g) || []);      // "Write <, > or =": the sign, not a number
    const twice = all.length === 2 && R.boxes.length === 1 && R.cells.length === 1 && v[0] === v[1] && (flat(v[0]) === main || main.startsWith(flat(v[0]) + '/'));      // the same space in the words and in the picture
    if (sign) { if (sign.length !== 1) return false; v = [sign[0]]; }
    else {
      if (v.some(x => !x) || /[<>]/.test(main)) return false;
      const w0 = flat(v[0]);
      const rest = all.length === 1 && main.startsWith(w0) ? main.slice(w0.length).trim() : null;
      if (rest && /^\d[\d.,]*$/.test(v[0]) && /^(dh|QR|cm|mm|m|km|g|kg|ml|l|L|°C?|%)$/.test(rest) && !/[a-z\d]/i.test(sides(all[0])[1])) { v = [main]; unit = true; }   // "50 dh + 25 dh = [ ]": 75 dh, with its unit
      const line = all.length === 1 && !(all[0] instanceof SVGElement) ? flat(around(all[0]).after) : '';
      if (!(twice || unit || rest === '' || w0 === main || (rest && line && sq(line).startsWith(sq(rest))) || (all.length > 1 && /\d/.test(main) && !/[a-z=]/i.test(main) && fracNums(main).join() === v.join()))) return false;
    }
    if (all.some(partOf)) return false;      // a white part of a bar is no answer box
    if (!twice && all.length > 1 && all.some(s => s instanceof SVGElement)) { v = byPlace(all, main); if (!v) return false; }
    all.forEach((s, i) => { if (!s.hasAttribute('data-mg-on')) showSlot(s, v[i], unit); s.setAttribute('data-mg-rev', '1'); });
    return true;
  }
  // "1/2 = [ ]/4", answer 2/4: the box holds the 2 and the 4 stands on the slide, so the answer is all there
  const partDone = (p, kd, a) => { const f = a.trim().match(/^(\d+)\/(\d+)$/), t = ' ' + prompt(p).replace(/[^\d]+/g, ' ') + ' '; return !!f && (kd === f[1] && t.includes(` ${f[2]} `) || kd === f[2] && t.includes(` ${f[1]} `)); };
  function revealIn(S) {
    let n = 0;
    S.probs.forEach(p => {
      const a = probAns(S, p); if (!a) return;
      if (S.kind === 'sheet' && /^hw-/.test(p.dataset.q || '') && window.AwsajHomework) { window.AwsajHomework.reveal(p, a); n++; return; }
      const R = solve(p, a, S.kind === 'sheet');
      const one = S.kind === 'slide' && p.matches('.ccell') && ringOne(p, a);
      if (S.kind === 'slide' && !(R.choices.length && R.right.length) && wholeFrac([...slotsIn(p)], flat(noParen(a)))) { n++; return; }
      const slots = [...R.boxes, ...R.cells].filter(s => { const v = R.vals.get(s); return v != null && v !== ''; });
      slots.forEach(s => { const v = R.vals.get(s); if (!s.hasAttribute('data-mg-on')) showSlot(s, v, s instanceof SVGElement && /^\d+\/\d+$/.test(v)); s.setAttribute('data-mg-rev', '1'); });   // a fraction in a drawn box: the top number over the bottom number
      let ringed = one;
      if (!one && R.choices.length && R.right.length) {
        if (S.kind === 'sheet') { R.right.forEach(c => c.classList.add('mg-circ')); ringed = true; }
        else ringed = ringWords(R.choices, R.right).length > 0;
      }
      if (S.kind === 'slide' && !slots.length && !ringed && p.querySelector('.sch, .spick')) ringed = cellShow(p, S);      // Check slides: the right word or number in a box gets the ring, as on the Warm-up
      // boxes with one place for each digit hold their answer already (it shows now): no line too, when they hold all of it
      const kd = S.kind === 'slide' ? [...p.querySelectorAll('.jbox .kd.ans')].map(k => k.textContent).join('') : '';
      if (!slots.length && !ringed && !(kd && (kd.replace(/\D/g, '') === noParen(a).replace(/\D/g, '') || partDone(p, kd, noParen(a))) && (noParen(a).match(/[a-z]+/gi) || []).every(w => new RegExp('\\b' + w, 'i').test(textOf(p))))) {        // no box to write in: the answer under the problem
        const d = p.ownerDocument, note = d.createElement('div');
        note.className = 'mg-note'; note.dataset.mg = 'note'; const words = d.createElement('span'); fracText(words, 'Answer: ' + a); note.appendChild(words);
        (p.matches('section') ? (p.querySelector('.u, .frame, .say, p') || p).parentNode : p).appendChild(note);
      }
      n++;
    });
    if (S.kind === 'slide') S.root.setAttribute('data-mg-red', '1');      // red, as every other answer on a slide (Tim, 23 Dec)
    S.root.setAttribute('data-mg-rev', '1');
    return n;
  }
  // a slide with its own answer line: its empty part-whole circles, table boxes and fraction boxes fill in too, in the red of
  // the number boxes (Tim, 23 Dec). Only from the checked list (show_answers.json, checked by tests/show_answers_test.js): Magic answer's own
  // reading of the answer line is sometimes a guess ("9 in Tens, 4 in Ones. 94" gave 4 and 94), so it is never used here.
  // {lesson id: {slide key: [value of each space, in reading order; "" stays empty]}}; the key is made from the slide's words and
  // answer, so an edited problem shows its answer line only, until it is checked again
  let SHOWN = {};
  const slideKey = sec => { const t = prompt(sec) + '|' + clean(textOf(sec.querySelector('.answer'))); let h = 5381; for (let i = 0; i < t.length; i++) h = (Math.imul(h, 33) ^ t.charCodeAt(i)) >>> 0; return h.toString(36); };
  const slotsIn = sec => { const S = slotsOf(sec, false); return [...S.boxes, ...S.cells, ...S.more.flatMap(m => m.cells)]; };
  // every drawn box and circle of a slide, in order: a space that is not marked as one is filled by its number in this list
  const shapesIn = sec => [sec, ...[...sec.querySelectorAll('aw-more')].map(m => m.shadowRoot).filter(Boolean)].flatMap(r => [...r.querySelectorAll('rect, circle, ellipse')]).filter(e => !e.closest('.answer, [data-mg]'));
  const SELF = (document.currentScript || {}).src || '';
  if (SELF && L.id) fetch(new URL('show_answers.json', SELF)).then(r => r.ok ? r.json() : {}).then(d => { SHOWN = d[L.id] || {}; }).catch(() => { });
  // the picture is finished too, and the right choice gets its ring (Tim, 25 Dec): showpic.js
  if (SELF && L.id && !window.AwsajShowPic) { const sc = document.createElement('script'); sc.src = new URL('showpic.js', SELF).href; document.head.appendChild(sc); }
  function fillLine(S) {
    fillBoxes(S);
    if (window.AwsajShowPic && window.AwsajShowPic.draw(S.root, slideKey(S.root))) { S.root.setAttribute('data-mg-red', '1'); S.root.setAttribute('data-mg-rev', '1'); }
  }
  function fillBoxes(S) {
    const NN = window.AwsajNewNums, d = NN && NN.marks && NN.marks(S.root) || SHOWN[slideKey(S.root)];      // new numbers in the slide bring their own (newnums.js)
    // boxes and table cells that hold their answer (data-an, written by the lesson)
    const own = [...S.root.querySelectorAll('.sbox[data-an], svg [data-cell="1"][data-an]')].filter(b => !b.closest('.answer'));
    own.forEach(b => { if (!b.hasAttribute('data-mg-on')) showSlot(b, b.getAttribute('data-an'), true); b.setAttribute('data-mg-rev', '1'); });
    if (own.length) { S.root.setAttribute('data-mg-red', '1'); S.root.setAttribute('data-mg-rev', '1'); }
    if (d) putList(S.root, d);
  }
  function putList(root, d) {
    const v = Array.isArray(d) ? d : d.v || [], all = slotsIn(root); if (all.length !== v.length && !(d.nn && !v.length)) return;
    const fill = (s, x) => { if (!s || x == null || x === '') return; if (!s.hasAttribute('data-mg-on')) showSlot(s, x, true); s.setAttribute('data-mg-rev', '1'); };
    const at = d.at ? shapesIn(root) : []; for (const i in d.at || {}) fill(at[i], d.at[i]);
    all.forEach((s, i) => fill(s, v[i]));
    // the choice to circle: pick = its place among the choice boxes; ring = the letter on the picture ("A")
    const ch = [...root.querySelectorAll('.spick, .sch')].filter(e => !e.closest('.answer')); (d.pick || []).forEach(i => ch[i] && ch[i].classList.add('mg-pick'));
    (d.ring || []).forEach(w => { const x = [...root.querySelectorAll('.pvis svg text, .ymini svg text')].find(e => e.textContent.trim() === w), r = x && x.previousElementSibling; if (r && r.tagName === 'rect') r.classList.add('mg-pick'); });
    root.setAttribute('data-mg-red', '1'); root.setAttribute('data-mg-rev', '1');
  }
  function hideIn(root) {
    if (window.AwsajHomework) window.AwsajHomework.hide(root);
    [root, ...[...root.querySelectorAll('aw-more')].map(m => m.shadowRoot).filter(Boolean)].forEach(r =>   // the drawings in an aw-more too
      r.querySelectorAll('[data-mg-rev="1"]').forEach(s => { s.removeAttribute('data-mg-rev'); hideSlot(s); }));
    root.querySelectorAll('[data-mg="note"]').forEach(x => x.remove());
    if (window.AwsajShowPic) window.AwsajShowPic.clear(root);
    root.querySelectorAll('.mg-circ, .mg-pick').forEach(x => x.classList.remove('mg-circ', 'mg-pick'));
    root.querySelectorAll('.mg-tok').forEach(unwrap);
    root.removeAttribute('data-mg-rev'); root.removeAttribute('data-mg-red');
  }
  function ansToggle() {
    const rg = rgCard(); if (rg) { regenAnswerAt(null, rg); return rgOn(rg); }
    if (keyUrl()) { if (onQuestion()) location.assign(keyUrl() + '&reveal=1#slide=' + (cur() + 1)); return false; }
    const S = ansScope(); if (!S) return false;
    // an answers slide (Warm-up, Check, You Do answers): the answer in focus, or every answer at once, then hidden again
    if (S.steps) { ringKeys(); const on = S.steps.some(x => x.classList.contains('stephide')); S.steps.forEach(x => { x.classList.toggle('stephide', !on); keyFill(x, on); }); return on; }
    if (S.parts) {
      const was = partsOn(S), on = !ansShown();
      showParts(S, S.one < 0 ? (on ? S.all.map((c, i) => i) : []) : on ? [...was, S.one] : was.filter(i => i !== S.one)); return on;
    }
    if (S.line && S.kind === 'slide') { S.line.hidden = !S.line.hidden; if (S.line.hidden) hideIn(S.root); else fillLine(S); return !S.line.hidden; }
    if (S.cells) {
      if (ansShown()) { S.cells.forEach(p => { if (isRev(p)) hideIn(p); }); return false; }
      let n = 0; S.cells.forEach(p => { n += isRev(p) ? 1 : revealIn({ kind: S.kind, root: p, probs: [p] }); });
      if (!n) { toast('No answer is stored for this problem.'); return false; }
      if (S.kind === 'sheet') watchSheet(S.root);
      return true;
    }
    if (S.root.getAttribute('data-mg-rev') === '1') { hideIn(S.root); return false; }
    if (!revealIn(S)) { toast('No answer is stored for this problem.'); return false; }
    return true;
  }
  // the PDF view: a page's answers hide again once another page is the one shown (as a slide's do when it is left)
  let sheetRev = null, sheetT = 0;
  function watchSheet(root) {
    sheetRev = root; clearInterval(sheetT);
    sheetT = setInterval(() => {
      const r = sheetRev, sc = isSheet() ? ansScope() : null, on = r && r.isConnected ? [...r.querySelectorAll('[data-q][data-mg-rev="1"]')] : [];
      if (!on.length) { sheetRev = null; clearInterval(sheetT); return; }
      if (!sc || sc.root !== r) { on.forEach(hideIn); sheetRev = null; clearInterval(sheetT); try { window.AwsajPlayer.answer.sync(); } catch (e) { } }
    }, 400);
  }
  // leaving a slide: its answers hide again (as the answer line does)
  function ansReset() {
    // each problem first, then the slide: a problem's mark is not one of the slide's filled boxes
    document.querySelectorAll('#stage [data-mg-red="1"]').forEach(hideIn);      // the red numbers and rings of the answers slides
    [PROB_SEL, 'section, .ypi, #ydpop'].forEach(q => document.querySelectorAll('#stage [data-mg-rev="1"], #ydpop [data-mg-rev="1"]').forEach(r => { if (r.matches(q)) hideIn(r); }));
    document.querySelectorAll('#stage .ansoff, #stage .lpoff').forEach(x => x.classList.remove('ansoff', 'lpoff'));
  }

  // the key view opened by Show answer (&reveal=1): the answer of the question shown, once the page is ready
  if (/[?&]reveal=1\b/.test(location.search)) {
    let n = 0;
    const rv = () => {
      const want = +((location.hash.match(/slide=(\d+)/) || [])[1] || 0) - 1;
      if ((want >= 0 && cur() !== want) || !window.AwsajPlayer.answer) { if (n++ < 60) setTimeout(rv, 100); return; }
      if (ansHas() && !ansShown()) { try { window.AwsajPlayer.answer.toggle(); } catch (e) { ansToggle(); } }
      try { const u = new URL(location.href); u.searchParams.delete('reveal'); history.replaceState(history.state, '', u.href); } catch (e) { }
      try { window.AwsajPlayer.answer.sync(); } catch (e) { }
    };
    setTimeout(rv, 400);
  }
  window.AwsajMagic = { set: setMagic, off, mode: () => mode, color: () => col, setColor: pickCol, trans: () => trans, setTrans, transMax: () => T_MAX, eraseAt,
    ans: { has: ansHas, shown: ansShown, toggle: ansToggle, reset: ansReset, one: oneAt, cellShow, cellTrack, fracText, cellHide: hideIn }, stepsAnswer, audit, auditSlide, slideKey, slotsIn, shapesIn, solve, sheetAns, slideAns, clear: clearHere, clearRoot: clearMarks };
  ringKeys(); sync();
})();
