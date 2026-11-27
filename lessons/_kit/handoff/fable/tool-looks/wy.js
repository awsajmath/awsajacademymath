/* Option WY "Touch + Context": the chosen design (Tim, 27 Nov: "I really like the direct touch and the context
   actions maybe a mix of both"). Spec: ../TOOL_DESIGN.md. Every tool is one TOOL DEF (the template API) run by the
   same shell, so all tools share the header, bubble, colour, ink, help, coach marks and undo:
     - gestures act directly on the picture (drag, circle, paint): the fast path;
     - a tap opens a small bubble with 2-4 actions for exactly that part, each with a 1-line hint naming the gesture
       (the discoverable path). The bubble stays open, so a second tap repeats (+1, +1);
     - values live in the header as fields: "?" until shown, tap to change (big keypad / digit picker), one 👁 toggle;
     - every part can be recoloured (bubble "Colour", or 🪄 in the ink bar) with stable part ids;
     - ✎ draws on the tool: the ink is in the drawing's own units, so it moves and scales with the tool;
     - ? opens step-by-step help with tiny demos and "Show me" (a ghost finger plays the gesture on the tool);
       first-time coach marks, one at a time, remembered per tool. */
(function () {
  'use strict';
  const { B, G, N, icon, esc, fmt, clamp } = TL;
  const NS = 'http://www.w3.org/2000/svg';
  const RM = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const NOCOACH = TL.qs.get('coach') === '0';
  const LS = {
    get(k, d) { try { const v = localStorage.getItem('wy:' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem('wy:' + k, JSON.stringify(v)); } catch (e) { /* private mode */ } },
    clear(pre) { try { Object.keys(localStorage).filter(x => x.startsWith('wy:' + pre)).forEach(x => localStorage.removeItem(x)); } catch (e) { /* private mode */ } },
  };
  // the player's magic-colour palette (lessons/player/magic.js), so tool colours and slide colours match
  const COLORS = [['#E53935', 'Red'], ['#FB8C00', 'Orange'], ['#FDD835', 'Yellow'], ['#43A047', 'Green'], ['#1E88E5', 'Blue'], ['#D81B60', 'Pink']];
  const INKC = [['ink', 'Black']].concat(COLORS);
  const PI = {
    hi: '<path d="M9 15l-4 5h6l1-2"/><path d="M9 15l7-11 4 3-7 11z"/>',
    eraser: '<path d="M8 20h12"/><path d="M4 15l9-9 6 6-8 8H8z"/><path d="M9 10l6 6"/>',
    wand: '<path d="M4 20L15 9"/><path d="M15 3v3M19 5l-2 2M21 9h-3M13 5l1 2"/>',
    check: '<path d="M5 12l5 5 9-10"/>',
    trash: '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
    back: '<path d="M15 6l-6 6 6 6"/>', fwd: '<path d="M9 6l6 6-6 6"/>',
    palette: '<path d="M12 3a9 9 0 1 0 0 18c1.5 0 2-1 2-2s-1-1.5-1-2.5S14 15 15 15h2a4 4 0 0 0 4-4c0-4.4-4-8-9-8z"/><circle cx="7.5" cy="11" r="1.2"/><circle cx="10" cy="7" r="1.2"/><circle cx="15" cy="7.5" r="1.2"/>',
    none: '<circle cx="12" cy="12" r="8"/><path d="M6.5 17.5l11-11"/>',
  };
  const ic = n => PI[n] ? `<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${PI[n]}</svg>` : icon(n);
  const HAND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" stroke="#1f4f9f" stroke-width="1.6" stroke-linejoin="round" d="M9 11V5a2 2 0 0 1 4 0v4a2 2 0 0 1 4 .5 2 2 0 0 1 4 .5v4a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-3l-3-5a2 2 0 0 1 3-2l1 1z"/></svg>';
  const pt = e => ({ left: e.clientX - 4, top: e.clientY - 4, right: e.clientX + 4, bottom: e.clientY + 4, width: 8, height: 8 });
  const rectAt = el => el.getBoundingClientRect();
  const SKIP = ['hist', 'ink', 'start', 'seen', 'revBefore'];
  const snap = s => JSON.stringify(s, function (k, v) { return this === s && SKIP.includes(k) ? undefined : v; });

  /* ================================================================ the shell (same for every tool) */
  let coachEl = null, ringEl = null;
  const dropCoach = () => { if (coachEl) coachEl.remove(); if (ringEl) ringEl.remove(); coachEl = ringEl = null; };

  function shell(k, s, win, def) {
    TL.closePops(); dropCoach();
    s.hist = s.hist || []; s.ink = s.ink || []; if (!s.col) s.col = def.col0();
    win.body.innerHTML = `<div class="wy-top"><div class="wy-vals"></div><div class="wy-inkbar" hidden></div></div>` +
      `<div class="wy-main"><div class="pic-host"><div class="pic"><div class="pic-head" style="height:${def.headH || 0}px"></div>` +
      `<div class="pic-svg"><div class="wy-svg"></div><div class="wy-pen" hidden></div></div></div></div></div>`;
    const q = x => win.body.querySelector(x), pic = q('.pic');
    const fit = TL.fitter(q('.pic-host'), pic, def.headH || 0);
    win.el.addEventListener('tl-resize', () => fit.fit());
    const v = { vals: q('.wy-vals'), inkbar: q('.wy-inkbar'), head: q('.pic-head'), box: q('.wy-svg'), pen: q('.wy-pen'), fit };
    const ctx = { k, s, win, def, v, sel: null, ink: { on: false, tool: LS.get('inktool', 'pen'), c: LS.get('inkc', 'ink') } };
    ctx.svg = () => v.box.querySelector('svg');
    ctx.toast = m => TL.toast(win.body, m);
    ctx.save = () => { s.hist.push(snap(s)); if (s.hist.length > 30) s.hist.shift(); };
    ctx.act = fn => { ctx.save(); if (fn() === false) s.hist.pop(); ctx.draw(); };
    ctx.undo = () => {
      const j = s.hist.pop(); if (!j) return;
      const keep = { hist: s.hist, ink: s.ink, start: s.start, seen: s.seen };
      Object.keys(s).forEach(x => delete s[x]); Object.assign(s, JSON.parse(j), keep); ctx.sel = null; ctx.draw();
    };
    ctx.reset = () => { ctx.save(); def.reset(s); s.col = def.col0(); s.ink = []; ctx.sel = null; ctx.draw(); };
    ctx.draw = () => { def.draw(ctx); paintInk(ctx); focusables(ctx); header(ctx); };
    ctx.bubble = (at, spec, onClose) => bubble(ctx, at, spec, onClose);
    chromeExtras(ctx);
    v.vals.addEventListener('click', e => headClick(ctx, e));
    inkBar(ctx); pen(ctx);
    v.box.addEventListener('keydown', e => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const el = document.activeElement; if (!el || !v.box.contains(el)) return;
      e.preventDefault(); def.tap(ctx, el, rectAt(el));
    });
    def.mount(ctx);
    ctx.draw();
    TL.wy = ctx;                                         // for tests and the console
    coach(ctx, false);
  }

  // ? and ✎ in the title bar; ✕ also clears the tool's ink (Tim: ink belongs to the tool, cleared by Reset / Close)
  function chromeExtras(ctx) {
    const ctl = ctx.win.el.querySelector('.win-ctl');
    ctl.insertAdjacentHTML('afterbegin', `<button data-w="help" title="How to use this tool" aria-label="How to use this tool">?</button>` +
      `<button data-w="ink" title="Draw on this tool" aria-label="Draw on this tool" aria-pressed="false">${icon('pencil')}</button>`);
    ctl.addEventListener('click', e => {
      const b = e.target.closest('[data-w]'); if (!b) return;
      if (b.dataset.w === 'help') help(ctx, 0);
      if (b.dataset.w === 'ink') setInk(ctx, !ctx.ink.on);
      if (b.dataset.w === 'x') { ctx.s.ink = []; setInk(ctx, false); paintInk(ctx); dropCoach(); }
    });
  }

  /* ---------------- header: value fields, settings, Undo, Start again, Show answer */
  function header(ctx) {
    const { s, def, v } = ctx, items = def.read(s), all = !TL.anyHidden(s, items);
    v.vals.innerHTML = '<div class="wy-fields">' + items.map((it, i) => {
      const on = TL.shown(s, it.k), ed = def.edit && def.edit[it.k];
      return (it.big && i ? '<span class="wy-eq">=</span>' : '') + `<label class="wy-f${it.big ? ' big' : ''}"><span>${esc(it.label)}</span>` +
        `<button data-k="${it.k}" class="${on ? 'on' : 'q'}" aria-label="${esc(it.label)}${on ? ': ' + esc(it.val) + (ed ? ', tap to change' : '') : ', hidden, tap to show'}">${on ? TL.valHTML(it) : '?'}</button></label>`;
    }).join('') + '</div><div class="wy-right">' + (def.extras ? def.extras(ctx) : '') +
      `<button class="wy-tb" data-t="undo" title="Undo"${s.hist.length ? '' : ' disabled'}>${icon('undo')}<span>Undo</span></button>` +
      `<button class="wy-tb" data-t="reset" title="Start again">${icon('reset')}<span>Start again</span></button>` +
      `<button class="wy-eye" data-t="eye" aria-pressed="${all}">${icon(all ? 'eyeoff' : 'eye')}<span>${all ? 'Hide answer' : 'Show answer'}</span></button></div>`;
  }
  function headClick(ctx, e) {
    const { s, def } = ctx, b = e.target.closest('button'); if (!b) return;
    const t = b.dataset.t;
    if (t === 'undo') return ctx.undo();
    if (t === 'reset') return ctx.reset();
    if (t === 'eye') {
      const all = b.getAttribute('aria-pressed') === 'true';
      if (all) { s.all = false; s.rev = s.revBefore || {}; } else { s.revBefore = s.rev; s.all = true; s.rev = Object.assign({}, s.rev); }
      return ctx.draw();
    }
    const kk = b.dataset.k, f = b.dataset.f;
    if (kk && !TL.shown(s, kk)) { s.rev[kk] = true; return ctx.draw(); }
    const ed = kk ? def.edit && def.edit[kk] : f ? def.settings[f] : null;
    if (ed) return askNumber(ctx, b, ed());
    if (kk) { s.all = false; s.rev[kk] = false; return ctx.draw(); }
    if (def.headClick) def.headClick(ctx, b);
  }
  // big keypad (or the 0-9 digit picker for a single digit); ok() returns false when the number does not fit
  function askNumber(ctx, anchor, ed) {
    const done = n => { ctx.save(); if (ed.ok(n) === false) { ctx.s.hist.pop(); ctx.toast(ed.bad || 'That number does not fit'); } ctx.draw(); };
    if (ed.digits) return TL.digits({ anchor, value: ed.value, title: ed.title, onPick: done });
    TL.keypad({ anchor, title: ed.title, value: ed.value, dot: ed.dot, onOk: x => done(+x) });
  }

  /* ---------------- the context bubble */
  function bubble(ctx, at, spec, onClose) {
    let view = 'acts', colId = null;
    const el = TL.popup('', at, 'bub wy-bub', 'above', () => { ctx.sel = null; unmark(ctx); if (onClose) onClose(); });
    el.setAttribute('role', 'menu');
    const paint = () => {
      const sp = spec(); if (!sp) return TL.closePops();
      if (view === 'col') {
        const a = sp.acts.find(x => x.id === colId), cur = a.colour.get();
        el.innerHTML = `<div class="wy-bt">${esc(a.colTitle || 'Pick a colour')}</div><div class="wy-sw">` +
          COLORS.map(([c, n]) => `<button data-c="${c}" title="${n}" aria-label="${n}" style="--sw:${c}"${cur === c ? ' aria-pressed="true"' : ''}></button>`).join('') +
          `<button data-c="" class="none" title="No colour" aria-label="No colour">${ic('none')}</button></div>` +
          `<button class="wy-back" data-v="acts">${ic('back')}<span>Back</span></button>`;
      } else {
        el.innerHTML = `<div class="wy-bt">${esc(sp.title)}</div>` + sp.acts.map(a => `<button class="wy-act${a.pri ? ' pri' : ''}" role="menuitem" data-a="${a.id}"${a.dis ? ' aria-disabled="true"' : ''}>` +
          `${ic(a.ic)}<span><b>${esc(a.label)}</b>${a.hint ? `<small>${esc(a.hint)}</small>` : ''}</span>${a.colour ? ic('fwd') : ''}</button>`).join('');
      }
      TL.place(el, at, 'above');
    };
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      const sp = spec(); if (!sp) return TL.closePops();
      if (b.dataset.v) { view = 'acts'; return paint(); }
      if (b.dataset.c != null) { const a = sp.acts.find(x => x.id === colId); ctx.save(); a.colour.set(b.dataset.c || null); view = 'acts'; ctx.draw(); return paint(); }
      const a = sp.acts.find(x => x.id === b.dataset.a); if (!a) return;
      if (a.dis) return ctx.toast(a.why || 'Not now');
      if (a.colour) { view = 'col'; colId = a.id; return paint(); }
      ctx.act(a.run);
      if (a.close) return TL.closePops();
      paint();
    });
    paint();
    const f = el.querySelector('button'); if (f) f.focus({ preventScroll: true });
    return el;
  }
  const unmark = ctx => ctx.v.box.querySelectorAll('.hi, .sel').forEach(x => x.classList.remove('hi', 'sel'));
  // keyboard: every tappable part is a focusable button (Enter / Space opens its bubble)
  function focusables(ctx) {
    if (!ctx.def.parts) return;
    ctx.v.box.querySelectorAll(ctx.def.parts).forEach(el => { el.setAttribute('tabindex', '0'); el.setAttribute('role', 'button'); el.setAttribute('aria-label', ctx.def.partLabel(ctx, el)); });
  }

  /* ---------------- ink on the tool (pen, highlighter, eraser, 🪄 colour parts) */
  function setInk(ctx, on) {
    ctx.ink.on = on; TL.closePops();
    ctx.v.inkbar.hidden = !on; ctx.v.vals.hidden = on; ctx.v.pen.hidden = !on;
    const b = ctx.win.el.querySelector('[data-w="ink"]'); if (b) b.setAttribute('aria-pressed', String(on));
    paintInkBar(ctx);
  }
  function paintInkBar(ctx) {
    const t = ctx.ink.tool, c = ctx.ink.c, sw = c === 'ink' ? 'var(--ink)' : c;
    const B1 = (id, ico, lab) => `<button data-ink="${id}" aria-pressed="${t === id}" title="${lab}">${ic(ico)}<span>${lab}</span></button>`;
    ctx.v.inkbar.innerHTML = `<div class="wy-ib">${B1('pen', 'pencil', 'Pen')}${B1('hi', 'hi', 'Highlighter')}${B1('eraser', 'eraser', 'Eraser')}${B1('magic', 'wand', 'Colour parts')}` +
      `<button data-ink="c" title="Colour" aria-label="Pick the colour"><i class="wy-dot" style="--sw:${sw}"></i></button></div>` +
      `<span class="wy-inkhint">${t === 'magic' ? 'Tap or drag over parts to colour them' : 'Draw on the tool. Done = use the tool again'}</span>` +
      `<div class="wy-ib"><button data-ink="clear" title="Clear the ink">${ic('trash')}<span>Clear</span></button><button class="done" data-ink="done" title="Done drawing">${ic('check')}<span>Done</span></button></div>`;
  }
  function inkBar(ctx) {
    ctx.v.inkbar.addEventListener('click', e => {
      const b = e.target.closest('[data-ink]'); if (!b) return;
      const k = b.dataset.ink;
      if (k === 'done') return setInk(ctx, false);
      if (k === 'clear') { ctx.s.ink = []; paintInk(ctx); return ctx.toast('Ink cleared'); }
      if (k === 'c') {
        const p = TL.popup(`<div class="wy-bt">Colour</div><div class="wy-sw">` + INKC.map(([c, n]) => `<button data-c="${c}" title="${n}" aria-label="${n}" style="--sw:${c === 'ink' ? 'var(--ink)' : c}"${ctx.ink.c === c ? ' aria-pressed="true"' : ''}></button>`).join('') + '</div>', rectAt(b), 'bub wy-bub', 'below');
        p.onclick = ev => { const s = ev.target.closest('[data-c]'); if (!s) return; ctx.ink.c = s.dataset.c; LS.set('inkc', ctx.ink.c); TL.closePops(); paintInkBar(ctx); };
        return;
      }
      ctx.ink.tool = k; LS.set('inktool', k); paintInkBar(ctx);
    });
  }
  const pathD = d => d.map((p, i) => (i ? 'L' : 'M') + p[0] + ' ' + p[1]).join('') + (d.length === 1 ? 'l.1 0' : '');
  function paintInk(ctx) {
    const svg = ctx.svg(); if (!svg) return;
    const old = svg.querySelector('.wy-ink'); if (old) old.remove();
    const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'wy-ink');
    g.innerHTML = ctx.s.ink.map((st, i) => `<path data-ink="${i}" class="${st.t}" d="${pathD(st.d)}" style="stroke:${st.c === 'ink' ? 'var(--ink)' : st.c}"/>`).join('');
    svg.appendChild(g);
  }
  // what is under the pen overlay (the overlay itself is taken out of the hit test for a moment)
  function under(ctx, e) { const p = ctx.v.pen; p.style.pointerEvents = 'none'; const el = document.elementFromPoint(e.clientX, e.clientY); p.style.pointerEvents = ''; return el; }
  function pen(ctx) {
    const { v, s, def } = ctx; let cur = null, mode = null, last = null;
    const P = e => TL.svgPt(ctx.svg(), e).map(n => Math.round(n));
    const erase = p => { const n = s.ink.length; s.ink = s.ink.filter(st => !st.d.some(q => Math.hypot(q[0] - p[0], q[1] - p[1]) < 24)); if (s.ink.length !== n) paintInk(ctx); };
    const magic = (e, first) => {
      const el = under(ctx, e), id = el && def.part(ctx, el); if (!id || id === last) return;
      last = id; const c = ctx.ink.c === 'ink' ? COLORS[0][0] : ctx.ink.c;
      def.setCol(s, id, first && def.getCol(s, id) === c ? null : c); ctx.draw();
    };
    v.pen.addEventListener('pointerdown', e => {
      if (e.button) return; v.pen.setPointerCapture(e.pointerId); mode = ctx.ink.tool; last = null;
      if (mode === 'pen' || mode === 'hi') { cur = { t: mode, c: ctx.ink.c, d: [P(e)] }; s.ink.push(cur); paintInk(ctx); }
      else if (mode === 'eraser') erase(P(e));
      else if (mode === 'magic') { ctx.save(); magic(e, true); }
    });
    v.pen.addEventListener('pointermove', e => {
      if (!mode) return;
      if (cur) { const p = P(e), l = cur.d[cur.d.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) < 3) return; cur.d.push(p); const el = ctx.svg().querySelector(`.wy-ink [data-ink="${s.ink.length - 1}"]`); if (el) el.setAttribute('d', pathD(cur.d)); }
      else if (mode === 'eraser') erase(P(e));
      else if (mode === 'magic') magic(e, false);
    });
    const up = () => { cur = null; mode = null; last = null; };
    v.pen.addEventListener('pointerup', up); v.pen.addEventListener('pointercancel', up);
  }

  /* ---------------- help: ? popover with steps, tiny demos, Show me, teacher tips */
  function help(ctx, i, tab = 'use') {
    const { def } = ctx, steps = def.help, n = steps.length; i = clamp(i, 0, n - 1);
    const st = steps[i], anchor = ctx.win.el.querySelector('[data-w="help"]');
    dropCoach();
    const body = tab === 'use'
      ? `<div class="wy-demo">${demo(st.demo)}</div><p class="wy-say"><span class="wy-n">${i + 1}</span><span>${esc(st.say)}</span></p>` +
        `<div class="wy-hnav"><button data-h="back"${i ? '' : ' disabled'}>${ic('back')}Back</button><button class="pri" data-h="show">${icon('tap')}Show me</button>` +
        `<button data-h="next">${i < n - 1 ? 'Next' : 'Done'}${ic(i < n - 1 ? 'fwd' : 'check')}</button></div>` +
        `<div class="wy-dots">${steps.map((_, j) => `<i${j === i ? ' class="on"' : ''}></i>`).join('')}<span>Step ${i + 1} of ${n}</span></div>`
      : `<ul class="wy-tips">${def.tips.map(t => `<li><span>${esc(t)}</span></li>`).join('')}</ul>` +
        `<button class="wy-again" data-h="again">${icon('reset')}Show the first-time tips again</button>`;
    const el = TL.popup(`<div class="wy-hh"><b>How to use</b>${esc(def.title)}</div><div class="wy-htabs" role="tablist">` +
      `<button role="tab" data-ht="use" aria-selected="${tab === 'use'}">For students</button><button role="tab" data-ht="teach" aria-selected="${tab === 'teach'}">For the teacher</button></div>` + body,
    rectAt(anchor), 'bub wy-help', 'below');
    el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'How to use ' + def.title); el.dataset.step = i; el.dataset.tab = tab;
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.ht) return help(ctx, i, b.dataset.ht);
      const h = b.dataset.h;
      if (h === 'back') help(ctx, i - 1);
      if (h === 'next') { if (i < n - 1) help(ctx, i + 1); else TL.closePops(); }
      if (h === 'show') showMe(ctx, st, () => help(ctx, i));
      if (h === 'again') { LS.clear('coach:'); TL.closePops(); coach(ctx, true); }
    });
    const f = el.querySelector('[data-h="show"], [data-h="again"]'); if (f) f.focus({ preventScroll: true });
  }
  // tiny looping demos for the help steps (SMIL; still pictures when "reduce motion" is on)
  function demo(kind) {
    const A = x => RM ? '' : x;
    const tip = path => `<circle r="13" class="d-tip" cx="0" cy="0">${A(`<animateMotion dur="2.6s" repeatCount="indefinite" path="${path}"/>`)}</circle>`;
    const sticks = (x, y, n, w = 8) => Array.from({ length: n }, (_, i) => `<rect class="d-stick" x="${x + i * (w + 3)}" y="${y}" width="${w}" height="60" rx="2"/>`).join('');
    const ten = (x, y) => sticks(x, y, 10, 3.2) + `<rect x="${x - 2}" y="${y + 26}" width="66" height="7" rx="2" fill="var(--band10)"/>`;
    const D = {
      tap: `${ten(70, 45)}<g opacity="${RM ? 1 : 0}"><rect class="d-box" x="140" y="22" width="150" height="96" rx="14"/><rect x="152" y="34" width="126" height="22" rx="7" fill="var(--accent)"/>` +
        `<rect x="152" y="62" width="126" height="22" rx="7" fill="var(--win2)" stroke="var(--line)"/><rect x="152" y="90" width="126" height="18" rx="7" fill="var(--win2)" stroke="var(--line)"/>` +
        A('<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.4;.5;1" dur="2.6s" repeatCount="indefinite"/>') + `</g>${tip('M140 140 L88 78 L88 78 L88 78')}`,
      drag: `<rect class="d-box" x="18" y="20" width="130" height="110" rx="14"/><rect class="d-box" x="172" y="20" width="130" height="110" rx="14"/>` +
        `<text x="83" y="40" text-anchor="middle" class="d-mut" font-size="13">from</text><text x="237" y="40" text-anchor="middle" class="d-mut" font-size="13">to</text>` +
        `<g>${ten(64, 55)}${A('<animateTransform attributeName="transform" type="translate" values="0 0;0 0;150 0;150 0" keyTimes="0;.2;.75;1" dur="2.6s" repeatCount="indefinite"/>')}</g>${tip('M82 85 L82 85 L232 85 L232 85')}`,
      circle: `${sticks(70, 45, 10)}<ellipse cx="124" cy="75" rx="76" ry="46" class="d-acc" pathLength="100" stroke-dasharray="100" stroke-dashoffset="${RM ? 0 : 100}">${A('<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.7;1" dur="2.6s" repeatCount="indefinite"/>')}</ellipse>` +
        `<text x="250" y="80" class="d-ink" font-size="22" font-weight="700">= 1 ten</text>${tip('M124 29 A76 46 0 1 1 123.9 29')}`,
      paint: Array.from({ length: 8 }, (_, i) => { const t = (0.08 + i * 0.09).toFixed(2); return `<rect class="d-cell" x="${24 + i * 34}" y="30" width="34" height="90"/>` +
        `<rect x="${24 + i * 34}" y="30" width="34" height="90" fill="var(--grid-fill)" stroke="var(--grid-line)" opacity="${RM && i < 5 ? 1 : 0}">${A(`<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;${t};${(+t + 0.02).toFixed(2)};1" dur="2.6s" repeatCount="indefinite"/>`)}</rect>`; }).join('') + tip('M40 75 L290 75 L290 75'),
      colour: Array.from({ length: 7 }, (_, i) => `<rect class="d-cell" x="${30 + i * 30}" y="20" width="30" height="80" style="fill:${i < 3 ? '#E53935' : '#1E88E5'}"/>`).join('') +
        COLORS.map(([c], i) => `<circle cx="${42 + i * 34}" cy="122" r="12" fill="${c}"/>`).join('') + `<text x="250" y="66" class="d-ink" font-size="20" font-weight="700">0.3 + 0.4</text>${tip('M45 60 L105 60 L105 60 L165 60 L165 60')}`,
      field: `<rect class="d-q" x="100" y="40" width="120" height="70" rx="14"/><text x="160" y="88" text-anchor="middle" font-size="40" font-weight="700" fill="var(--q)">?` +
        `${A('<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.45;.5;1" dur="2.6s" repeatCount="indefinite"/>')}</text>` +
        `<text x="160" y="88" text-anchor="middle" font-size="40" font-weight="700" class="d-ink" opacity="${RM ? 1 : 0}">264${A('<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.45;.5;1" dur="2.6s" repeatCount="indefinite"/>')}</text>${tip('M240 140 L170 80 L170 80 L170 80')}`,
      jump: `<line x1="20" y1="110" x2="300" y2="110" class="d-line"/>` + [40, 110, 180, 250].map(x => `<line x1="${x}" y1="100" x2="${x}" y2="120" class="d-line"/>`).join('') +
        `<path d="M40 104 Q110 10 180 104" class="d-acc" pathLength="100" stroke-dasharray="100" stroke-dashoffset="${RM ? 0 : 100}" style="stroke:var(--jump);stroke-dasharray:100">${A('<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.7;1" dur="2.6s" repeatCount="indefinite"/>')}</path>${tip('M40 104 Q110 10 180 104')}`,
      step: `<circle cx="100" cy="75" r="28" class="d-box"/><text x="100" y="84" text-anchor="middle" font-size="30" class="d-ink">−</text><circle cx="220" cy="75" r="28" class="d-box"/>` +
        `<text x="220" y="85" text-anchor="middle" font-size="30" class="d-ink">+</text><text x="160" y="86" text-anchor="middle" font-size="30" font-weight="700" class="d-ink">Tens</text>${tip('M260 140 L220 75 L220 75 L240 100 L220 75')}`,
    };
    return `<svg viewBox="0 0 320 150" aria-hidden="true">${D[kind] || D.tap}</svg>`;
  }
  // "Show me": a ghost finger plays the step's gesture on the real tool (nothing changes in the tool)
  function showMe(ctx, st, after) {
    TL.closePops(); dropCoach();
    const sh = st.show && st.show(ctx); if (!sh || !sh.pts.length || sh.pts.some(p => !p)) { if (after) after(); return; }
    const p0 = sh.pts[0], pts = sh.tap ? [[p0[0] + 80, p0[1] + 90], p0, p0, p0, p0] : sh.pts;
    const tr = document.createElementNS(NS, 'svg'); tr.setAttribute('class', 'wy-trail');
    if (!sh.tap) tr.innerHTML = `<polyline points="${pts.map(p => p.join(',')).join(' ')}"/>`;
    const hand = document.createElement('div'); hand.className = 'wy-hand'; hand.innerHTML = HAND;
    document.body.append(tr, hand); document.body.classList.add('wy-showing');
    const kf = pts.map((p, i) => ({ transform: `translate(${p[0]}px, ${p[1]}px) scale(${sh.tap && (i === 2 || i === 4) ? 0.82 : 1})` }));
    ctx.toast(st.say);
    const an = hand.animate(kf, { duration: RM ? 500 : (sh.tap ? 1400 : 2000), easing: 'ease-in-out', fill: 'forwards' });
    an.onfinish = () => setTimeout(() => { hand.remove(); tr.remove(); document.body.classList.remove('wy-showing'); if (after) after(); }, RM ? 100 : 400);
  }

  /* ---------------- first-time coach marks: one at a time, remembered per tool, reset from help (Settings in the player) */
  function coach(ctx, force) {
    if (!force && (NOCOACH || LS.get('coach:' + ctx.k, 0))) return;
    const marks = ctx.def.coach, n = marks.length; let i = 0;
    const done = () => { dropCoach(); LS.set('coach:' + ctx.k, 1); };
    const show = () => {
      dropCoach(); if (!ctx.win.el.isConnected || ctx.win.el.hidden) return;
      const m = marks[i], r = m.at(ctx); if (!r) return done();
      ringEl = document.createElement('div'); ringEl.className = 'wy-ring';
      Object.assign(ringEl.style, { left: r.left - 8 + 'px', top: r.top - 8 + 'px', width: r.width + 16 + 'px', height: r.height + 16 + 'px' });
      coachEl = document.createElement('div'); coachEl.className = 'wy-coach'; coachEl.setAttribute('role', 'dialog'); coachEl.setAttribute('aria-live', 'polite');
      coachEl.innerHTML = `<p><span class="wy-cn">Tip ${i + 1} of ${n}</span>${esc(m.say)}</p><div><button data-c="skip">Skip tips</button>` +
        `<button class="pri" data-c="ok">${i < n - 1 ? 'Next tip' : 'Got it'} ✓</button></div>`;
      document.body.append(ringEl, coachEl);
      TL.place(coachEl, { left: r.left - 8, top: r.top - 8, right: r.right + 8, bottom: r.bottom + 8, width: r.width + 16, height: r.height + 16 }, m.side || 'below');
      coachEl.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (!b) return; if (b.dataset.c === 'skip') return done(); i++; if (i < n) show(); else done(); });
    };
    setTimeout(show, force ? 30 : 350);
  }

  /* ---------------- helpers for help steps and coach marks: drawing units -> screen */
  const P2S = (ctx, x, y) => { const svg = ctx.svg(); if (!svg) return null; const p = svg.createSVGPoint(); p.x = x; p.y = y; const q = p.matrixTransform(svg.getScreenCTM()); return [q.x, q.y]; };
  const R2S = (ctx, x, y, w, h) => { const a = P2S(ctx, x, y), b = P2S(ctx, x + w, y + h); return a && b && { left: a[0], top: a[1], right: b[0], bottom: b[1], width: b[0] - a[0], height: b[1] - a[1] }; };
  const elC = (ctx, sel) => { const el = ctx.win.el.querySelector(sel); if (!el) return null; const r = rectAt(el); return [r.left + r.width / 2, r.top + r.height / 2]; };
  const elR = (ctx, sel) => { const el = ctx.win.el.querySelector(sel); return el ? rectAt(el) : null; };
  const ellipse = (ctx, cx, cy, rx, ry) => Array.from({ length: 25 }, (_, i) => { const a = i / 24 * 2 * Math.PI - Math.PI / 2; return P2S(ctx, cx + rx * Math.cos(a), cy + ry * Math.sin(a)); });
  const HELPBTN = { at: ctx => elR(ctx, '[data-w="help"]'), say: 'Stuck? Tap ? any time for step-by-step help.', side: 'below' };

  /* ================================================================ TOOL DEF 1: hundreds, tens and ones */
  const PLN = { h: 'hundred', t: 'ten', o: 'one' }, LAB = { h: 'Hundreds', t: 'Tens', o: 'Ones' }, LOW = { h: 't', t: 'o' }, UP = { o: 't', t: 'h' };
  const bundles = {
    title: 'Hundreds, tens and ones', headH: 84, place: 'tab',
    col0: () => ({ h: [], t: [], o: [] }),
    read: B.read, reset: B.reset,
    edit: {
      h: () => ({ title: 'How many hundreds?', value: TL.wy.s.h, digits: true, ok: n => B.set(TL.wy.s, 'h', n) }),
      t: () => ({ title: 'How many tens? (0 to 30)', value: TL.wy.s.t, ok: n => n <= 30 && B.set(TL.wy.s, 't', n) }),
      o: () => ({ title: 'How many ones? (0 to 40)', value: TL.wy.s.o, ok: n => n <= 40 && B.set(TL.wy.s, 'o', n) }),
      n: () => ({ title: 'Make a number (0 to 999)', value: B.value(TL.wy.s), ok: n => n <= 999 && B.setNum(TL.wy.s, n) }),
    },
    sync(s) { ['h', 't', 'o'].forEach(c => { const a = s.col[c]; if (a.length > s[c]) a.length = s[c]; while (a.length < s[c]) a.push(null); }); },
    // moves keep colours with their parts: a broken part passes its colour on, 10 parts of one colour make a part of that colour
    brk(ctx, c, k) {
      const { s } = ctx; if (!LOW[c]) return false;
      if (!B.brk(s, c)) { ctx.toast(B.why(s, 'brk', c)); return false; }
      const a = s.col[c], [col] = a.splice(clamp(k == null ? a.length - 1 : k, 0, a.length - 1), 1);
      for (let i = 0; i < 10; i++) s.col[LOW[c]].push(col || null);
      ctx.toast(c === 't' ? '1 ten makes 10 ones' : '1 hundred makes 10 tens'); return true;
    },
    make(ctx, lo, want) {
      const { s } = ctx, up = UP[lo]; if (!up) return false;
      if (!B.make(s, up)) { ctx.toast(B.why(s, 'make', up)); return false; }
      const a = s.col[lo], ids = (want || []).slice(0, 10);
      for (let i = a.length - 1; ids.length < 10 && i >= 0; i--) if (!ids.includes(i)) ids.push(i);
      const cs = ids.map(i => a[i]), same = cs.every(x => x && x === cs[0]) ? cs[0] : null;
      ids.sort((x, y) => y - x).forEach(i => a.splice(i, 1)); s.col[up].push(same);
      ctx.toast(lo === 'o' ? '10 ones make 1 ten' : '10 tens make 1 hundred'); return true;
    },
    step(ctx, c, d) { const { s } = ctx; if (!B.add(s, c, d)) { ctx.toast(B.why(s, d > 0 ? 'add' : 'sub', c)); return false; } if (d > 0) s.col[c].push(null); else s.col[c].pop(); },
    take(ctx, c, ids) { const { s } = ctx; ids.slice().sort((x, y) => y - x).forEach(i => { if (i < s[c]) { s[c]--; s.col[c].splice(i, 1); } }); },
    draw(ctx) {
      const { s, v } = ctx; this.sync(s);
      const sel = new Set(ctx.sel && ctx.sel.ids ? ctx.sel.ids.map(k => ctx.sel.c + k) : []);
      const out = B.render(s, { sel, hi: ctx.sel && ctx.sel.col ? ctx.sel.c : '' }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      ['h', 't', 'o'].forEach(c => s.col[c].forEach((col, k) => {
        if (!col) return; const g = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`);
        if (g) g.querySelectorAll('.st-stick').forEach(r => { r.style.fill = col; });
      }));
    },
    parts: '.it', partLabel: (ctx, el) => `1 ${PLN[el.dataset.it]}`,
    part: (ctx, el) => { const it = el.closest && el.closest('.it'); return it ? it.dataset.it + it.dataset.k : null; },
    getCol: (s, id) => s.col[id[0]][+id.slice(1)] || null,
    setCol: (s, id, c) => { s.col[id[0]][+id.slice(1)] = c; },
    itemActs(ctx, c, ref) {
      const { s } = ctx; if (!s[c]) return null;
      const k = ref.k = Math.min(ref.k, s[c] - 1); ctx.sel = { c, ids: [k] };
      const acts = [];
      if (c === 't') acts.push({ id: 'brk', ic: 'brk', label: 'Break into 10 ones', hint: 'Or drag it to the Ones', pri: true, run: () => this.brk(ctx, 't', k) },
        { id: 'make', ic: 'make', label: 'Make 1 hundred', hint: 'Or drag it into the bucket', dis: s.t < 10, why: B.why(s, 'make', 'h'), run: () => this.make(ctx, 't', [k]) });
      if (c === 'o') acts.push({ id: 'make', ic: 'make', label: 'Make 1 ten', hint: 'Or draw a ring around 10 ones', pri: true, dis: s.o < 10, why: B.why(s, 'make', 't'), run: () => this.make(ctx, 'o', [k]) });
      if (c === 'h') acts.push({ id: 'brk', ic: 'brk', label: 'Break into 10 tens', hint: 'Or drag it to the Tens', pri: true, run: () => this.brk(ctx, 'h', k) });
      acts.push({ id: 'col', ic: 'palette', label: 'Colour', hint: `Colour this ${PLN[c]} to show a group`, colour: { get: () => s.col[c][ref.k] || null, set: x => { s.col[c][ref.k] = x; } } },
        { id: 'take', ic: 'minus', label: 'Take it away', hint: `Or tap − above ${LAB[c]}`, run: () => this.take(ctx, c, [k]) });
      return { title: `1 ${PLN[c]}`, acts };
    },
    colActs(ctx, c) {
      const { s } = ctx; ctx.sel = { c, ids: [], col: true };
      const acts = [{ id: 'add', ic: 'plus', label: `Add 1 ${PLN[c]}`, hint: `Or tap + above ${LAB[c]}`, pri: true, run: () => this.step(ctx, c, 1) },
        { id: 'sub', ic: 'minus', label: `Take 1 ${PLN[c]}`, hint: `Or tap − above ${LAB[c]}`, dis: !s[c], why: B.why(s, 'sub', c), run: () => this.step(ctx, c, -1) }];
      if (UP[c]) acts.push({ id: 'make', ic: 'make', label: `Make 1 ${PLN[UP[c]]}`, hint: c === 'o' ? 'Or draw a ring around 10 ones' : 'Or drag a ten into the bucket', dis: s[c] < 10, why: B.why(s, 'make', UP[c]), run: () => this.make(ctx, c) });
      else acts.push({ id: 'brk', ic: 'brk', label: 'Break 1 hundred', hint: 'Or drag a hundred to the Tens', dis: !s.h, why: B.why(s, 'brk', 'h'), run: () => this.brk(ctx, 'h') });
      acts.push({ id: 'col', ic: 'palette', label: 'Colour them all', hint: `Every ${PLN[c]} in this column`, colour: { get: () => s.col[c][0] || null, set: x => { s.col[c] = s.col[c].map(() => x); } } });
      return { title: LAB[c], acts };
    },
    groupActs(ctx, c, ref) {
      const { s } = ctx; if (ref.gone || !ref.ids.length) return null;
      ctx.sel = { c, ids: ref.ids }; const n = ref.ids.length;
      return { title: `${n} ${PLN[c]}${n === 1 ? '' : 's'} circled`, acts: [
        { id: 'col', ic: 'palette', label: 'Colour them', hint: 'Show this group in one colour', pri: true, colour: { get: () => s.col[c][ref.ids[0]] || null, set: x => { ref.ids.forEach(i => { s.col[c][i] = x; }); } } },
        UP[c] ? { id: 'make', ic: 'make', label: `Make 1 ${PLN[UP[c]]}`, hint: `Circle 10 ${PLN[c]}s to make 1 ${PLN[UP[c]]}`, dis: true, why: `Circle 10 ${PLN[c]}s to make 1 ${PLN[UP[c]]}` } : null,
        { id: 'take', ic: 'minus', label: 'Take them away', hint: 'Takes away the circled ones', close: true, run: () => { this.take(ctx, c, ref.ids); ref.gone = true; } }].filter(Boolean) };
    },
    tap(ctx, el, at) {
      TL.closePops();
      const it = el.closest && el.closest('.it'), col = el.closest && el.closest('[data-col]');
      if (it) { const ref = { k: +it.dataset.k }, c = it.dataset.it; ctx.sel = { c, ids: [ref.k] }; ctx.draw(); return ctx.bubble(at, () => this.itemActs(ctx, c, ref)); }
      if (col) { ctx.sel = { c: col.dataset.col, ids: [], col: true }; ctx.draw(); return ctx.bubble(at, () => this.colActs(ctx, col.dataset.col)); }
    },
    mount(ctx) {
      const { v, s } = ctx;
      v.head.innerHTML = ['h', 't', 'o'].map(c => {
        const [x, w] = B.COLS[c];
        return `<div class="wy-colh" style="left:${x / B.W * 100}%;width:${w / B.W * 100}%"><button class="wy-step" data-c="${c}" data-d="-1" aria-label="Take away 1 ${PLN[c]}">${icon('minus')}</button>` +
          `<span>${LAB[c]}</span><button class="wy-step" data-c="${c}" data-d="1" aria-label="Add 1 ${PLN[c]}">${icon('plus')}</button></div>`;
      }).join('');
      v.head.onclick = e => { const b = e.target.closest('[data-c]'); if (b) ctx.act(() => this.step(ctx, b.dataset.c, +b.dataset.d)); };
      let g = null, ghost = null, lasso = null;
      const colAt = x => x < 390 ? 'h' : x < 930 ? 't' : 'o';
      const ORDER = { o: 0, t: 1, h: 2 };
      const selEl = (c, k, on) => { const el = v.box.querySelector(`.it[data-it="${c}"][data-k="${k}"]`); if (el) el.classList.toggle('sel', on); };
      v.box.addEventListener('pointerdown', e => {
        if (e.button) return;
        const it = e.target.closest('.it');
        g = { x: e.clientX, y: e.clientY, p: TL.svgPt(ctx.svg(), e), it: it ? [it.dataset.it, +it.dataset.k] : null, el: e.target, mode: null, ids: [] };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g) return;
        if (!g.mode && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 12) {
          TL.closePops(); g.mode = g.it ? 'drag' : 'lasso';
          if (g.mode === 'drag') { ghost = document.createElement('div'); ghost.className = 'wy-ghost'; document.body.appendChild(ghost); selEl(g.it[0], g.it[1], true); }
          else { g.c = colAt(g.p[0]); lasso = document.createElementNS(NS, 'rect'); lasso.setAttribute('class', 'wy-lasso'); lasso.setAttribute('rx', 16); ctx.svg().appendChild(lasso); }
        }
        if (!g.mode) return;
        const p = TL.svgPt(ctx.svg(), e);
        if (g.mode === 'drag') {
          const tc = colAt(p[0]), c = g.it[0], d = ORDER[tc] - ORDER[c];
          ghost.style.left = e.clientX + 'px'; ghost.style.top = e.clientY + 'px';
          ghost.textContent = d === 1 ? `Make 1 ${PLN[tc]}` : d === -1 ? `Break into 10 ${PLN[tc]}s` : `1 ${PLN[c]}`;
          ghost.classList.toggle('go', Math.abs(d) === 1); g.tc = tc;
          v.box.querySelectorAll('.colbg').forEach(r => r.classList.toggle('hi', Math.abs(d) === 1 && r.dataset.col === tc));
        } else {
          const x = Math.min(p[0], g.p[0]), y = Math.min(p[1], g.p[1]), w = Math.abs(p[0] - g.p[0]), h = Math.abs(p[1] - g.p[1]);
          Object.entries({ x, y, width: w, height: h }).forEach(([a, b]) => lasso.setAttribute(a, b));
          g.ids = [];
          for (let k = 0; k < (s[g.c] || 0); k++) {
            const [bx, by, bw, bh] = B.box(s, g.c, k), cx = bx + bw / 2, cy = by + bh / 2, inn = cx > x && cx < x + w && cy > y && cy < y + h;
            selEl(g.c, k, inn); if (inn) g.ids.push(k);
          }
          lasso.classList.toggle('ten', g.ids.length >= 10 && g.c !== 'h');
        }
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null;
        if (ghost) { ghost.remove(); ghost = null; } if (lasso) { lasso.remove(); lasso = null; }
        if (!G0.mode) return e.type === 'pointerup' && this.tap(ctx, G0.el, pt(e));
        if (G0.mode === 'drag') {
          const [c, k] = G0.it, tc = G0.tc, d = ORDER[tc] - ORDER[c];
          if (d === -1) return ctx.act(() => this.brk(ctx, c, k));
          if (d === 1) return ctx.act(() => this.make(ctx, c, [k]));
          return ctx.draw();
        }
        if (G0.ids.length >= 10 && UP[G0.c]) return ctx.act(() => this.make(ctx, G0.c, G0.ids));
        if (G0.ids.length) { const ref = { ids: G0.ids }; ctx.sel = { c: G0.c, ids: G0.ids }; ctx.draw(); return ctx.bubble(pt(e), () => this.groupActs(ctx, G0.c, ref)); }
        ctx.draw();
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    help: [
      { demo: 'tap', say: 'Tap a bundle, a stick or a column. A bubble shows what you can do.', show: ctx => { const [x, y, w, h] = B.box(ctx.s, 't', 0); return { tap: true, pts: [P2S(ctx, x + w / 2, y + h / 2)] }; } },
      { demo: 'drag', say: 'Drag a ten to the Ones. It breaks into 10 ones.', show: ctx => { const [x, y, w, h] = B.box(ctx.s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, 900, y + h / 2), P2S(ctx, 1085, 300)] }; } },
      { demo: 'circle', say: 'Draw a ring around 10 ones. They make 1 ten.', show: ctx => ({ pts: ellipse(ctx, 1085, 76, 150, 82) }) },
      { demo: 'drag', say: 'Drag a ten into the bucket to make 1 hundred. You need 10 tens.', show: ctx => { const [x, y, w, h] = B.box(ctx.s, 't', 0); return { pts: [P2S(ctx, x + w / 2, y + h / 2), P2S(ctx, 300, 200), P2S(ctx, 190, 320)] }; } },
      { demo: 'step', say: 'Tap + or − at the top to add or take away 1.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-step[data-c="t"][data-d="1"]')] }) },
      { demo: 'colour', say: 'Tap a ten, then Colour. Colour 3 tens red to show 30.', show: ctx => { const [x, y, w, h] = B.box(ctx.s, 't', 1); return { tap: true, pts: [P2S(ctx, x + w / 2, y + h / 2)] }; } },
      { demo: 'field', say: 'Tap a ? to see the number. Tap the number to change it.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="n"]')] }) },
    ],
    tips: ['Ask "How many ones are in 1 ten?" before you break a ten, then break it to check.',
      'Circling 10 ones (a ring) is the same move as bundling real sticks with a rubber band.',
      'Colour 3 of the tens red, then ask: how much is red? (30)',
      'Keep the Number "?" hidden and let students count the bundles first; 👁 shows every answer at once.',
      'Undo takes back the last move; Start again goes back to the problem\'s own numbers.'],
    coach: [
      { at: ctx => { const [x, y, w, h] = B.box(ctx.s, 't', 0); return R2S(ctx, x, y, w, h); }, say: 'Tap a ten to see what you can do with it.', side: 'right' },
      { at: ctx => R2S(ctx, 946, 10, 280, 130), say: 'Fast way: draw a ring around 10 ones to make a ten.', side: 'below' },
      HELPBTN],
  };

  /* ================================================================ TOOL DEF 2: decimal grid */
  const grid = {
    title: 'Decimal grid', headH: 0, place: 'tab',
    col0: () => ({}),
    read: G.read, reset: G.reset,
    edit: { d: () => ({ title: 'Type a decimal (0 to 1)', value: G.dec(TL.wy.s), dot: true, ok: n => G.setVal(TL.wy.s, n) }) },
    cells: (s, i) => s.mode === 'tenths' ? Array.from({ length: 10 }, (_, r) => i * 10 + r) : [i],
    getC(s, i) { const cs = this.cells(s, i).map(c => s.col[c] || null); return cs.every(x => x === cs[0]) ? cs[0] : null; },
    setC(s, i, x) { this.cells(s, i).forEach(c => { if (x) s.col[c] = x; else delete s.col[c]; }); },
    extras: ctx => `<div class="wy-seg" role="group" aria-label="Cut the whole into">` +
      ['tenths', 'hundredths'].map(m => `<button data-mode="${m}" aria-pressed="${ctx.s.mode === m}">${m[0].toUpperCase() + m.slice(1)}</button>`).join('') + '</div>',
    headClick(ctx, b) { if (b.dataset.mode && b.dataset.mode !== ctx.s.mode) ctx.act(() => { G.setMode(ctx.s, b.dataset.mode); }); },
    draw(ctx) {
      const { s, v } = ctx, out = G.render(s, { hi: ctx.sel }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      const svg = ctx.svg(), before = svg.querySelector('.g-strip, .g-edge'), h = s.mode === 'hundredths';
      const add = (x, y, w, hh, fill, cell) => {
        const r = document.createElementNS(NS, 'rect');
        Object.entries({ x, y, width: w, height: hh, class: 'wy-cf h' }).forEach(([a, b]) => r.setAttribute(a, b));
        r.style.fill = fill; r.dataset.cell = cell; svg.insertBefore(r, before);
      };
      // tenths: a strip of one colour is drawn as one strip (keeps its outline); mixed strips show their hundredths
      const whole = h ? [] : Array.from({ length: 10 }, (_, c) => this.getC(s, c));
      whole.forEach((x, c) => { if (x) add(10 + c * 50, 10, 50, 500, x, c * 10); });
      Object.keys(s.col).forEach(i => { const c = Math.floor(i / 10); if (!whole[c]) add(10 + c * 50, 10 + (i % 10) * 50, 50, 50, s.col[i], i); });
    },
    parts: '[data-u]', partLabel: (ctx, el) => `${ctx.s.mode === 'tenths' ? 'Tenth' : 'Hundredth'} ${+el.dataset.u + 1}`,
    part: (ctx, el) => { const u = el.closest && el.closest('[data-u]'); return u ? 'u' + u.dataset.u : null; },
    getCol(s, id) { return this.getC(s, +id.slice(1)); },
    setCol(s, id, c) { this.setC(s, +id.slice(1), c); },
    acts(ctx, ref) {
      const { s } = ctx, i = ref.i, t = s.mode === 'tenths', unit = t ? 'tenth' : 'hundredth'; ctx.sel = i;
      return { title: `This ${unit}`, acts: [
        { id: 'to', ic: 'plus', label: 'Shade up to here', hint: 'Or drag across the grid', pri: true, run: () => { G.paintTo(s, i); } },
        { id: 'from', ic: 'minus', label: 'Unshade from here', hint: 'Takes the shading off from here on', dis: s.s <= i * G.step(s), why: 'This part is not shaded', run: () => { s.s = Math.min(s.s, i * G.step(s)); } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Two colours show 0.3 + 0.4', colour: { get: () => this.getC(s, ref.i), set: x => this.setC(s, ref.i, x) } },
        { id: 'cut', ic: t ? 'split' : 'join', label: t ? 'Cut into hundredths' : 'Join into tenths', hint: 'Or use the switch at the top', run: () => { G.setMode(s, t ? 'hundredths' : 'tenths'); ref.i = t ? ref.i * 10 + 9 : Math.floor(ref.i / 10); ctx.sel = ref.i; } }] };
    },
    tap(ctx, el, at) {
      TL.closePops(); const u = el.closest && el.closest('[data-u]'); if (!u) return;
      const ref = { i: +u.dataset.u }; ctx.sel = ref.i; ctx.draw(); ctx.bubble(at, () => this.acts(ctx, ref));
    },
    mount(ctx) {
      const { v, s } = ctx; let g = null;
      v.box.addEventListener('pointerdown', e => { const u = e.target.closest('[data-u]'); if (!u || e.button) return; g = { i: +u.dataset.u, moved: false, el: u }; v.box.setPointerCapture(e.pointerId); });
      v.box.addEventListener('pointermove', e => {
        if (!g) return; const u = TL.hitAt(e.clientX, e.clientY, '[data-u]'); if (!u) return;
        const i = +u.dataset.u; if (i === g.i && !g.moved) return;
        if (!g.moved) { TL.closePops(); ctx.save(); } g.moved = true; g.i = i; G.paintTo(s, i); ctx.draw();
      });
      v.box.addEventListener('pointerup', e => { if (!g) return; const G0 = g; g = null; if (!G0.moved) this.tap(ctx, G0.el, pt(e)); });
      v.box.addEventListener('pointercancel', () => { g = null; });
    },
    help: [
      { demo: 'paint', say: 'Drag across the grid to shade it.', show: ctx => ({ pts: [P2S(ctx, 35, 260), P2S(ctx, 185, 260), P2S(ctx, 335, 260)] }) },
      { demo: 'tap', say: 'Tap a part. A bubble shows what you can do with it.', show: ctx => ({ tap: true, pts: [P2S(ctx, 185, 260)] }) },
      { demo: 'colour', say: 'Colour parts in two colours to show 0.3 + 0.4.', show: ctx => ({ tap: true, pts: [P2S(ctx, 85, 260)] }) },
      { demo: 'step', say: 'Switch to hundredths: 0.7 is the same as 0.70.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-mode="hundredths"]')] }) },
      { demo: 'field', say: 'Tap a ? to see it. Tap the decimal to type a new one.', show: ctx => ({ tap: true, pts: [elC(ctx, '.wy-f [data-k="d"]')] }) },
    ],
    tips: ['Shade 7 tenths, then switch to hundredths: the shading stays, so 0.7 = 0.70 is seen, not told.',
      'Use two colours for addition: 3 tenths red + 4 tenths blue = 0.7.',
      'The 🪄 Colour parts pen (✎ in the title bar) colours many parts fast: drag it across the strips.',
      'Fractions are always stacked; the "In words" field reads the shading as tenths or hundredths.'],
    coach: [
      { at: ctx => R2S(ctx, 10, 10, 150, 500), say: 'Drag across the grid to shade it.', side: 'right' },
      { at: ctx => R2S(ctx, 160, 10, 50, 500), say: 'Tap a part to colour it or cut it into hundredths.', side: 'right' },
      HELPBTN],
  };

  /* ================================================================ TOOL DEF 3: number line */
  const dropJ = (s, from) => { Object.keys(s.col).forEach(k => { if (k[0] === 'j' && +k.slice(1) >= from) delete s.col[k]; }); Object.keys(s.jhide).forEach(k => { if (+k >= from) delete s.jhide[k]; }); };
  const line = {
    title: 'Number line', headH: 0, place: 'band',
    col0: () => ({}),
    read: N.read, reset: s => { N.reset(s); s.jhide = {}; },
    edit: { s: () => ({ title: 'Start at', value: N.startAt(TL.wy.s), ok: n => { const s = TL.wy.s; if (n < s.from || n > s.to) return false; dropJ(s, 0); s.jumps = []; s.shown = 0; s.marker = n; } }) },
    settings: {},
    extras(ctx) {
      const s = ctx.s, rng = f => n => { const r = { from: s.from, to: s.to, step: s.step }; r[f] = n; return N.setRange(s, r.from, r.to, r.step); };
      const F = (f, title) => { this.settings[f] = () => ({ title, value: s[f], ok: rng(f), bad: 'Use 2 to 20 equal steps' }); return `<button data-f="${f}" aria-label="${title}: ${fmt(s[f])}">${fmt(s[f])}</button>`; };
      return `<span class="wy-set">Line ${F('from', 'Start the line at')} to ${F('to', 'End the line at')} by ${F('step', 'Count by')}</span>`;
    },
    nearest: (s, x) => clamp(s.from + Math.round((x - 60) / 980 * (s.to - s.from) / s.step) * s.step, s.from, s.to),
    draw(ctx) {
      const { s, v } = ctx, sel = ctx.sel || {};
      const out = N.render(s, { hi: ctx.hiT != null ? ctx.hiT : sel.t, selJ: sel.j, ghostNext: 'tap: next jump', preview: ctx.preview }); v.box.innerHTML = out.svg; v.fit.set(out.W, out.H);
      Object.entries(s.col).forEach(([id, c]) => {
        if (id[0] === 'j') {
          const g = v.box.querySelector(`.nl-jump[data-jump="${id.slice(1)}"]`); if (!g) return;
          g.querySelectorAll('.nl-arc').forEach(a => { a.style.stroke = c; }); g.querySelectorAll('.nl-head').forEach(a => { a.style.fill = c; });
          g.querySelectorAll('.nl-jl').forEach(a => { a.style.fill = 'var(--ink)'; });
        } else {
          const hit = v.box.querySelector(`[data-tick="${id.slice(1)}"]`); if (!hit) return;
          const tick = hit.nextElementSibling, lab = tick && tick.nextElementSibling, x = +tick.getAttribute('x1');
          tick.style.stroke = c; tick.style.strokeWidth = 7;
          const r = document.createElementNS(NS, 'rect');
          Object.entries({ x: x - 42, y: 262, width: 84, height: 56, rx: 12, class: 'wy-cf' }).forEach(([a, b]) => r.setAttribute(a, b));
          r.style.fill = c; r.style.fillOpacity = '.38'; r.style.stroke = c; r.style.strokeWidth = 3; hit.parentNode.insertBefore(r, lab);
        }
      });
    },
    parts: '[data-tick], .nl-jump', partLabel: (ctx, el) => el.dataset.tick != null ? 'Number ' + fmt(+el.dataset.tick) : 'Jump ' + (+el.dataset.jump + 1),
    part: (ctx, el) => { if (!el.closest) return null; const j = el.closest('[data-jump]'), t = el.closest('[data-tick]'); return j ? 'j' + j.dataset.jump : t ? 'v' + t.dataset.tick : null; },
    getCol: (s, id) => s.col[id] || null,
    setCol: (s, id, c) => { if (c) s.col[id] = c; else delete s.col[id]; },
    tickActs(ctx, t) {
      const { s } = ctx, land = N.land(s); ctx.sel = { t };
      return { title: fmt(t), acts: [
        { id: 'jump', ic: 'jump', label: `Jump here from ${fmt(land)}`, hint: 'Or drag from one number to another', pri: true, dis: land === t, why: 'You are already there', run: () => { dropJ(s, s.shown); N.addJump(s, land, t); ctx.toast(`Jump ${N.lbl({ a: land, b: t })}`); } },
        { id: 'start', ic: 'mark', label: 'Start here', hint: 'Takes away the jumps', run: () => { dropJ(s, 0); s.jumps = []; s.shown = 0; s.marker = t; } },
        s.hide[t] ? { id: 'unhide', ic: 'eye', label: 'Show this number', hint: 'Takes away the ?', run: () => { delete s.hide[t]; } }
          : { id: 'hide', ic: 'eyeoff', label: 'Hide this number', hint: 'It shows a ? to work out', run: () => { s.hide[t] = true; s.rev['v' + t] = false; s.all = false; } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour this number', colour: { get: () => s.col['v' + t] || null, set: x => this.setCol(s, 'v' + t, x) } }] };
    },
    jumpActs(ctx, i) {
      const { s } = ctx; if (i >= s.shown) return null; ctx.sel = { j: i };
      const hid = s.jhide[i] && !TL.shown(s, 'j' + i);
      return { title: `Jump ${N.lbl(s.jumps[i])}`, acts: [
        hid ? { id: 'show', ic: 'eye', label: 'Show the size', hint: 'Or tap its ?', pri: true, run: () => { s.rev['j' + i] = true; } }
          : { id: 'hide', ic: 'eyeoff', label: 'Hide the size', hint: 'It shows a ? to work out', pri: true, run: () => { s.jhide[i] = true; s.rev['j' + i] = false; s.all = false; } },
        { id: 'col', ic: 'palette', label: 'Colour', hint: 'Colour jumps to compare them', colour: { get: () => s.col['j' + i] || null, set: x => this.setCol(s, 'j' + i, x) } },
        { id: 'del', ic: 'close', label: 'Take this jump away', hint: 'And the jumps after it', close: true, run: () => { dropJ(s, i); s.jumps = s.jumps.slice(0, i); s.shown = Math.min(s.shown, i); s.marker = N.land(s); } }] };
    },
    tap(ctx, el, at) {
      TL.closePops(); if (!el.closest) return;
      const jp = el.closest('[data-jump]'), tk = el.closest('[data-tick]');
      if (jp) { const i = +jp.dataset.jump; ctx.sel = { j: i }; ctx.draw(); return ctx.bubble(at, () => this.jumpActs(ctx, i)); }
      if (tk) { const t = +tk.dataset.tick; ctx.sel = { t }; ctx.draw(); return ctx.bubble(at, () => this.tickActs(ctx, t)); }
    },
    mount(ctx) {
      const { v, s } = ctx; s.jhide = s.jhide || {}; let g = null;
      v.box.addEventListener('pointerdown', e => {
        if (e.button) return;
        const q = e.target.closest('[data-q]'), nj = e.target.closest('[data-nj]'), tk = e.target.closest('[data-tick]');
        if (q) { s.rev[q.dataset.q] = true; return ctx.draw(); }
        if (nj) { TL.closePops(); return ctx.act(() => N.next(s)); }
        g = { x: e.clientX, y: e.clientY, a: tk ? +tk.dataset.tick : null, el: e.target, moved: false };
        v.box.setPointerCapture(e.pointerId);
      });
      v.box.addEventListener('pointermove', e => {
        if (!g || g.a == null) return;
        if (!g.moved && Math.hypot(e.clientX - g.x, e.clientY - g.y) < 12) return;
        if (!g.moved) TL.closePops(); g.moved = true;
        const x = TL.svgPt(ctx.svg(), e)[0]; ctx.preview = { a: g.a, x }; ctx.hiT = this.nearest(s, x); ctx.draw();
      });
      const end = e => {
        if (!g) return; const G0 = g; g = null; ctx.preview = null; ctx.hiT = null;
        if (G0.moved && e.type === 'pointerup') { const b = this.nearest(s, TL.svgPt(ctx.svg(), e)[0]); if (b !== G0.a) return ctx.act(() => { dropJ(s, s.shown); N.addJump(s, G0.a, b); ctx.toast(`Jump ${N.lbl({ a: G0.a, b })}`); }); return ctx.draw(); }
        if (!G0.moved && e.type === 'pointerup') return this.tap(ctx, G0.el, pt(e));
        ctx.draw();
      };
      v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
    },
    help: [
      { demo: 'jump', say: 'Drag from one number to another to make a jump.', show: ctx => ({ pts: [500, 600, 700, 800].map(n => P2S(ctx, N.X(ctx.s, n), 230 - (n === 500 || n === 800 ? 0 : 60))) }) },
      { demo: 'tap', say: 'Tap the faint jump to show the next one.', show: ctx => { const s = ctx.s, j = s.jumps[s.shown] || s.jumps[0]; return { tap: true, pts: [j ? P2S(ctx, (N.X(s, j.a) + N.X(s, j.b)) / 2, 150) : P2S(ctx, N.X(s, s.from), 230)] }; } },
      { demo: 'tap', say: 'Tap a number to jump there, start there or hide it.', show: ctx => ({ tap: true, pts: [P2S(ctx, N.X(ctx.s, ctx.s.to - ctx.s.step), 260)] }) },
      { demo: 'colour', say: 'Tap a jump to hide its size or colour it.', show: ctx => { const s = ctx.s, j = s.jumps[0]; return { tap: true, pts: [j ? P2S(ctx, (N.X(s, j.a) + N.X(s, j.b)) / 2, 160) : null] }; } },
      { demo: 'field', say: 'Tap the numbers at the top to change the line.', show: ctx => ({ tap: true, pts: [elC(ctx, '[data-f="step"]')] }) },
    ],
    tips: ['Show one jump at a time: the faint jump is the next step of the model; students say it before you tap.',
      'Hide a number or a jump size (?) to make the missing number the question.',
      'Colour the jumps of one strategy green and another strategy orange to compare them.',
      'The line range (from, to, by) is in the header; it opens from the problem\'s own numbers.'],
    coach: [
      { at: ctx => R2S(ctx, N.X(ctx.s, 500) - 44, 160, 88, 180), say: 'Drag from this number to another one to make a jump.', side: 'right' },
      { at: ctx => R2S(ctx, N.X(ctx.s, 900) - 44, 160, 88, 180), say: 'Tap a number to see what you can do.', side: 'right' },
      HELPBTN],
  };

  const DEFS = { bundles, grid, line };
  TL.wyDefs = DEFS;
  TL.page({ opt: 'WY', name: 'Touch + Context', build(k, s, win) { shell(k, s, win, DEFS[k]); } });
})();
