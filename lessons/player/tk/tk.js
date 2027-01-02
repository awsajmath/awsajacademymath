/* Awsaj tool kit: the "Touch + Context" (WY) shell every new tool is built on.
   Spec: lessons/_kit/handoff/fable/TOOL_DESIGN.md (design system, template API). Guide for new tools: lessons/_kit/handoff/team/TOOLKIT.md.
   Loaded by tools.js right after tools2.js (before player.js), with tk.css. A tool is one def:
     AwsajTool.define({ key, title, icon, place, init, read, edit, draw, parts, part, partLabel, getCol, setCol, tap, mount, help, tips, coach, ... })
   The shell gives every tool the same window chrome (? ✎ 💬 A− A+ dock ✕), header band (values as fields: "?" until shown,
   tap to change with a keypad / digit picker / choice list), 👁 show answer, Undo (30), Start again, context bubbles with
   hints and why-disabled toasts, recolour (bubble Colour ▸ and the 🪄 magic pen through partAt / getColour / setColour),
   ink drawn on the tool in drawing units, ? help with Show me, first-time coach marks, keyboard access, light / dark tokens,
   and remembering (problem setup -> saved state for this lesson + problem -> device preferences -> defaults).
   Two ways to show a tool: AwsajTK.open(key, cfg) (a floating player window, the default today) and
   AwsajTK.mount(key, container, cfg, opts) (any box: the A+ layout's tab / band / split).
   The switch: ⚙ "New tools (beta)" (on by default; remembered on this device) picks the kit tool or the old one. */
(function () {
  'use strict';
  if (window.AwsajTK && !window.AwsajTK.later) return;      // later: tk/later.js's stand-in, which this file replaces
  const ME = (document.currentScript && document.currentScript.src) || '';
  const DIR = ME.replace(/tk\.js(\?.*)?$/, '');
  if (DIR && !document.querySelector('link[href*="tk/tk.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'tk.css'; (document.head || document.documentElement).appendChild(l);
  }
  const NS = 'http://www.w3.org/2000/svg';
  const RM = () => !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  // the arrowhead of a jump drawn M x1 y1 Q cx cy x2 y2, sw wide: its tip on the end of the curve (or `over` past it), pointing
  // the way the curve comes in (the same head as lessons/_kit/jump_heads.py). open: two lines in place of a triangle
  const jumpHead = (x1, y1, cx, cy, x2, y2, sw, over, open) => { const L = Math.min(Math.max(Math.min(4.2 * sw, 9 + 2.2 * sw), 9), Math.max(Math.abs(x2 - x1) * .45, 5)); let t = 1, dx = 0, dy = 0, d = 0;
    while (t > .02 && d < L) { t -= .02; const u = 1 - t; dx = x2 - (u * u * x1 + 2 * t * u * cx + t * t * x2); dy = y2 - (u * u * y1 + 2 * t * u * cy + t * t * y2); d = Math.hypot(dx, dy); }
    dx /= d || 1; dy /= d || 1; const x = x2 + dx * (over || 0), y = y2 + dy * (over || 0), p = k => `${(x - dx * L + dy * L * k).toFixed(1)},${(y - dy * L - dx * L * k).toFixed(1)}`, tip = `${x.toFixed(1)},${y.toFixed(1)}`;
    return open ? `M${p(.5)} L${tip} L${p(-.5)}` : `M${tip} L${p(.5)} L${p(-.5)} Z`; };
  const fmt = (n, dp) => { if (typeof n !== 'number' || !isFinite(n)) return String(n == null ? '' : n); if (Math.abs(n) < 1e-9) n = 0;
    return n.toLocaleString('en-US', dp != null ? { minimumFractionDigits: dp, maximumFractionDigits: dp } : { maximumFractionDigits: 6 }).replace('-', '−'); };
  const fracHTML = (n, d) => `<span class="fr"><span>${esc(n)}</span><span>${esc(d)}</span></span>`;
  const fracText = s => esc(s).replace(/(\d+)\/(\d+)/g, '<span class="fr"><span>$1</span><span>$2</span></span>');
  const T = (x, y, s, size, cls = 't-ink', anchor = 'middle', weight = 700) =>
    `<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" font-weight="${weight}" dominant-baseline="middle" class="${cls}">${esc(s)}</text>`;
  function parseNum(v) {                     // 12, "12", "1,200", "3/4", "1 1/4", "−2", "0.5"
    if (typeof v === 'number') return v;
    if (typeof v !== 'string') return NaN;
    const s = v.trim().replace(/[−–]/g, '-').replace(/,/g, '');
    let m = s.match(/^(-?)(\d+)\s+(\d+)\/(\d+)$/); if (m) return (m[1] ? -1 : 1) * (+m[2] + m[3] / m[4]);
    m = s.match(/^(-?\d*\.?\d+)\/(\d*\.?\d+)$/); if (m) return m[1] / m[2];
    return s === '' ? NaN : +s;
  }
  const num = (v, d) => { const x = parseNum(v); return Number.isFinite(x) ? x : d; };
  const int = (v, d) => { const x = parseNum(v); return Number.isFinite(x) ? Math.round(x) : d; };
  // a cfg from the guide is a plain object; a click from a toolbar button passes an Event
  function norm(cfg) {
    if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg) || typeof cfg.preventDefault === 'function' || cfg.nodeType) return {};
    try { return JSON.parse(JSON.stringify(cfg)); } catch (e) { return {}; }
  }
  const grade = () => String((window.LESSON || {}).grade || '').toUpperCase();
  const LS = {
    get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* private mode */ } },
    del(k) { try { localStorage.removeItem(k); } catch (e) { /* private mode */ } },
    keys(pre) { try { return Object.keys(localStorage).filter(x => x.startsWith(pre)); } catch (e) { return []; } },
  };
  const K_BETA = 'awsajPlayer:newTools', K_TIPS = 'awsajPlayer:toolTips', K_THEME = 'awsajPlayer:toolTheme', K_COACH = 'awsajPlayer:coach:';
  const K_PREF = 'awsajTK:pref:', K_STATE = 'awsajTK:s:';
  // the player's magic-colour palette (lessons/player/magic.js), so tool colours and slide colours match
  const COLORS = [['#E53935', 'Red'], ['#FB8C00', 'Orange'], ['#FDD835', 'Yellow'], ['#43A047', 'Green'], ['#1E88E5', 'Blue'], ['#D81B60', 'Pink']];
  const INKC = [['ink', 'Black']].concat(COLORS);

  /* ---------- icons: Lucide (vendor/lucide.js, ISC), one set for the whole player; the keys tools use -> the Lucide name ---------- */
  if (!window.AwsajIcons && DIR && document.readyState === 'loading') document.write('<script src="' + DIR + '../vendor/lucide.js"><\/script>');
  const P = {
    chat: 'message-square', close: 'x', eye: 'eye', eyeoff: 'eye-off', plus: 'plus', minus: 'minus', undo: 'undo-2', reset: 'rotate-ccw',
    make: 'group', brk: 'ungroup', split: 'grid-2x2', join: 'columns-3', jump: 'redo', next: 'arrow-right', tap: 'pointer',
    pencil: 'pen-line', mark: 'map-pin', hi: 'highlighter', eraser: 'eraser', wand: 'paintbrush', check: 'check', trash: 'trash-2',
    back: 'chevron-left', fwd: 'chevron-right', palette: 'palette', none: 'ban', fill: 'paint-bucket',
    help: 'circle-help', resize: 'move-diagonal-2', del: 'delete', speak: 'volume-2', mute: 'volume-x',
    turn: 'rotate-cw', play: 'play', down: 'chevron-down', up: 'chevron-up',
  };
  const icon = n => `<svg class="ic" data-lu="${P[n] || n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${window.AwsajIcons ? window.AwsajIcons.inner(P[n] || n) : ''}</svg>`;
  const HAND = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#fff" stroke="#1f4f9f" stroke-width="1.6" stroke-linejoin="round" d="M9 11V5a2 2 0 0 1 4 0v4a2 2 0 0 1 4 .5 2 2 0 0 1 4 .5v4a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-3l-3-5a2 2 0 0 1 3-2l1 1z"/></svg>';
  const pt = e => ({ left: e.clientX - 4, top: e.clientY - 4, right: e.clientX + 4, bottom: e.clientY + 4, width: 8, height: 8 });
  const rectAt = el => el.getBoundingClientRect();
  const svgPt = (svg, e) => { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; const q = p.matrixTransform(svg.getScreenCTM().inverse()); return [q.x, q.y]; };
  const hitAt = (x, y, sel) => { const el = document.elementFromPoint(x, y); return el && el.closest ? el.closest(sel) : null; };

  /* ---------- theme (tools only; the lesson stays as it is) ---------- */
  const theme = {
    get() { const t = LS.get(K_THEME, 'light'); return ['light', 'dark', 'auto'].includes(t) ? t : 'light'; },
    apply() {
      const t = theme.get(), dark = t === 'dark' || (t === 'auto' && window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches);
      document.documentElement.dataset.tkTheme = dark ? 'dark' : 'light';
    },
    set(t) { LS.set(K_THEME, t); theme.apply(); },
  };
  theme.apply();

  /* ---------- popovers: one at a time (bubble, keypad, help, feedback) ---------- */
  let pop = null, popClose = null;
  function closePops() { if (pop) { const el = pop; pop = null; el.remove(); const c = popClose; popClose = null; if (c) c(); } }
  document.addEventListener('pointerdown', e => { if (pop && !pop.contains(e.target) && !(e.target.closest && e.target.closest('[data-keep-pop]'))) closePops(); }, true);
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && pop) { closePops(); e.stopPropagation(); } }, true);
  // the gear's panel closes with one tap anywhere outside it (TOOLS_PLAN: Tim, 4 Dec)
  document.addEventListener('pointerdown', e => {
    LIVE.forEach(ctx => { if (!ctx.gearOn) return; const t = e.target; if (!t.closest) return;
      if (t.closest('.wy-gp') && ctx.v.gear.contains(t)) return; if (t.closest('[data-t="gear"]') && ctx.root.contains(t)) return;
      if (pop && pop.contains(t)) return; gear(ctx, false); });
  }, true);
  function place(el, r, pref = 'below', avoid) {
    const pw = el.offsetWidth, ph = el.offsetHeight, m = 8;
    let x = r.left + r.width / 2 - pw / 2, y = pref === 'above' ? r.top - ph - 12 : r.bottom + 12;
    if (pref !== 'above' && y + ph > innerHeight - m) y = r.top - ph - 12;
    if (pref === 'above' && y < m) y = r.bottom + 12;
    if (pref === 'right') { x = r.right + 12; y = r.top + r.height / 2 - ph / 2; if (x + pw > innerWidth - m) x = r.left - pw - 12; }
    // never over the A+ header (Settings) or bottom bar: inside the area tools live in (flip below / above first)
    const A = window.AwsajAplus && window.AwsajAplus.area ? window.AwsajAplus.area() : { t: m, b: innerHeight - m };
    const T0 = Math.max(m, A.t);
    // a tool's bubble never covers that tool's bottom bar (Start again, Show answer): it stays above the bar when it fits
    let B0 = Math.min(innerHeight - m, A.b);
    if (avoid && avoid.height && avoid.top - 8 - T0 >= ph && r.top < avoid.top) B0 = Math.min(B0, avoid.top - 8);
    if (pref !== 'right' && y < T0 && r.bottom + 12 + ph <= B0) y = r.bottom + 12;
    if (pref !== 'right' && y + ph > B0 && r.top - ph - 12 >= T0) y = r.top - ph - 12;
    el.style.left = clamp(x, m, Math.max(m, innerWidth - pw - m)) + 'px'; el.style.top = clamp(y, T0, Math.max(T0, B0 - ph)) + 'px';
  }
  function popup(html, r, cls, pref, onClose) {
    closePops();
    pop = document.createElement('div'); pop.className = 'wy wy-pop ' + (cls || ''); pop.innerHTML = html; document.body.appendChild(pop);
    popClose = onClose || null; place(pop, r, pref); return pop;
  }
  function keypad({ anchor, title = 'Type a number', value = '', dot = false, neg = false, onOk, pref }) {
    let v = String(value == null ? '' : value);
    const r = anchor.getBoundingClientRect ? anchor.getBoundingClientRect() : anchor;
    const keys = ['1', '2', '3', '4', '5', '6', '7', '8', '9', dot ? '.' : neg ? '−' : 'C', '0', '⌫'];
    const el = popup(`<div class="kp-title">${esc(title)}</div><div class="kp-disp" aria-live="polite"></div><div class="kp-keys">` +
      keys.map(k => `<button type="button" data-k="${k}" aria-label="${k === '⌫' ? 'Delete' : k === 'C' ? 'Clear' : k}">${k === '⌫' ? icon('del') : k}</button>`).join('') +
      `<button type="button" class="cx" data-k="x">Cancel</button><button type="button" class="ok" data-k="ok" style="grid-column:span 2">${icon('check')}OK</button></div>`, r, 'wy-kp', pref);
    el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', title);
    const disp = el.querySelector('.kp-disp'), show = () => { disp.textContent = v || ' '; };
    let fresh = true; show();
    const press = k => {
      if (k === 'x') return closePops();
      if (k === 'ok') { const out = v.replace('−', '-'); closePops(); if (out !== '' && out !== '-') onOk(out); return; }
      if (k === '⌫') v = fresh ? '' : v.slice(0, -1);
      else if (k === 'C') v = '';
      else if (k === '−') { v = v.startsWith('−') ? v.slice(1) : '−' + (fresh ? '' : v); }
      else if (k === '.') { if (fresh) v = '0'; if (!v.includes('.')) v += '.'; }
      else { if (fresh) v = ''; if (v.replace(/[.−]/g, '').length < 6) v += k; }
      fresh = false; show();
    };
    el.addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (b) press(b.dataset.k); });
    el.tabIndex = -1; el.focus();
    el.addEventListener('keydown', e => { if (/^[0-9]$/.test(e.key) || (dot && e.key === '.')) press(e.key); else if (e.key === '-' && neg) press('−'); else if (e.key === 'Backspace') press('⌫'); else if (e.key === 'Enter') { e.preventDefault(); press('ok'); } });
    return el;
  }
  function digits({ anchor, value, onPick, title = 'Pick a digit', max = 9 }) {
    let h = `<div class="kp-title">${esc(title)}</div><div class="kp-keys">`;
    for (let d = 0; d <= 9; d++) h += `<button type="button" data-d="${d}"${d > max ? ' disabled' : ''}${+value === d ? ' class="ok"' : ''}>${d}</button>`;
    const el = popup(h + '</div>', anchor.getBoundingClientRect(), 'wy-kp digits');
    el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', title);
    el.addEventListener('click', e => { const b = e.target.closest('[data-d]'); if (!b) return; closePops(); onPick(+b.dataset.d); });
    el.tabIndex = -1; el.focus();
    el.addEventListener('keydown', e => { if (/^[0-9]$/.test(e.key) && +e.key <= max) { closePops(); onPick(+e.key); } });
    return el;
  }
  function choice({ anchor, value, options, onPick, title = 'Choose' }) {
    const el = popup(`<div class="kp-title">${esc(title)}</div><div class="kp-keys" role="menu">` + options.map(([v, l]) => `<button type="button" role="menuitem" data-v="${esc(v)}"${String(v) === String(value) ? ' class="ok"' : ''}>${esc(l)}</button>`).join('') + '</div>',
      anchor.getBoundingClientRect(), 'wy-kp choice');
    el.addEventListener('click', e => { const b = e.target.closest('[data-v]'); if (!b) return; closePops(); onPick(b.dataset.v); });
    const f = el.querySelector('button'); if (f) f.focus({ preventScroll: true });
    return el;
  }

  /* ---------- live tools ---------- */
  const DEFS = {};
  const LIVE = new Set();
  let coachEl = null, ringEl = null, coachCtx = null;
  const dropCoach = () => { if (coachEl) coachEl.remove(); if (ringEl) ringEl.remove(); coachEl = ringEl = coachCtx = null; };
  // a first-time tip stays while the tool is used; a press anywhere else (the title bar, the lesson, a dialog) puts it away for now
  document.addEventListener('pointerdown', e => { if (coachEl && coachCtx && !coachEl.contains(e.target) && !coachCtx.root.contains(e.target)) dropCoach(); }, true);
  // Magic color over a tool's picture: magic.js (on window, first) colours the part; the tool's own tap (shade a part, add a
  // counter) must not also run, so the press stops here, before it reaches the picture (Tim 14 Dec item 7)
  // (a drag is not a tap: magic.js marks it with mg-drag and hands it to the tool, so its pieces still move, Tim 23 Dec)
  const wandOn = () => { const c = document.body.classList; return c.contains('mg-color') && !c.contains('mg-drag'); };
  ['pointerdown', 'pointerup'].forEach(t => document.addEventListener(t, e => {
    if (wandOn() && e.target.closest && e.target.closest('.wyt .wy-svg')) e.stopPropagation();
  }, true));
  const SKIP = ['ink'];
  const snap = s => JSON.stringify(s, function (k, v) { return this === s && SKIP.includes(k) ? undefined : v; });
  const hash = o => { const s = JSON.stringify(o || {}); let h = 5381; for (let i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); };
  const lessonId = () => (window.LESSON || {}).id || location.pathname;
  function probKey() {
    try { const q = window.AwsajPlayer && window.AwsajPlayer.currentProblem && window.AwsajPlayer.currentProblem(); return q ? (q.key || q.label || 'slide') : 'none'; } catch (e) { return 'none'; }
  }

  /* mount(key, host, cfg, opts): draws the tool into host and returns its ctx.
     opts: { win (the .panel when in a floating window), chrome (true: own ? ✎ 💬 A− A+ row, for the A+ deck), problem, store } */
  function mount(key, host, cfgRaw, opts) {
    opts = opts || {};
    const def = DEFS[key]; if (!def) throw new Error('No kit tool ' + key);
    let cfg = norm(cfgRaw);
    const root = document.createElement('div');
    root.className = 'wy wyt' + (opts.win ? '' : ' mounted'); root.dataset.tool = def.key;
    // the shared tool frame (TOOLS_PLAN, 4 Dec): the picture fills the top; under it the step words, then the tool's own
    // readings and big buttons / steppers, then the frame's bottom bar (Load this problem, Start again, Show steps,
    // Show answer, Undo, pen, A− / A+, help, Feedback). The window's title bar keeps only the title and close.
    root.innerHTML = `<div class="wy-mrow" hidden></div>` +
      `<div class="wy-main"><div class="wy-host"><div class="wy-pic"><div class="wy-head" style="height:${def.headH || 0}px"></div>` +
      `<div class="wy-psvg"><div class="wy-svg"></div><div class="wy-pen" hidden></div></div></div></div><div class="wy-dm" hidden></div></div>` +
      `<div class="wy-say" aria-live="polite" hidden></div><div class="wy-note" aria-live="polite"></div>` +
      `<div class="wy-top"><div class="wy-vals"></div><div class="wy-inkbar" hidden></div></div>` +
      `<div class="wy-bar" role="toolbar" aria-label="Tool buttons"></div><div class="wy-gear" hidden></div>`;
    host.appendChild(root);
    const q = x => root.querySelector(x);
    const v = { root, vals: q('.wy-vals'), inkbar: q('.wy-inkbar'), note: q('.wy-note'), head: q('.wy-head'), box: q('.wy-svg'), pen: q('.wy-pen'), host: q('.wy-host'), pic: q('.wy-pic'), bar: q('.wy-bar'), say: q('.wy-say'), gear: q('.wy-gear'), mrow: q('.wy-mrow'), dm: q('.wy-dm') };
    // a set-up opened from the Guide gets the problem's own numbers too, not only one loaded with Load (Tim, 22 Dec: Grid
    // paper opened 11 by 6 for "9 cm long and 4 cm wide")
    if (opts.problem == null && !opts.store) cfg = fitProb(def, key, cfg);
    const pkey = opts.problem != null ? opts.problem : (Object.keys(cfg).length ? probKey() : 'menu');
    const store = opts.store || (K_STATE + lessonId() + ':' + pkey + ':' + def.key + ':' + hash(cfg));
    const pref = LS.get(K_PREF + def.key, {}) || {};
    const ctx = { k: def.key, key, def, cfg, v, root, win: opts.win || null, opts, store, sel: null, hist: [], grade: grade(),
      z: clamp(+pref.zoom || 1, 0.7, 1.45), ink: { on: false, player: false, tool: pref.inktool || 'pen', c: pref.inkc || 'ink' }, W: 1, H: 1 };
    // the model: the problem's setup (def.init), then the class's saved moves for this lesson + problem
    let s = def.init(cfg, ctx) || {};
    s.rev = s.rev || {}; s.all = !!s.all; s.col = s.col || (def.col0 ? def.col0(s) : {}); s.ink = [];
    ctx.s = s; ctx.start = snap(s);
    // a problem loaded with "Load this problem" (or opened with its numbers): Start again goes back to it, not to blank
    ctx.offer = opts.offer ? norm(opts.offer) : null;
    if (real(cfg)) { ctx.loaded = cfg; ctx.ldSteps = opts.steps || null; }
    else { const ld = LS.get(store + ':ld', null); if (ld && ld.cfg) { try { const s1 = def.init(norm(ld.cfg), ctx) || {}; fresh(ctx, s1); ctx.start = snap(s1); ctx.loaded = norm(ld.cfg); ctx.ldSteps = ld.steps || null; } catch (e) { /* an old set-up */ } } }
    const saved = LS.get(store, null);
    if (saved && saved.v === 1 && saved.s && typeof saved.s === 'object') { try { restore(ctx, saved.s); ctx.s.ink = Array.isArray(saved.s.ink) ? saved.s.ink : []; } catch (e) { ctx.s = s; } }
    else if (def.load) def.load(ctx);
    root.style.setProperty('--z', ctx.z);
    ctx.svg = () => v.box.querySelector('svg');
    ctx.toast = m => toast(root, m);
    ctx.save = () => { ctx.hist.push(snap(ctx.s)); if (ctx.hist.length > 30) ctx.hist.shift(); };
    ctx.act = fn => { if (ctx.tr && !ctx.tr.move) return false; if (ctx.tr) { ctx.tr.msg = ''; ctx.tr.bad = false; } leaveSteps(ctx); ctx.save(); let r; try { r = fn(); } catch (e) { ctx.hist.pop(); throw e; } if (r === false) ctx.hist.pop(); ctx.draw(); return r; };
    ctx.undo = () => { if (ctx.stp && !ctx.tr) { leaveSteps(ctx, true); return ctx.draw(); } const j = ctx.hist.pop(); if (!j) return; const ink = ctx.s.ink; restore(ctx, JSON.parse(j)); ctx.s.ink = ink; ctx.sel = null; ctx.draw(); };
    ctx.reset = () => { leaveSteps(ctx); ctx.save(); restore(ctx, JSON.parse(ctx.start)); ctx.s.ink = []; ctx.sel = null; ctx._sideNo = null; /* the layout is chosen again for the start */ if (def.onReset) def.onReset(ctx); ctx.draw(); };
    ctx.draw = () => { ctx._rw = v.host.clientWidth; ctx._rh = v.host.clientHeight - HH(ctx); ctx.minFs = 0; learnSlide(ctx); ctx._hid = 0; inPart(ctx.part, () => ownPic(ctx) || def.draw(ctx)); if (ctx.sl) window.AwsajSlide.paint(ctx); stepHi(ctx); paintInk(ctx); focusables(ctx); header(ctx); paintBar(ctx); paintDemo(ctx); persist(ctx); fit(ctx); if (ctx._anim) { const f = ctx._anim; ctx._anim = null; try { f(); } catch (e) { /* an animation that does not fit */ } } };
    // readable drawings (tool_read): the room the picture has (px), the size the smallest number students read should show
    // at (px, grows with A− / A+), and a tool's text scale. A tool sets ctx.minFs (drawing units) in draw: the kit then
    // never draws the picture so small that this text is under txtPx (the panel scrolls instead; a band asks for the height)
    ctx.room = () => ({ w: v.host.clientWidth || 0, h: Math.max(0, v.host.clientHeight - HH(ctx)) });
    ctx.txtPx = () => txtPx(ctx);
    ctx.wantH = () => wantH(ctx);
    ctx.bubble = (at, spec, onClose) => bubble(ctx, at, spec, onClose);
    ctx.ask = (anchor, ed) => askValue(ctx, anchor, ed);      // a keypad / choice list from a bubble action (wave 3)
    ctx.toScreen = (x, y) => P2S(ctx, x, y);
    // counts what is still hidden (the picture and the header ask), so Show answer only shows when it has something to show (tool audit D14)
    ctx.shown = k => { const on = !!(ctx.s.all || ctx.s.rev[k]); if (!on) ctx._hid = (ctx._hid || 0) + 1; return on; };
    // the magic-pen bridge (TOOL_DESIGN 5.1): colours belong to the tool, by stable part id
    ctx.partAt = el => (el && def.part) ? def.part(ctx, el) : null;
    ctx.getColour = id => def.getCol ? def.getCol(ctx, id) : null;
    ctx.setColour = (id, c) => { if (!def.setCol || !id) return false; ctx.save(); def.setCol(ctx, id, c || null); ctx.draw(); return true; };
    // Magic color inside a closed loop drawn with the pen on the tool (Tim 14 Dec item 7): the loop fills; the same color again clears it
    ctx.inkFillAt = (x, y, c) => inkFillAt(ctx, x, y, c);
    ctx.summary = () => def.summary ? def.summary(ctx) : JSON.parse(snap(ctx.s));
    ctx.setZoom = z => { const z0 = ctx.z; ctx.z = clamp(+(+z).toFixed(2), 0.7, 1.45); root.style.setProperty('--z', ctx.z); savePref(ctx); ctx.draw();
      if (ctx.win && ctx.win._wyZoom) ctx.win._wyZoom(z0, ctx.z); if (ctx.win && ctx.win._wyFit) ctx.win._wyFit();
      // the A+ layout grows (or shrinks) the tool's tab, band or split with A+ / A− (tool audit A8)
      (ctx.win || root).dispatchEvent(new CustomEvent('wy-zoom', { bubbles: true, detail: { z0, z: ctx.z } })); };
    ctx.inkMode = on => setInk(ctx, on);
    ctx.help = (i, tab) => help(ctx, i || 0, tab);
    ctx.coach = force => coach(ctx, force);
    ctx.load = () => loadThis(ctx);
    ctx.showSteps = () => nextStep(ctx);
    ctx.destroy = () => { if (!LIVE.has(ctx)) return; stopLoop(ctx); clearTimeout(ctx._saveT); persist(ctx, true); LIVE.delete(ctx); if (coachCtx === ctx) dropCoach(); if (ctx.ro) ctx.ro.disconnect(); if (pop && pop._ctx === ctx) closePops(); };
    ctx.close = () => { ctx.s.ink = []; persist(ctx, true); ctx.destroy(); };    // ✕: keeps the values, clears the ink (Tim)
    root._tk = ctx;
    if (ctx.win) ctx.win._tk = ctx;
    // the picture keeps its shape inside its box
    ctx.ro = window.ResizeObserver ? new ResizeObserver(() => fit(ctx)) : null; if (ctx.ro) ctx.ro.observe(v.host);
    v.vals.addEventListener('click', e => headClick(ctx, e));
    v.vals.addEventListener('pointerdown', e => { const b = e.target.closest && e.target.closest('[data-cd]'); if (b && !b.disabled && !e.button) hold(ctx, b, e); });
    v.bar.addEventListener('click', e => barClick(ctx, e));
    v.mrow.addEventListener('click', e => demoClick(ctx, e)); v.dm.addEventListener('click', e => demoClick(ctx, e)); v.dm.tabIndex = -1; root.addEventListener('keydown', e => tryType(ctx, e));
    v.gear.addEventListener('click', e => { const b = e.target.closest && e.target.closest('button'); if (!b) return; if (b.dataset.cc) return headClick(ctx, e); barClick(ctx, e); });
    v.gear.addEventListener('pointerdown', e => { const b = e.target.closest && e.target.closest('[data-cd]'); if (b && !b.disabled && !e.button) hold(ctx, b, e); });
    v.gear.addEventListener('keydown', e => { if (e.key === 'Escape') { e.stopPropagation(); gear(ctx, false); } });
    // a press on the picture while the steps play pauses them (the class takes over)
    v.box.addEventListener('pointerdown', () => { if (ctx.stp && ctx.stp.play) { pauseLoop(ctx); paintBar(ctx); } }, true);
    inkBar(ctx); pen(ctx);
    // a magic pen over the tool: magic.js colours the part (partAt / setColour), so the tool's own gestures stand aside
    root.addEventListener('pointerdown', e => { if (wandOn() && v.box.contains(e.target)) e.stopPropagation(); }, true);
    v.box.addEventListener('keydown', e => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      const el = document.activeElement; if (!el || !v.box.contains(el)) return;
      e.preventDefault(); def.tap(ctx, el, rectAt(el));
    });
    if (def.mount) def.mount(ctx);
    replan(ctx);
    ctx.draw();
    ctx.pk = pkey; LIVE.add(ctx); syncPlayerPen();
    // a tool with a Show me demo opens on the problem, loaded (Tim 11 Dec: easy, 1 to 3 steps to use)
    if (!ctx.loaded && def.demo && opts.problem == null && !opts.store) { try { ctx._canLoad = null; if (canLoad(ctx)) loadThis(ctx); } catch (e) { /* nothing to load */ } }
    window.AwsajTK.last = ctx;
    // no first-time tips pop up by themselves (Tim, 6 Dec: nothing about tools pops up unasked); the ? help shows them on a tap
    return ctx;
  }
  /* a new problem (Tim, 29 Nov): every open tool starts again for it: blank, or with the new problem's numbers when the
     "Open tools with this problem's numbers" setting is on. The last problem's work is kept, and comes back with that problem. */
  let lastPk = null;
  function closeAllTools() {
    document.querySelectorAll('body .panel').forEach(p => {
      if (!(p._tk || p.classList.contains('wyp') || p.dataset.tool || p.classList.contains('wy'))) return;
      try { if (p._tk) closeWin(p, false); else p.remove(); } catch (e) { p.remove(); }
    });
    closePops();
  }
  function problemChanged() {
    const pk = probKey();
    // where the class is: the problem, else (a slide with several problems and none picked) the slide or sheet page
    let at = pk;
    if (pk === 'none') { try { const N = window.AwsajPlayer.nav; at = 'none:' + N.mode() + ':' + (N.mode() === 'sheet' && N.sheetQ && N.sheetQ() ? N.sheetQ().q : N.cur()); } catch (e) { at = 'none'; } }
    // only when the teacher moves on: not on the page's first problem (a reload keeps the tabs and the tab that was open)
    const moved = lastPk != null && lastPk !== at; lastPk = at;
    // a new problem closes EVERY open tool (Tim 14 Dec: "a rule to automatically close all tools when a new problem is
    // got to"): the class starts the new problem clean; each tool's work for the last problem is saved and comes back with it
    if (moved) { closeAllTools(); return; }
    if (pk === 'none') return;
    LIVE.forEach(ctx => {
      if (!ctx.root.isConnected || ctx.opts.problem != null || ctx.opts.store || ctx.pk === pk) return;
      try {
        stopLoop(ctx); ctx.stp = null; clearTimeout(ctx._saveT); persist(ctx, true);
        let cfg = { k: ctx.key }, steps = null;
        if (loadProblem()) { const r = resolve(ctx.key); if (r) { cfg = fitProb(ctx.def, ctx.key, r.cfg); steps = r.steps; } }
        ctx.loaded = real(cfg) ? cfg : null; ctx.ldSteps = steps; ctx.offer = null; ctx._canLoad = null;
        const def = ctx.def, store = K_STATE + lessonId() + ':' + pk + ':' + def.key + ':' + hash(cfg);
        const s0 = def.init(cfg, ctx) || {}; s0.rev = s0.rev || {}; s0.all = !!s0.all; s0.col = s0.col || (def.col0 ? def.col0(s0) : {}); s0.ink = [];
        ctx.cfg = cfg; ctx.store = store; ctx.pk = pk; ctx.hist = []; ctx.sel = null;
        restore(ctx, JSON.parse(snap(s0))); ctx.s.ink = []; ctx.start = snap(ctx.s);
        if (!ctx.loaded) { const ld = LS.get(store + ':ld', null); if (ld && ld.cfg) { try { const s1 = def.init(norm(ld.cfg), ctx) || {}; fresh(ctx, s1); restore(ctx, JSON.parse(snap(s1))); ctx.s.ink = []; ctx.start = snap(ctx.s); ctx.loaded = norm(ld.cfg); ctx.ldSteps = ld.steps || null; } catch (e) { /* an old set-up */ } } }
        const saved = LS.get(store, null);
        if (saved && saved.v === 1 && saved.s && typeof saved.s === 'object') { restore(ctx, saved.s); ctx.s.ink = Array.isArray(saved.s.ink) ? saved.s.ink : []; }
        else if (def.load) def.load(ctx);
        closePops(); replan(ctx); ctx.draw();
      } catch (e) { }
    });
  }
  function restore(ctx, o) { const s = ctx.s; Object.keys(s).forEach(x => delete s[x]); Object.assign(s, o); s.rev = s.rev || {}; s.col = s.col || {}; s.ink = s.ink || []; if (ctx.def.fix) ctx.def.fix(ctx); }
  let saveT = 0;
  function persist(ctx, now) {
    // while the steps play, the state under them is what is kept (the steps are a replay, not the class's work)
    const go = () => LS.set(ctx.store, { v: 1, at: Date.now(), s: ctx.stp ? Object.assign(JSON.parse(ctx.stp.base), { ink: (ctx._inkBy && ctx._inkBy.try) || [] }) : JSON.parse(JSON.stringify(ctx.s)) });
    if (now) return go();
    clearTimeout(ctx._saveT); ctx._saveT = setTimeout(go, 150); void saveT;
  }
  function savePref(ctx) { const p = LS.get(K_PREF + ctx.def.key, {}) || {}; Object.assign(p, { zoom: ctx.z, inktool: ctx.ink.tool, inkc: ctx.ink.c }); LS.set(K_PREF + ctx.def.key, p); }
  // the smallest drawing text students read: 14 px on a small laptop, 16 px, 18 px from 1300 px wide; times A− / A+
  // the HTML heading band over the picture (column − + steppers): a tool may drop it (ctx.headH = 0) when it has nothing there
  const HH = ctx => ctx.headH != null ? ctx.headH : (ctx.def.headH || 0);
  function txtPx(ctx) { const W0 = window.innerWidth || 1366; return (W0 >= 1300 ? 18 : W0 >= 1100 ? 16 : 14) * (ctx.z || 1); }
  function fit(ctx) {
    const { v, def } = ctx, headH = HH(ctx);
    let aw = v.host.clientWidth, ah = v.host.clientHeight - headH;
    // narrow / compact / slim in A+ units: a room that grew with A+ keeps the header's layout (it does not wrap to more rows)
    // (its fixed margins grow the room a little more than z: 20 px of slack)
    const zr = Math.max(1, ctx.z || 1), rw = ctx.root.clientWidth / zr; ctx.root.classList.toggle('narrow', rw > 0 && rw < (zr > 1 ? 620 : 600)); ctx.root.classList.toggle('dmstack', rw > 0 && rw < 860); ctx.root.classList.toggle('compact', rw > 0 && rw < 1700);
    ctx.root.classList.toggle('slim', rw > 0 && rw < 760); ctx.root.classList.toggle('wy-thin', rw > 0 && rw < 480);
    // a tall picture (long division, times a 2-digit number): in a side panel its step card stands beside it, so it keeps the room's height
    // a short window (a tablet, a small laptop: the panel is under 500 px high): smaller words and buttons, or the step card beside the
    // picture when the panel is wide, so the picture keeps its room and never lies over the words (23 Dec)
    const all = !!ctx.allOn && ctx.mode === 'show' && !ctx.tr && !!ctx.dplan; ctx.root.classList.toggle('wy-all', all);
    const rh = ctx.root.clientHeight / zr, low = (ctx.mode === 'show' || !!ctx.tr) && !!ctx.dplan && !all && rw > 0 && rw < 860 && rh > 0 && rh < 500; ctx.root.classList.toggle('wy-low', low);
    ctx.root.classList.toggle('wy-dmside', !all && !!(def.dmBeside && (ctx.mode === 'show' || ctx.tr) && ctx.dplan && rw >= 600 && rw < 860 && def.dmBeside(ctx)) || low && !ctx.tr && rw >= 540 && rh < 440);
    eqFit(ctx); wordsFit(ctx); allFit(ctx, all);
    if (v.mrow.classList.contains('wy-eqrow')) { aw = v.host.clientWidth; ah = v.host.clientHeight - headH; }      // the equation took a row of its own
    if (!v.say.hidden || ctx.root.classList.contains('wy-sayon')) sayPlace(ctx);
    if (aw <= 0) return;
    if (ctx.v.bar.clientWidth !== ctx._bw) { ctx._bw = ctx.v.bar.clientWidth; barRow(ctx); }
    if (side(ctx, aw, ah)) return;          // the header moved beside (or back over) the picture: fit runs again for the new room
    // a tool laid out for its room (def.fluid): drawn again when the room's width changes (never for a height change)
    if (def.fluid && ctx._rw != null && (Math.abs(aw - ctx._rw) > 1 || (def.fluid === 'both' && Math.abs(ah - ctx._rh) > 8)) && !ctx._rq) {
      ctx._rq = requestAnimationFrame(() => { ctx._rq = 0; if (!LIVE.has(ctx) || !ctx.root.isConnected) return; animAgain(ctx); ctx.draw(); });
    }
    let w = Math.max(10, Math.min(aw, Math.max(40, ah) * ctx.W / ctx.H));
    // A+ grows the picture by growing its room (tool audit A8): the window, tab, band or split is z times bigger
    // (aplus.js, winChrome), and the picture always fits its room, so A+ never makes it scroll
    // readable: the picture is at least wide enough for its smallest text to show at txtPx (up to the room's width)
    const wMin = ctx.minFs > 0 ? Math.min(aw, ctx.W * txtPx(ctx) / ctx.minFs) : 0;
    // a little under (up to 15%) still fits the room: text a touch smaller beats a scrolling picture. With A+ on, the
    // picture always keeps to its room (no scroll at A+ x2, tool audit item 18): its room grew instead
    if (w < wMin * (def.fitAt || 0.85) && (ctx.z || 1) <= 1 && !low && !all) w = wMin;
    const want = Math.ceil((wMin ? Math.min(aw, wMin * 1.2) : Math.min(aw, w)) * ctx.H / ctx.W + headH);
    v.pic.style.width = Math.floor(w) + 'px'; v.pic.style.height = Math.floor(w * ctx.H / ctx.W + headH) + 'px';
    ctx.root.classList.toggle('wy-tall', w * ctx.H / ctx.W > ah + 2);
    ctx.wantPic = want;
    // All steps under the picture: the lowest labels of some pictures hang under it (0 and 1 on the fraction lines), so the list starts lower
    if (all && !ctx.root.classList.contains('wy-allside')) {
      const end = v.pic.getBoundingClientRect().bottom, low2 = [...v.pic.querySelectorAll('svg text')].reduce((a, t) => Math.max(a, t.getBoundingClientRect().bottom), 0), hang = Math.round(clamp(low2 - end - 12, 0, 40));
      if (Math.abs(hang - (ctx._hang || 0)) > 3) { ctx._hang = hang; v.host.style.marginBottom = hang ? hang + 'px' : ''; ctx._all = ''; allFit(ctx, true); }
    } else if (ctx._hang && !all) { ctx._hang = 0; v.host.style.marginBottom = ''; }
    // the A+ band hears it: it takes the height its tool needs to be read without scrolling
    const p = ctx.win || ctx.root, wh = wantH(ctx);
    if (p && p.isConnected && (ctx._wh == null || Math.abs(wh - ctx._wh) > 4)) { ctx._wh = wh; p.dispatchEvent(new CustomEvent('wy-want', { bubbles: true })); }
  }
  /* A+ (or a Guide-panel tab) on a picture held by its room's height (a tab or split as tall as the screen): the bigger header would take the
     height the picture needs, while the wider room leaves space at the side. The header then stands in a column beside the
     picture whenever that draws the picture at least 8% bigger (tool audit A8). Never at normal size, never for a tool
     laid out for its room (def.fluid). Returns true when it switched (the ResizeObserver fits again). */
  function side(ctx, aw, ah) {
    // Tim, 4 Dec (base-ten layout C): in a Guide-panel tab the column is used at normal size too, whenever it draws the
    // picture bigger; elsewhere (a window, a band) only with A+
    const r = ctx.root, on = r.classList.contains('wy-side'), z = ctx.z || 1, tab = !!(r.closest && r.closest('.appane-tool')) || !!(ctx.def.blocksMode && ctx.def.blocksMode.on(ctx));      // Move blocks: beside the mat in the larger window too
    // def.ctrlAt (Tim, 4 Dec: best fit by model type): 'side' = a tall model (rods, an upright line): in a tab the controls
    // always go beside it; 'under' = a wide model (a number line, bar model, strips): the controls always go under it;
    // none = a grid or array (square fit): beside whenever that draws it bigger
    const L = typeof ctx.def.ctrlAt === 'function' ? ctx.def.ctrlAt(ctx) : ctx.def.ctrlAt,   // or by problem type: a function of ctx
    tall = L === 'side' && tab;
    if ((z <= 1 && !tab) || (ctx.def.fluid && !tall) || ctx.def.noSide || r.classList.contains('wy-dmon') || L === 'under' || (!tall && !(ctx.W > 0 && ctx.H > 0))) { if (on) { r.classList.remove('wy-side'); return true; } return false; }
    const wide = !!(ctx.def.blocksMode && ctx.def.blocksMode.on(ctx)) && r.clientWidth > 1000, sw = wide ? Math.round(360 * Math.max(1, z)) : Math.round((tab ? 260 : 220) * z);      // the column beside the picture (its bar: two or three rows of big buttons)
    // a slim tab: a column would leave the picture less room than the controls, and the picture ran over the buttons (22 Dec)
    if (tab && r.clientWidth && r.clientWidth < 520) { if (on) { r.classList.remove('wy-side'); return true; } return false; }
    // the controls must fit their column without scrolling (a short band): else they stay under the picture at this size
    if (on && wide) r.style.setProperty('--wy-sw', sw + 'px');
    if (on) barRow(ctx);                 // the bar in the column takes its short words first, then the column is measured
    // (the switch row is in the column too when it shows: Try it of a tool with Show me, or the sister tool's button)
    const row = v0(ctx.v.mrow) ? ctx.v.mrow.offsetHeight : 0;
    // A+: words a little smaller in the column before the column is given up (under the picture they took its height)
    const bad = () => ctrlH(ctx) + row > r.clientHeight + 1 || cutBtn(ctx);
    const lay = () => { barRow(ctx); stackRow(ctx); };
    const smaller = () => { if (!(z > 1 && bad())) return; let q = z - 0.05; for (; q > 0.95; q -= 0.05) { ctx._colZ = [z, q.toFixed(2)]; lay(); if (!bad()) break; } if (q <= 0.95) { ctx._colZ = null; lay(); } };
    if (on) smaller();
    // still too full: a tall picture gives the column some of its own width, before the controls go under it
    if (on && tall && !wide && bad()) { const most = Math.min(sw + 100, r.clientWidth * 0.5), set = w => { r.style.setProperty('--wy-sw', w + 'px'); lay(); }; for (let w = sw + 20; w <= most && bad(); w += 20) { set(w); smaller(); } if (bad()) set(sw); }
    if (on && (bad() || (!wide /* the old picture is still there while the window grows */ && r.parentElement && r.parentElement.scrollHeight > r.parentElement.clientHeight + 2))) {
      ctx._sideNo = z + ':' + nCtl(ctx) + (wide ? 'w' + Math.round(r.clientHeight / 20) : ''); r.classList.remove('wy-side'); return true;
    }
    if (!on && ctx._sideNo === z + ':' + nCtl(ctx) + (wide ? 'w' + Math.round(r.clientHeight / 20) : '')) return false;   // tried at this size with these controls: they did not fit
    // (the switch row goes in the column with the controls: left out of this height, the Scale and the Calendar went back
    // and forth between the two layouts at every frame, 23 Dec)
    if (!on) ctx._topH = ctrlH(ctx) + row;
    const topH = ctx._topH || 0;
    const top = on ? [aw + sw, ah - topH] : [aw, ah], sid = on ? [aw, ah] : [aw - sw, ah + topH];
    const wOf = q => (q[0] > 0 && q[1] > 0 ? Math.min(q[0], q[1] * ctx.W / ctx.H) : 0);
    const want = tall || wOf(sid) > wOf(top) * (on ? 1.0 : 1.08);
    if (want === on) return false;
    r.style.setProperty('--wy-sw', sw + 'px'); r.classList.toggle('wy-side', want);
    return true;
  }
  // which controls show (textContent, not innerText: the "=" between the readings is hidden in the column, so innerText
  // changed with the layout and a tool whose controls did not fit the column went back and forth for ever, 21 Dec)
  const v0 = el => !!el && !el.hidden;
  // a button of the bottom bar whose words are cut in the column (Show answer, Clear, Again on one short row)
  const cutBtn = ctx => [...ctx.v.bar.querySelectorAll('button')].some(b => b.offsetWidth && b.scrollWidth > b.clientWidth + 2);
  const nCtl = ctx => ctx.v.vals.textContent.length + '.' + ctx.v.vals.querySelectorAll('button').length;
  // the height of everything under the picture: the step words, the note, the readings and buttons, the bottom bar
  const ctrlH = ctx => (ctx.root.classList.contains('wy-sayon') ? ['note', 'bar'] : ['say', 'note', 'bar']).reduce((a, k) => a + (ctx.v[k].offsetHeight || 0), ctx.v.vals.parentNode.offsetHeight || 0);
  // the height (px) the tool would like for its picture at a readable size: its chrome + the picture
  function wantH(ctx) {
    const { v } = ctx; if (!ctx.root.isConnected) return 0;
    const pic = ctx.wantPic != null ? ctx.wantPic : v.pic.offsetHeight;
    const ph = ctx.win ? ((ctx.win.querySelector('.ph') || {}).offsetHeight || 0) : 0;
    return Math.ceil(ph + ctx.root.offsetHeight - v.host.clientHeight + pic + 4);
  }
  ctxSize.fit = fit;
  function ctxSize(ctx, W, H) { if (ctx.W !== W || ctx.H !== H) { ctx.W = W; ctx.H = H; } fit(ctx); }
  function toast(host, msg) {
    host.querySelectorAll('.wy-toast').forEach(t => t.remove());
    const t = document.createElement('div'); t.className = 'wy-toast'; t.setAttribute('role', 'status'); t.textContent = msg;
    // in a window: the message sits in the title bar, beside the title, so it never covers the picture (tool audit fault 3)
    const win = host.closest && host.closest('.wyp'), ph = win && win.querySelector('.ph');
    if (ph) { ph.querySelectorAll('.wy-toast').forEach(x => x.remove()); t.classList.add('wy-toast-ph'); ph.appendChild(t); setTimeout(() => t.remove(), 2600); return; }
    host.appendChild(t);
    // over the picture, never over the tool's bottom bar (Start again, Show answer) or its own buttons
    const bar = host.querySelector(':scope > .wy-bar'), top = host.querySelector(':scope > .wy-top');
    const say = host.querySelector(':scope > .wy-say:not([hidden])');
    if (bar && !host.classList.contains('wy-side')) t.style.bottom = (bar.offsetHeight + (top ? top.offsetHeight : 0) + (say ? say.offsetHeight : 0) + 12) + 'px';
    setTimeout(() => t.remove(), 1900);
  }

  /* ---------------- the readings and the tool's own controls (under the picture)
     def.read(ctx) -> readings [{ k, label, val, html, big, small }]: a "?" until shown (tap it to show it).
     def.controls(ctx) -> the tool's big buttons, always visible (no pop-up menus, no keypad; TOOLS_PLAN decisions 2, 8):
       { t: 'step', k, label, val, html, min, max, inc(), dec() }   a − / + stepper (hold a button to go faster)
       { t: 'seg', k, label, val, opts: [[value, text], ...], pick(v) } a row of big choice buttons, one pressed
       { t: 'btn', k, label, ic, on, dis, why, run() }                 one big button (on: pressed)
     Each change is one move (Undo). Tools not converted yet keep def.extras / def.edit / def.settings here. */
  function header(ctx) {
    const { def, v } = ctx, items = def.read ? def.read(ctx) : [];
    v.vals.innerHTML = '<div class="wy-fields">' + items.map((it, i) => {
      const on = ctx.shown(it.k), ed = def.edit && def.edit[it.k];
      return (it.big && i ? '<span class="wy-eq">=</span>' : '') + `<label class="wy-f${it.big ? ' big' : ''}${it.small ? ' small' : ''}"><span>${esc(it.label)}</span>` +
        `<button type="button" data-k="${esc(it.k)}" class="${on ? 'on' : 'q'}" aria-label="${esc(it.label)}${on ? ': ' + esc(it.val) + (ed ? ', tap to change' : '') : ', hidden, tap to show'}">${on ? (it.html || esc(it.val)) : '?'}</button></label>`;
    }).join('') + '</div><div class="wy-right">' + (def.controls ? ctlHTML(ctx) : def.extras ? def.extras(ctx) : '') + '</div>';
    v.note.innerHTML = def.note ? def.note(ctx) || '' : '';
    stackRow(ctx);
  }
  // the readings and the tool's buttons in as few rows as they can take: when they wrap, each stepper's label goes over
  // it (narrower), kept only when that saves a row
  // the size of the words of the bar and the readings: the tool's own (A+), or a smaller one kept for the column beside the picture
  function colZ(ctx, el) {
    const c = ctx._colZ; if (c && c[0] === ctx.z && ctx.root.classList.contains('wy-side')) el.style.setProperty('--z', c[1]); else el.style.removeProperty('--z');
  }
  function stackRow(ctx) {
    const V = ctx.v.vals; if (!V.isConnected || !V.clientWidth) return;
    const rows = () => new Set([...V.querySelectorAll('.wy-fields > *, .wy-right > *')].filter(e => e.offsetParent).map(e => Math.round(e.offsetTop / 12))).size;
    colZ(ctx, V); V.classList.remove('wy-stack'); const r1 = rows(); if (r1 < 2) return;
    V.classList.add('wy-stack'); if (rows() >= r1) V.classList.remove('wy-stack'); else return;
    // A+: as the bar below, these words stop growing where they would take one more row off the picture
    if (ctx.root.classList.contains('wy-side')) return;
    for (let z = Math.min(ctx.z, 1.45) - 0.05; z > 0.95; z -= 0.05) { V.style.setProperty('--z', z.toFixed(2)); if (rows() < r1) return; }
    colZ(ctx, V);
  }
  const ctlList = ctx => { try { return (ctx.def.controls(ctx) || []).filter(Boolean); } catch (e) { return []; } };
  // the tool's own Clear (Tim, 4 Dec: "every tool needs a clear button", on the bottom bar, never behind the gear): a
  // button marked clear: true, or one that wipes everything the class added (Clear, Empty, Rub out, Take away every ...)
  const CLR_K = ['clear', 'clr', 'empty', 'rub', 'pins'], CLR_NOT = /\b(this|part)\b/i;
  const clearCtl = ctx => ctlList(ctx).find(c => c.t === 'btn' && (c.clear || (CLR_K.includes(c.k) && !CLR_NOT.test(c.label || ''))));
  function ctlHTML(ctx, inGear) {
    const clr = clearCtl(ctx);
    return ctlList(ctx).filter(c => !!c.opt === !!inGear && c !== clr).map(c => {
      const k = esc(c.k), lab = esc(c.label || '');
      if (c.t === 'step') {
        const lo = c.min != null && +c.val <= c.min, hi = c.max != null && +c.val >= c.max;
        return `<div class="wy-c wy-cs" data-ck="${k}"><span class="wy-cl">${lab}</span><span class="wy-sg">` +
          `<button type="button" class="wy-sb" data-cc="${k}" data-cd="-1" aria-label="${lab}: less"${lo || c.dis ? ' disabled' : ''}>${icon('minus')}</button>` +
          `<output class="wy-cv" aria-label="${lab}">${c.html || esc(c.val)}</output>` +
          `<button type="button" class="wy-sb" data-cc="${k}" data-cd="1" aria-label="${lab}: more"${hi || c.dis ? ' disabled' : ''}>${icon('plus')}</button></span></div>`;
      }
      if (c.t === 'seg') return `<div class="wy-c" data-ck="${k}">${lab ? `<span class="wy-cl">${lab}</span>` : ''}<span class="wy-seg" role="group" aria-label="${lab}">` +
        c.opts.map(([ov, ot]) => `<button type="button" data-cc="${k}" data-cv="${esc(ov)}" aria-pressed="${String(ov) === String(c.val)}">${ot}</button>`).join('') + '</span></div>';
      return `<button type="button" class="wy-tb wy-cb${c.pri ? ' pri' : ''}" data-cc="${k}" data-cb="1"${c.on != null ? ` aria-pressed="${!!c.on}"` : ''}${c.dis ? ' aria-disabled="true"' : ''} aria-label="${lab}">${c.ic ? icon(c.ic) : ''}<span>${c.html || lab}</span></button>`;
    }).join('');
  }
  // hold a − / + button: once at once, then faster and faster until it is let go (TOOLS_PLAN decision 8)
  function hold(ctx, b, e) {
    e.preventDefault();
    const id = b.dataset.cc, d = +b.dataset.cd;
    const one = () => { const c = ctlList(ctx).find(x => x.k === id); if (!c || c.dis) return false;
      if (d > 0 ? (c.max != null && +c.val >= c.max) : (c.min != null && +c.val <= c.min)) return false;
      const r = (d > 0 ? c.inc : c.dec)(); ctx.draw(); return r !== false; };
    leaveSteps(ctx); ctx.save();
    if (!one()) { ctx.hist.pop(); ctx.draw(); return; }
    let n = 0;
    const stop = () => { clearTimeout(ctx._hold); window.removeEventListener('pointerup', stop, true); window.removeEventListener('pointercancel', stop, true); };
    const tick = () => { n++; if (!one()) return stop(); ctx._hold = setTimeout(tick, n < 4 ? 260 : n < 12 ? 130 : 60); };
    clearTimeout(ctx._hold); ctx._hold = setTimeout(tick, 480);
    window.addEventListener('pointerup', stop, true); window.addEventListener('pointercancel', stop, true);
  }
  function headClick(ctx, e) {
    const { s, def } = ctx, b = e.target.closest('button'); if (!b) return;
    if (b.dataset.cc) {
      const c = ctlList(ctx).find(x => x.k === b.dataset.cc); if (!c) return;
      if (b.dataset.cd) { if (e.detail === 0) { leaveSteps(ctx); ctx.act(() => (+b.dataset.cd > 0 ? c.inc : c.dec)()); } return; }   // a key press (a pointer press is hold())
      if (b.dataset.cv != null) { const o = c.opts.find(x => String(x[0]) === b.dataset.cv); if (!o || String(o[0]) === String(c.val)) return; return ctx.act(() => c.pick(o[0])); }
      if (c.dis) return ctx.toast(c.why || 'Not now');
      return c.noUndo ? (c.run(), ctx.draw()) : ctx.act(() => c.run());
    }
    const t = b.dataset.t;
    if (t) return barAct(ctx, t);
    const kk = b.dataset.k, f = b.dataset.f;
    if (kk && !ctx.shown(kk)) { s.rev[kk] = true; return ctx.draw(); }
    const ed = kk ? def.edit && def.edit[kk] : f ? def.settings && def.settings[f] : null;
    if (ed) return askValue(ctx, b, ed(ctx));
    if (kk) { s.all = false; s.rev[kk] = false; return ctx.draw(); }
    if (def.headClick) def.headClick(ctx, b);
  }

  /* ---------------- the bottom bar: the same buttons on every tool, in the same place, big enough for a child at the board */
  const hasAnswer = ctx => !!(ctx.s.all || ctx._hid || ctx.stp || (ctx.def.hasAnswer ? ctx.def.hasAnswer(ctx) : ctx.def.answer));
  // Tim, 4 Dec (after the times chart): few buttons at once. Always in the bar: Load this problem, Show answer, Show steps,
  // Start again (and Pause / Play while the steps play), Feedback (always visible, Tim 4 Dec) and ONE big gear. Behind the
  // gear, in one large panel over the tool (never a small drop-down): the tool's options (opt: true), Undo, pen, A− / A+, help.
  function paintBar(ctx) {
    const { s, v } = ctx, all = !!s.all, ans = hasAnswer(ctx), st = ctx.stp, n = st ? st.list.length : 0;
    const can = canLoad(ctx), playing = !!(st && st.play), dmo = !!ctx.dplan;
    // a tool with Show me plans, a problem loaded, and no plan for it: its general steps and its own readout may not fit
    // this problem (design review, 12 Dec: "240 ÷ 60 = 4", "Squares 54" on a parallelogram), so no Show steps / Show answer
    const nod = !!(ctx.def.demo && ctx.loaded && !ctx.dplan);
    v.bar.innerHTML = '<div class="wy-bl">' +
      (BB('load', 'download', 'Load this problem', { cls: 'wy-load' + (ctx.loaded ? ' done' : ''), adis: !can, ws: 'Load', hid: dmo,
        title: can ? (ctx.loaded ? 'Load this problem again: its numbers, the answer hidden' : 'Load this problem: its numbers, the answer hidden') : 'This problem has nothing to load in this tool' })) +
      `<button type="button" class="wy-eye" data-t="eye"${ans && !nod ? '' : ' hidden'} aria-pressed="${all}" title="${all ? 'Hide answer' : 'Show answer'}" aria-label="${all ? 'Hide answer' : 'Show answer'}">${icon(all ? 'eyeoff' : 'eye')}<span class="wl">${all ? 'Hide answer' : 'Show answer'}</span><span class="ws">${all ? 'Hide' : 'Answer'}</span></button>` +
      // two step buttons (Tim, 12 Dec: "Next Step, Play Steps"): one step a tap, or the steps playing by themselves
      (BB('steps', 'fwd', 'Next step', { cls: 'wy-steps', hid: !ans || dmo || nod, title: 'Show the next step of how the answer is found', ws: 'Next step' }) +
      BB('play', playing ? 'pause' : 'play', playing ? 'Pause' : 'Play steps', { cls: 'wy-play', hid: !ans || dmo || nod || RM(), pr: playing, title: playing ? 'Pause the steps' : 'Play the steps one after another', ws: playing ? 'Pause' : 'Play steps' })) +
      // Clear: the tool's own clear and the drawing; a tool with no clear of its own has one button, Clear = Start again
      (clearCtl(ctx) ? BB('clear', 'eraser', 'Clear', { title: 'Clear: ' + (clearCtl(ctx).label || 'clear').replace(/^Clear:?\s*/i, '').toLowerCase() + ', and the drawing', ws: 'Clear' }) +
        BB('reset', 'reset', 'Start again', { title: ctx.loaded ? 'Start again: back to the problem as loaded' : 'Start again: back to how it opened', ws: 'Again' })
        : BB('reset', 'eraser', 'Clear', { title: ctx.loaded ? 'Clear: back to the problem as loaded, the drawing wiped' : 'Clear: back to how it opened, the drawing wiped', ws: 'Clear' })) +
      (window.AwsajAplus && bestList().length > 1 ? BB('nexttool', 'next', 'Next tool', { title: 'Next tool: the next best tool for this problem, loaded', ws: 'Next tool' }) : '') +
      '</div>' + `<button type="button" class="wy-b wyfb" data-t="fb" title="Feedback on this tool: tell us what is wrong or what you need" aria-label="Feedback on this tool">${FBPILL()}</button>` +
      BB('gear', 'settings', 'More', { cls: 'wy-gearb', pr: !!ctx.gearOn, title: 'More buttons: options, Undo, pen, bigger writing, help' });
    // the words of the step on show, big, under the picture
    const say = st && st.i > 0 ? st.list[st.i - 1].say : st && st.looped && st.i === 0 ? 'The problem' : '';
    v.say.hidden = !say || ctx.mode === 'show' || !!ctx.tr;
    const sayH = st && st.i > 0 && st.list[st.i - 1].html ? say : fracText(say);     // html: the tool's own trusted markup (FJ)
    v.say.innerHTML = say ? `<span class="wy-sn">${st.i ? `Step ${st.i} of ${n}` : 'Start'}</span><span class="wy-st">${sayH}</span>` : '';
    sayPlace(ctx);
    if (ctx.gearOn) paintGear(ctx);
    barRow(ctx);
  }
  /* the step words beside the picture, not under it (tool audit fault 4, 11 Dec): under the picture they took its height and
     the model shrank to a thumbnail. Whenever that draws the picture bigger, the words stand in a card on the right of the
     picture, like the Show me step card; a slim room, the A+ / tab column layout (wy-side) and Show me keep their own place. */
  function sayPlace(ctx) {
    const { v, root } = ctx, main = root.querySelector(':scope > .wy-main');
    let side = !v.say.hidden && main && !root.classList.contains('wy-hasdm') && !root.classList.contains('wy-side') && !root.classList.contains('slim');
    if (side) {
      // beside only when that draws the picture at least as big as under it (a tall picture: beside; a wide strip: under)
      const on = root.classList.contains('wy-sayon'), z = ctx.z || 1, M = main.clientWidth - 32;
      const Hm = main.clientHeight + (on ? Math.max(64, v.say.scrollHeight ? 70 : 64) : 0) - HH(ctx) - 20;
      const sayH = on ? 70 : (v.say.offsetHeight || 70), cardW = Math.min(330 * z, M * 0.38) + 16;
      const wOf = (w, h) => (w > 0 && h > 0 ? Math.min(w, h * ctx.W / ctx.H) : 0);
      side = ctx.W > 0 && ctx.H > 0 && wOf(M - cardW, Hm) >= wOf(M, Hm - (on ? 70 : sayH)) * (on ? 0.97 : 1.03);
    }
    if (side && v.say.parentNode !== main) main.appendChild(v.say);
    else if (!side && v.say.parentNode !== root) root.insertBefore(v.say, v.note);
    root.classList.toggle('wy-sayon', !!side);
  }
  // the bar keeps to one row: long words, else short words, else no icons on the left, else Feedback as its icon only,
  // else (a narrow tab) two rows
  function barRow(ctx) {
    const bar = ctx.v.bar; if (!bar.isConnected || !bar.clientWidth) return;
    const one = () => { const bs = [...bar.querySelectorAll('.wy-b, .wy-eye')].filter(b => b.offsetParent); if (!bs.length) return true;
      const t = Math.min(...bs.map(b => b.offsetTop)); return bs.every(b => b.offsetTop - t < 8); };
    colZ(ctx, bar); bar.classList.remove('wy-short', 'wy-short2', 'wy-short3', 'wy-short3b', 'wy-short3c', 'wy-short4'); if (one()) return;
    bar.classList.add('wy-short'); if (one()) return;
    bar.classList.add('wy-short2'); if (one()) return;
    bar.classList.add('wy-short3b'); if (one()) return;      // the left buttons' icons give their room back first (the word Feedback stays)
    bar.classList.add('wy-short3'); if (one()) return;
    bar.classList.add('wy-short3c'); if (one()) return;
    // A+: the bar's own words stop growing where they would take a second row, for that row comes off the picture (it got smaller with A+)
    for (let z = Math.min(ctx.z, 1.2) - 0.05; z > 0.95; z -= 0.05) { bar.style.setProperty('--z', z.toFixed(2)); if (one()) return; }
    colZ(ctx, bar); bar.classList.remove('wy-short3c');      // a few px short: smaller gaps before a second row
    bar.classList.add('wy-short4');
  }
  const BB = (t, ic, w, o = {}) => `<button type="button" class="wy-b${o.cls ? ' ' + o.cls : ''}" data-t="${t}" title="${esc(o.title || w)}" aria-label="${esc(o.title || w)}"` +
    `${o.dis ? ' disabled' : ''}${o.adis ? ' aria-disabled="true"' : ''}${o.hid ? ' hidden' : ''}${o.pr != null ? ` aria-pressed="${o.pr}"` : ''}>${icon(ic)}<span class="wl">${w}</span>${o.ws ? `<span class="ws">${o.ws}</span>` : ''}</button>`;
  // the gear's panel: over the tool, big buttons in labeled groups, a big Close; a tap outside it closes it
  function paintGear(ctx) {
    const g = ctx.v.gear, opts = ctx.def.controls ? ctlHTML(ctx, true) : '';
    g.innerHTML = `<div class="wy-gp" role="dialog" aria-label="More buttons"><div class="wy-gh"><b>More</b>` +
      `<button type="button" class="wy-b wy-gx" data-t="gear" aria-label="Close" title="Close">${icon('close')}<span class="wl">Close</span></button></div>` +
      `<div class="wy-gg"><div class="wy-gt">Buttons</div><div class="wy-gr">` +
      BB('undo', 'undo', 'Undo', { dis: !ctx.hist.length && !ctx.stp, title: 'Undo the last move' }) +
      BB('ink', 'pencil', ctx.ink.on ? 'Stop drawing' : 'Draw (pen)', { cls: 'wyink', pr: !!ctx.ink.on, title: 'Draw on this tool' }) +
      `<button type="button" class="wy-b wyzo" data-t="zo" title="Smaller writing" aria-label="Smaller writing"><span class="wl">A−</span><span class="wy-gs">Smaller</span></button>` +
      `<button type="button" class="wy-b wyzi" data-t="zi" title="Bigger writing" aria-label="Bigger writing"><span class="wl">A+</span><span class="wy-gs">Bigger</span></button>` +
      BB('help', 'help', 'Help', { cls: 'wyhelp', title: 'How to use this tool' }) +
      (ctx.dplan && !RM() ? BB('playwait', 'play', `Play steps: ${playWait()} s to think`, { title: 'How long Play steps waits after a question: 3, 6 or 10 seconds' }) : '') +
      (ctx.dplan && !ctx.dplan.sheetOwn && !ownTry(ctx.def, ctx.dplan) ? BB('free', ctx.free ? 'list-ordered' : 'hand', ctx.free ? 'Try it step by step' : 'Use the tool freely', { pr: !!ctx.free, title: 'Move and change the picture with no steps' }) : '') +
      `</div></div>` + (opts ? `<div class="wy-gg"><div class="wy-gt">This tool</div><div class="wy-gr">${opts}</div></div>` : '') + `</div>`;
  }
  function gear(ctx, on) {
    ctx.gearOn = on == null ? !ctx.gearOn : !!on;
    // the panel covers the whole tool (the bar too: a short band has no room to spare); a tap anywhere outside it closes it
    ctx.v.gear.hidden = !ctx.gearOn; ctx.v.gear.style.bottom = '0px';
    if (ctx.gearOn) { closePops(); paintGear(ctx); const f = ctx.v.gear.querySelector('.wy-gx'); if (f) f.focus({ preventScroll: true }); }
    paintBar(ctx);
  }
  function barClick(ctx, e) { const b = e.target.closest('button[data-t]'); if (b) barAct(ctx, b.dataset.t, b); }
  function barAct(ctx, t, b) {
    const { s, def } = ctx;
    if (t === 'gear') return gear(ctx);
    if (['ink', 'help', 'fb'].includes(t) && ctx.gearOn) gear(ctx, false);
    if (t === 'playwait') { LS.set(K_PREF + 'playwait', WAITS[(WAITS.indexOf(playWait()) + 1) % WAITS.length]); return paintGear(ctx); }
    if (t === 'free') { ctx.free = !ctx.free; gear(ctx, false); return setMode(ctx, 'try'); }
    if (t === 'undo') return ctx.undo();
    if (t === 'reset') { stopLoop(ctx); ctx.stp = null; ctx.reset(); return ctx.toast(ctx.loaded ? 'Back to the problem as loaded' : 'Back to the start'); }
    if (t === 'demo') return setMode(ctx, 'show');
    if (t === 'nexttool') { const L = bestList(), i = L.findIndex(x => defFor(x.k) === def); return void openBest(i < 0 ? 0 : (i + 1) % L.length); }
    if (t === 'clear') {
      const c = clearCtl(ctx); stopLoop(ctx); if (ctx.stp) leaveSteps(ctx, true);
      if (c && !c.dis) ctx.act(() => { const r = c.run(); ctx.s.ink = []; return r === false && !ctx.s.ink.length ? false : undefined; });
      else { ctx.s.ink = []; ctx.draw(); }
      return ctx.toast('Cleared');
    }
    if (t === 'load') return loadThis(ctx, true);
    if (t === 'steps') return nextStep(ctx);
    if (t === 'play') { if (!ctx.stp) { ctx.stp = mkSteps(ctx); } if (ctx.stp.play) pauseLoop(ctx); else startLoop(ctx, true); return paintBar(ctx); }
    if (t === 'eye') {
      // showing or hiding the answer is not a move (tool audit, 29 Nov): Undo stays for the class's own moves
      if (s.all) { leaveSteps(ctx, true); s.all = false; if (s.revBefore) { s.rev = s.revBefore; delete s.revBefore; } if (def.answer) def.answer(ctx, false); return ctx.draw(); }
      if (!ctx.stp) ctx.stp = mkSteps(ctx);
      goStep(ctx, ctx.stp.list.length);
      return startLoop(ctx);
    }
    if (t === 'ink') return setInk(ctx, !ctx.ink.on);
    if (t === 'zo') return ctx.setZoom(ctx.z - 0.15);
    if (t === 'zi') return ctx.setZoom(ctx.z + 0.15);
    if (t === 'help') return help(ctx, 0, 'use', b || helpAnchor(ctx));
    if (t === 'fb') return feedback(ctx, b || ctx.v.bar);
  }

  /* ---------------- "Load this problem" (TOOLS_PLAN decision 4): the WHOLE set-up of the problem on screen, the answer hidden.
     Where the set-up comes from, first found wins:
       1. window.LESSON.best[problem key].tools[] (handoff/tools-audit/BEST_TOOLS_FORMAT.md: gives, answer, tools with
          their config, why, covers, models + align, steps), the entry for this tool;
       2. the ★ chip that opened the tool (opts.offer), then the problem's ★ row, support card and old tools row (setupFor).
     Then prepare(): a value the tool would show that is the problem's answer (and not one of its given numbers) becomes a
     "?" with that answer, so Show answer reveals it (def.hideAnswer, per tool). */
  const real = c => !!c && Object.keys(c).some(x => x !== 'k' && x !== 'label');
  function fresh(ctx, s1) { s1.rev = s1.rev || {}; s1.all = !!s1.all; s1.col = s1.col || (ctx.def.col0 ? ctx.def.col0(s1) : {}); s1.ink = []; return s1; }
  const GP = () => ((window.LESSON || {}).guideProblems) || {};
  /* the problem's best tools (Tim, 4 Dec): a new problem switches an open tool to its FIRST best tool, loaded; Next tool
     cycles through the rest. Only in the A+ player, where tools are Guide-panel tabs. */
  const defFor = k => DEFS[k] || Object.values(DEFS).find(d => (d.aliases || []).includes(k));
  const bestList = () => {
    const A = window.AwsajAplus, rec = probRec();
    let l = rec && Array.isArray(rec.tools) ? rec.tools : [];
    if (!l.length && A && A.bestList) { try { l = A.bestList() || []; } catch (e) { l = []; } }
    return l.filter(t => t && t.k && !t.planned && defFor(t.k));
  };
  // auto: the player opens it for a new problem (marked data-tk-auto, replaced at the next problem); else a click (kept)
  let AUTO = false;
  function openBest(i, auto) {
    const A = window.AwsajAplus, L = bestList(), t = L[i]; if (!A || !A.openTool || !t) return false;
    const d = defFor(t.k), cfg = Object.assign({}, t); ['why', 'covers', 'planned', 'role', 'steps', 'partial', 'swapped'].forEach(x => { if (x !== 'steps' || !cfg.job) delete cfg[x]; });
    AUTO = !!auto;
    try { A.openTool(Object.keys(cfg).length > 1 ? cfg : d.key, { auto: !!auto }); } finally { AUTO = false; }
    setTimeout(() => { const c = [...LIVE].find(x => x.def === d && x.root.isConnected); if (c && !c.loaded) { c._canLoad = null; if (canLoad(c)) loadThis(c); } }, 350);
    return true;
  }
  function probRec() { if (PART) return null; const L = window.LESSON || {}, pk = probKey(); return (L.best && pk && L.best[pk] && typeof L.best[pk] === 'object') ? L.best[pk] : null; }
  // the problem on screen in the lesson (a picked cell, the You Do pop-up, the sheet's problem, else the slide's one problem)
  const slideEl = () => { const was = PART; PART = null; try { return probEl(); } finally { PART = was; } };      // the whole problem on the slide, with its pictures
  function probEl() {
    if (PART) return PART.el;      // one part of a problem with several parts (partsOf)
    if (window.AwsajSheetProblem) return window.AwsajSheetProblem;   // an MW4K sheet (lessons/sheet/steps.js): the picked problem's words and answer
    // an assessment question with help on (lessons/paper/paper.js): the problem as its lesson shows it, words, picture and answer, as the Steps read it
    if (window.AwsajAsk && ((window.LESSON || {}).paper || {}).asks) { const on = document.querySelector('#stage section.on[data-q]'), a = on && window.AwsajAsk(on.dataset.q); if (a && a.el) return a.el; }
    const pick = document.querySelector('#ydpop:not([hidden]) .ypi') || sheetFocus() || document.querySelector('#stage section.on .picked');
    // the sheet's focus frame is an empty overlay: the problem is read from its own slide, as in the slides view. The page's box has
    // no answer and its number runs into the words ("1" + "1. Sara has 4 bags" is 11), so the steps written for the problem were not
    // found and a tool opened on its own example (28 Dec: Equal groups showed 3 groups of 4 for 4 bags of 5). A problem that is only
    // on the page is read from the page's box (in the page's frame): without it a tool had no problem words (Tim, 22 Dec: Grid paper)
    if (pick && pick.classList.contains('sfocus')) { const el = slideProb(pick.dataset.q) || sheetProb(pick); if (el) return el; }
    // a line of the You Do answers page has the words only: its own slide also has the picture ("75°"), so it is read from there
    if (pick && pick.closest('.ylist.ans')) {
      try { const q = window.AwsajPlayer.currentProblem(), m = q && document.querySelector('#stage section .pm[data-q="' + q.key + '"]'); if (m && m.parentElement && !m.closest('.ylist')) return m.parentElement; } catch (e) { /* the line itself */ }
    }
    if (pick) return pick;
    const sec = document.querySelector('#stage section.on'); if (!sec) return null;
    const cells = sec.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell');
    return cells.length === 1 ? cells[0] : sec;
  }
  // the sheet's focus frame, only while the sheet is the view: it stays on its page after the teacher goes back to the slides, and every
  // tool there then opened on the last problem of the sheet
  function sheetFocus() {
    try { if (window.AwsajPlayer.nav.mode() !== 'sheet') return null; } catch (e) { /* no player: a page with only a sheet */ }
    return document.querySelector('#sheet .sfocus');
  }
  // problem q of the sheet, as its slide has it: its box, the slide when it is alone there, or its own You Do slide (see the answers page below)
  function slideProb(q) {
    try {
      const nv = window.AwsajNav, toc = q && nv && (typeof nv.toc === 'function' ? nv.toc() : nv.toc) || [];
      for (const t of toc) for (const it of t.items) if (it.key === q && it.slide != null) {
        const sec = document.querySelectorAll('#stage > section')[it.slide]; if (!sec) return null;
        const cells = sec.querySelectorAll('.wcell, .acell, .ccell, .ylist > li, .ecell'), el = it.pick != null && it.pick >= 0 ? cells[it.pick] : cells.length === 1 ? cells[0] : sec;
        if (el && el.closest('.ylist.ans')) { const m = document.querySelector('#stage section .pm[data-q="' + q + '"]'); if (m && m.parentElement && !m.closest('.ylist')) return m.parentElement; }
        return el || null;
      }
    } catch (e) { /* no player */ }
    return null;
  }
  function sheetProb(f) {
    try {
      const q = f.dataset.q; if (!q) return null;
      const pg = f.parentElement, fr = pg && pg.querySelector('.hframe'), d = fr && fr.contentDocument;
      const sel = '[data-q="' + String(q).replace(/["\\]/g, '\\$&') + '"]';
      return (d && d.querySelector(sel)) || null;
    } catch (e) { return null; }
  }
  // text with stacked fractions written a/b (nav.js cleanText loses the slash)
  // where a problem's answer is written: the slide's answer line, the end of a You do line, a warm-up's answer (never the problem's words)
  const ANSQ = '.answer, .ylist .a, .wansv';
  function textOf(el, keepAns, noPic) {
    if (!el) return '';
    const c = el.cloneNode(true);
    // a picture's own labels ("6 7 8 9 10 +1 +1") run into the words ("+1" + "7 + 3 =" reads as 17 + 3)
    if (noPic) c.querySelectorAll('svg, canvas').forEach(x => x.remove());
    // a problem's own styles, its number badge and the player's buttons are not its words ("1" + "5 + 4 =" is not 15 + 4)
    // (nor are the steps and the work block of a Mastery Practice problem: mastery.js)
    c.querySelectorAll('style, script, .badge, .pp-n, .wtag, .ps-btn, .psb, .pm, .kd, .np-strip, .ms-n, .ms-ck, .ms-key, .wk').forEach(x => x.remove());
    // the slide's color bar (I Do, the lesson's title) is not the problem's words
    [...c.children].forEach(x => { if (x.classList.contains('bar')) x.remove(); });
    if (!keepAns) c.querySelectorAll('.answer, .a.stephide, .ylist .a, li > .q ~ .a, .wansv').forEach(x => x.remove());
    c.querySelectorAll('.st, .yw, .sch, svg').forEach(x => { x.before(document.createTextNode(' ')); x.after(document.createTextNode(' ')); });
    // blocks are separate lines ("Find 7 + 3." then "7 + 3 =" is not 3.7 + 3)
    c.querySelectorAll('div, p, li, td, th, h1, h2, h3, h4, br, button').forEach(x => x.after(document.createTextNode(' ')));
    c.querySelectorAll('.sfrac, .fr, .frac, .g3fr').forEach(f => { const p = [...f.children].map(x => x.textContent.trim()).filter(Boolean); if (p.length >= 2) f.textContent = ' ' + p[0] + '/' + p[p.length - 1] + ' '; });
    return c.textContent.replace(/\s+/g, ' ').trim();
  }
  // every number in a text: "3/4", "2 1/3", "6,175", "0.25"
  function numsIn(t) {
    const out = []; String(t || '').replace(/(\d+\s+\d+\/\d+|\d+\/\d+|\d[\d,]*(?:\.\d+)?|\.\d+)/g, m => { const v = parseNum(m.replace(/\s+/, ' ')); if (Number.isFinite(v)) out.push(v); return m; });
    return out;
  }
  // the printed answer with its working ("6 × 2 = 12; 5 × 1 = 5; 12 + 5 = 17"): never shown, a plan reads the order of its steps from it
  function probWork(el) {
    el = el || probEl(); return el ? [...el.querySelectorAll(ANSQ)].map(x => textOf(x, true)).join(' ').replace(/^\s*Answer\s*:?/i, '').trim() : '';
  }
  function answersOf(rec, cfg) {
    const a = [];
    if (rec && rec.answer != null) (Array.isArray(rec.answer) ? rec.answer : [rec.answer]).forEach(x => a.push(...numsIn(String(x))));
    if (!a.length) { const el = probEl(), an = el && (el.querySelector(ANSQ) || (el.matches && el.matches('.answer') ? el : null)); if (an) a.push(...numsIn(textOf(an, true).replace(/^\s*Answer\s*:?/i, ''))); }
    void cfg; return a;
  }
  function givensOf(rec) {
    if (rec && Array.isArray(rec.gives)) { const g = []; rec.gives.forEach(x => g.push(...numsIn(String(x)))); return g; }
    return numsIn(textOf(probEl()));
  }
  // the guide's own steps for this problem ("How to do it"): the words for steps when the data has no step list
  function guideSteps() {
    const g = GP()[probKey()]; if (!g || !g.html) return [];
    const m = String(g.html).match(/<h4>\s*How to do it\s*<\/h4>\s*<ol>([\s\S]*?)<\/ol>/i); if (!m) return [];
    return [...m[1].matchAll(/<li>([\s\S]*?)<\/li>/gi)].map(x => x[1].replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'").trim()).filter(Boolean);
  }
  const near = (a, b) => Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(a));
  function prepare(key, cfg, rec) {
    const def = DEFS[key]; if (!def || !def.hideAnswer) return cfg;
    let ans = answersOf(rec, cfg); const giv = givensOf(rec);
    if (!ans.length) return cfg;
    // "50 cm (3 m = 300 cm; 300 ÷ 6 = 50)": the working in brackets is not the answer, its numbers stay in the set-up
    if (!(rec && rec.answer != null)) { const w = probWork(), out = numsIn(w.replace(/\([^()]*=[^()]*\)/g, ' ')); if (/\([^()]*=/.test(w) && out.length === 1) ans = out; }
    // A.hit(v): v is the problem's answer and not a number the problem gives
    const A = { vals: ans, gives: giv, hit: v => { const x = typeof v === 'number' ? v : parseNum(v); return Number.isFinite(x) && ans.some(a => near(a, x)) && !giv.some(g => near(g, x)); } };
    try { return def.hideAnswer(norm(cfg), A) || cfg; } catch (e) { return cfg; }
  }
  function resolve(key, offer) {
    const def = DEFS[key]; if (!def) return null;
    const ks = [def.key].concat(def.aliases || []).concat([key]), rec = probRec();
    const t = rec && Array.isArray(rec.tools) ? rec.tools.find(x => x && ks.includes(x.k) && !x.planned) : null;
    let cfg = null, src = null;
    if (t) { cfg = norm(t); src = 'best'; }
    else if (real(offer)) { cfg = norm(offer); src = 'offer'; }
    else { const su = setupFor(key); if (su) { cfg = norm(su); src = 'row'; } }
    // a fraction tool on a problem with no set-up for it: the problem's own fractions (FJ, Tim 14 Dec)
    if (!cfg && def.fromFJ) { try { const J = FJ.parse(); const c = J && def.fromFJ(J); if (c) { cfg = norm(Object.assign({ k: def.key }, c)); src = 'fj'; } } catch (e) { } }
    // a tool that reads the problem on screen by itself (Rounding): it says what it would load, or null
    if (!cfg && def.fromScreen) { try { const c = def.fromScreen(); if (c) { cfg = norm(Object.assign({ k: def.key }, c)); src = 'screen'; } } catch (e) { } }
    if (!cfg) return null;
    const own = !!cfg.job, steps = !own && t && Array.isArray(t.steps) ? t.steps : null;      // a set-up with a job keeps its own steps: they are the picture
    ['why', 'covers', 'planned', 'role', 'steps', 'partial', 'swapped'].forEach(x => { if (x !== 'steps' || !own) delete cfg[x]; });
    cfg.k = cfg.k || key;
    return { cfg: prepare(key, cfg, rec), steps, src, rec };
  }
  // a set-up that misses the problem's own numbers (7 + 3 = loads only 7): the tool fills them in from the sum (TOOLS_HANDOFF
  // job 2); def.fromProb(cfg, P): the same for a problem with no sum ("Area of a 5 cm by 3 cm rectangle", grid.js)
  function fitProb(def, key, cfg) {
    if (!real(cfg)) return cfg;
    let c = cfg;
    if (def.fromSum) { try { const ex = probInfo().ex, c2 = ex && def.fromSum(Object.assign({}, c), ex); if (c2) c = Object.assign({ k: key }, c2); } catch (e) { } }
    if (def.fromProb) { try { const c3 = def.fromProb(Object.assign({}, c), probInfo()); if (c3) c = Object.assign({ k: c.k || key }, c3); } catch (e) { } }
    return c;
  }
  function canLoad(ctx) {
    const pk = probKey() + '|' + (ctx.offer ? 'o' : '');
    if (!ctx._canLoad || ctx._canLoad.pk !== pk) { let ok = false; try { ok = !!resolve(ctx.key, ctx.offer); } catch (e) { ok = false; } ctx._canLoad = { pk, ok }; }
    return ctx._canLoad.ok;
  }
  function loadThis(ctx, keep) {
    const r = resolve(ctx.key, ctx.offer);
    if (!r) return ctx.toast('This problem has nothing to load in this tool');
    stopLoop(ctx); ctx.stp = null; ctx.save();
    r.cfg = fitProb(ctx.def, ctx.key, r.cfg);
    const def = ctx.def, s1 = fresh(ctx, def.init(r.cfg, ctx) || {});
    ctx.loaded = r.cfg; ctx.ldSteps = r.steps; ctx.sel = null;
    restore(ctx, JSON.parse(snap(s1))); ctx.s.ink = []; ctx.start = snap(ctx.s);
    LS.set(ctx.store + ':ld', { cfg: r.cfg, steps: r.steps || null });
    if (def.onReset) def.onReset(ctx);
    closePops(); replan(ctx, keep); ctx.draw();
    // no "This problem is loaded. The answer is hidden." toast (tool audit fault 3, Tim 11 Dec): it covered the picture and
    // the first step, and a loaded tool is plain from its picture
  }

  /* ---------------- Show steps (Tim, 4 Dec): each tap shows the next step of how the answer is found, on the picture, with
     its words in big plain type under it. The steps:
       1. the problem data's step list for this tool (LESSON.best[key].tools[].steps: [{ say, ...a small state change }]),
          each applied by def.step(ctx, s, step, i);
       2. else the tool's own steps for what it shows (def.steps(ctx) -> [{ say, run(s) }]), worded with the guide's
          "How to do it" steps when there are as many;
       3. else one step: the answer.
     The last step is the answer (everything shown). After the answer is shown (Show answer, or the last step), the steps
     play by themselves in a loop (TK.stepMs each, a pause, again) under a big Pause / Play button; Start again stops them.
     With "reduce motion" on they never play by themselves (the steps still go one tap at a time). */
  function mkSteps(ctx) {
    const def = ctx.def, base = snap(ctx.s), gs = guideSteps();
    let list = [];
    const data = ctx.ldSteps && ctx.ldSteps.length ? ctx.ldSteps : null;
    // a fraction add / subtract problem: the tool's own part-by-part steps win over the data's (Tim 14 Dec)
    let fj = false; if (def.joinFirst && def.steps) { try { list = (FJ.parse() && def.steps(ctx) || []).filter(Boolean); fj = list.length > 0; } catch (e) { list = []; } }
    if (fj) { /* the part-by-part steps */ }
    else if (data && def.step) list = data.map((st, i) => ({ say: st.say || gs[i] || '', run: s => def.step(ctx, s, st, i) }));
    // the tool's own words: they name the part each step lights and its running result (Tim, 4 Dec), so the guide's
    // "How to do it" lines no longer replace them
    else if (def.steps) { try { list = (def.steps(ctx) || []).filter(Boolean); } catch (e) { list = []; } }
    if (!list.length) list = [{ say: gs.length ? gs[gs.length - 1] : 'The answer', run: null }];
    return { base, list, i: 0, play: false, looped: false, t: 0 };
  }
  function goStep(ctx, i) {
    const st = ctx.stp, def = ctx.def, n = st.list.length; i = clamp(i, 0, n);
    restore(ctx, JSON.parse(st.base)); ctx.s.ink = ctx.s.ink || [];
    for (let k = 0; k < i; k++) { const f = st.list[k].run; if (f) { try { f(ctx.s); } catch (e) { /* a step that does not fit */ } } }
    if (i === n) { ctx.s.revBefore = Object.assign({}, ctx.s.rev); ctx.s.all = true; if (def.answer) def.answer(ctx, true); }
    else ctx.s.all = false;
    st.i = i; ctx.sel = null; ctx.stepI = i; ctx.draw();
  }
  /* Show steps lights the part each step is about (Tim, 4 Dec: one part highlighted per step, its running total in the
     step's words, written only, no sound). A step's hi: a selector, a list of selectors, or a function (ctx) -> those or
     elements, in the tool's picture. */
  function stepHi(ctx) {
    const st = ctx.stp; if (!st || !(st.i > 0) || st.why) return;
    const step = st.list[st.ask && Array.isArray((st.list[st.i] || {}).hi) ? st.i : st.i - 1]; if (!step || !step.hi) return;
    let h; try { h = typeof step.hi === 'function' ? step.hi(ctx) : step.hi; } catch (e) { return; }
    [].concat(h || []).forEach(x => { (typeof x === 'string' ? [...ctx.v.box.querySelectorAll(x)] : x && x.classList ? [x] : []).forEach(e => e.classList.add('wy-shi')); });
  }
  function nextStep(ctx) {
    if (!ctx.stp) ctx.stp = mkSteps(ctx);
    pauseLoop(ctx);
    const n = ctx.stp.list.length, i = ctx.stp.i >= n ? 1 : ctx.stp.i + 1;
    goStep(ctx, i);
    paintBar(ctx);
  }
  // leave the steps: keep what shows now (keep) or go back to the state under the steps
  function leaveSteps(ctx, back) {
    const st = ctx.stp; if (!st || ctx.tr) return;        // (Try it's steps stay while the student works on the picture)
    stopLoop(ctx); ctx.stp = null; ctx.stepI = null;
    if (back) { restore(ctx, JSON.parse(st.base)); }
    else if (ctx.s.all) { ctx.s.all = false; ctx.s.rev = Object.assign({}, ctx.s.revBefore || ctx.s.rev); delete ctx.s.revBefore; }
  }
  function stopLoop(ctx) { if (ctx.stp) { clearTimeout(ctx.stp.t); ctx.stp.play = false; } }
  function pauseLoop(ctx) { stopLoop(ctx); }
  function startLoop(ctx, now) {
    const st = ctx.stp; if (!st || RM()) return paintBar(ctx);
    clearTimeout(st.t); st.play = true; st.looped = true;
    const n = st.list.length;
    const tick = () => {
      if (!LIVE.has(ctx) || !ctx.root.isConnected || ctx.stp !== st || !st.play) return;
      goStep(ctx, st.i >= n ? 0 : st.i + 1);
      st.t = setTimeout(tick, st.i >= n ? TKX.loopPause : TKX.stepMs);
    };
    st.t = setTimeout(tick, now ? 60 : TKX.loopPause);
    paintBar(ctx);
  }
  // Play steps waits this long after a question, so students can think (audit 06-06): More > Play steps, kept on this device
  const WAITS = [3, 6, 10], playWait = () => { const w = +LS.get(K_PREF + 'playwait', 6); return WAITS.includes(w) ? w : 6; };
  const TKX = { stepMs: 1500, loopPause: 2600, demoMs: 2600, demoHopMs: 3400 };

  /* ---------------- Show me | Try it (M18, Tim 11 Dec; mockup /mnt/project-files/m18-tools/mockups/numberline-*.png).
     A tool with def.demo(ctx, P) opens on the problem in Show me: the problem's equation big over the picture (the numbers
     it gives in yellow, the answer box filling with the answer in blue on the last step), and beside the picture one step
     card at a time (a numbered circle, the step's words, Back and a big round Next; All steps at the end). Try it is the
     tool by touch, with few buttons. One switch at the top: ▶ Show me | ✋ Try it (the Demonstrate / Explore switch).
     def.demo(ctx, P) -> { eq(done) -> html or '', steps: [{ say: html, run(S), anim(ctx) }] } or null (no demo for this
     problem). P: { text, ex: { a, op, b, r, miss } (the problem's sum, when it has one), ans: [numbers], gives: [numbers] }.
     A step's run(S) changes the state from the step before (the steps are applied in order from the loaded state, like
     Show steps); anim(ctx) runs after the step is drawn going forward (the number line's hops). The last step is the
     answer (everything shown). Spans in say: .dm-y (a number the problem gives), .dm-o / .dm-g (parts, matching their
     colors in the picture), .dm-a (the answer, blue). */
  const OPS = { '+': '+', '−': '-', '-': '-', '–': '-', '×': '*', 'x': '*', '÷': '/' };
  function probExpr(t) {
    // "12 − 5 =", "50 + = 100" (a missing number), "3 × 4 = ?" ; the first sum in the problem's text
    t = String(t || '').replace(/[□_]+/g, ' ? ');
    const N = '(?<![\\d/])(?<!\\d[.,])(\\d[\\d,]*(?:\\.\\d+)?)(?![\\d/]|[,.]\\d)', O = '\\s*([+\\-−–×÷x])\\s*', m = t.match(new RegExp('(?<![+\\-−–×÷]\\s*)' + N + O + N + '\\s*=\\s*(\\?|\\d[\\d,]*(?:\\.\\d+)?(?![\\d/]|[,.]\\d)(?!\\s*[+\\-−–×÷]))?'));
    if (m) return { a: parseNum(m[1]), op: OPS[m[2]], b: parseNum(m[3]), r: m[4] && m[4] !== '?' ? parseNum(m[4]) : null };
    const m2 = t.match(new RegExp(N + O + '\\?\\s*=\\s*' + N));
    if (m2) return { a: parseNum(m2[1]), op: OPS[m2[2]], b: null, r: parseNum(m2[3]), miss: 'b' };
    const m3 = t.match(new RegExp(N + O + '=\\s*' + N));        // "50 + = 100" (the box is not in the text)
    if (m3) return { a: parseNum(m3[1]), op: OPS[m3[2]], b: null, r: parseNum(m3[3]), miss: 'b' };
    return null;
  }
  function probInfo() {
    const rec = probRec(), el = probEl(), text = textOf(el), words = textOf(el, false, true);
    // exA: a missing FIRST number ("? × 2 = 14", "□ + 5 = 9"); kept apart from ex so the tools that read ex stay as they are
    const ma = String(words).replace(/[□_]+/g, ' ? ').match(/(?<![\d.,])\?\s*([+\-−–×÷x])\s*(\d[\d,]*(?:\.\d+)?)\s*=\s*(\d[\d,]*(?:\.\d+)?)(?![\d.,]\d|\s*[+\-−–×÷])/);
    const exA = ma ? { a: null, op: OPS[ma[1]], b: parseNum(ma[2]), r: parseNum(ma[3]), miss: 'a' } : null;
    return { text, exA, ex: probExpr(words) || probExpr(text), ans: answersOf(rec), work: probWork(el), gives: givensOf(rec), grade: grade() };
  }
  /* ---------------- a problem with several parts ("36 ÷ 6 =   63 ÷ 9 =", or < > = for 3 pairs): the tool works through every
     part, one after the other (Tim, 23 Dec: "no errors, bugs, omissions or gaps"). Blue numbers beside the switch pick the
     part, and the end of a part goes on to the next one. Each part is read as a small problem of its own (PART.el, which
     probEl gives while a part is loaded, drawn or planned), so a tool needs no code for it. Shown only when the tool can
     teach EVERY part right (its words have the part's numbers and answer) and its own plan does not cover them already.
     A.sums(words, work) -> [{ t: '36 ÷ 6 =', n: [36, 6], v: [6], a: '6' }] */
  let PART = null;
  const partEl = () => PART ? PART.el : null;
  const inPart = (p, fn) => { const was = PART; PART = p || null; try { return fn(); } finally { PART = was; } };
  const PN = '(?:\\d+ \\d+/\\d+|\\d+/\\d+|\\d{1,3}(?:,\\d{3})+(?:\\.\\d+)?|\\d+(?:\\.\\d+)?)', PX = PN + '(?:\\s*[+−×÷]\\s*' + PN + ')+';
  const partVal = t => {
    const q = String(t).match(new RegExp(PN + '|[+−×÷]', 'g')) || [], x = [parseNum(q[0])];
    for (let i = 1; i < q.length; i += 2) { const b = parseNum(q[i + 1]); if (q[i] === '×') x[x.length - 1] *= b; else if (q[i] === '÷') x[x.length - 1] /= b; else x.push(q[i] === '+' ? b : -b); }
    return x.reduce((a, b) => a + b, 0);
  };
  function partList(words, work) {
    const W = String(words || '').replace(/★+/g, ' ').replace(/(\d)\s*[-–]\s*(?=\d)/g, '$1 − ').replace(/[□_]+/g, ' ').replace(/\s+/g, ' '), K = String(work || '').replace(/(\d)\s*[-–]\s*(?=\d)/g, '$1 − '), kn = numsIn(K), out = [];
    // sums with their answer left open; a sum that is not one of them ("Find 32 − 5. 32 − 2 =  30 − 3 =") means they are its steps
    const re = new RegExp('(?<![\\d/.,])(?<![+−×÷(]\\s?)(' + PX + ')(?![\\d/]|[,.]\\d|\\s*[+−×÷)(])(\\s*=)?\\s*(' + PN + '(?!\\s*[+−×÷/\\d]))?', 'g'), bare = []; let m;
    while ((m = re.exec(W))) {
      if (!m[2]) { bare.push(m[1]); if (m[3]) re.lastIndex -= m[3].length; } else if (!m[3] && !out.some(o => o.x === m[1])) out.push({ x: m[1] });
    }
    const asked = bare.some(x => !out.some(o => o.x === x));
    if (out.length > 1 && out.length <= 8 && !asked) {
      let ok = true;
      out.forEach(o => {
        const v = partVal(o.x), n = numsIn(o.x), dv = /^\S+ ÷ \S+$/.test(o.x) && !Number.isInteger(v) && n.every(Number.isInteger);
        o.n = n; o.v = kn.length && dv && !kn.some(k => near(k, v)) ? [Math.floor(n[0] / n[1]), n[0] % n[1]] : [v];
        if (!Number.isFinite(v) || (kn.length && !o.v.every(a => kn.some(k => near(k, a))))) ok = false;
        const f = o.v.length === 1 && kn.length ? (K.match(new RegExp(PN, 'g')) || []).find(k => near(parseNum(k), v)) : null;
        o.a = o.v.length > 1 ? o.v[0] + ' r ' + o.v[1] : f || (Number.isInteger(v) ? v.toLocaleString('en-US') : String(+v.toFixed(6))); o.t = o.x + ' ='; o.lead = 'Work out.';
      });
      if (ok) return out;
    }
    // pairs to compare: "47 < 91 · 47 > 39 · 47 > 45"
    const P = K.replace(/\([^)]*\)/g, ' ').split(/\s*[·;]\s*|,\s+|\.\s+/).map(x => x.trim().replace(/\.$/, '')).filter(Boolean).map(x => x.match(new RegExp('^(' + PN + ')\\s*([<>=])\\s*(' + PN + ')$')));
    if (P.length > 1 && P.length <= 8 && P.every(Boolean) && P.every(p => W.replace(/\s/g, '').includes((p[1] + p[3]).replace(/\s/g, '')))) return P.map(p => ({ x: p[1] + ' ' + p[3], t: p[1] + ' ' + p[3], n: [parseNum(p[1]), parseNum(p[3])], v: [], sg: p[2], a: p[1] + ' ' + p[2] + ' ' + p[3], lead: 'Write <, > or =.' }));
    return null;
  }
  const planText = p => { const d = document.createElement('div'); let e = ''; try { e = p.eq ? p.eq(true) || '' : ''; } catch (x) { /* */ } d.innerHTML = p.steps.map(x => '<p>' + x.say + ' </p>').join('') + '<p>' + e + '</p>'; d.querySelectorAll('br').forEach(x => x.replaceWith(' ')); d.querySelectorAll('.fr, .frac, .sfrac').forEach(f => { const c = [...f.children].map(x => x.textContent.trim()).filter(Boolean); if (c.length >= 2) f.textContent = ' ' + c[0] + '/' + c[c.length - 1] + ' '; }); d.querySelectorAll('span, b').forEach(x => x.after(' ')); return d.textContent.replace(/\s+/g, ' '); };
  // the plan shows the part's own sum ("8 + 5", or the same numbers the other way round), not another sum with the same answer
  const planShows = (p, o) => {
    if (/[/?]/.test(o.x) || !new RegExp('^' + PX + '$').test(o.x)) return true;
    const t = planText(p).replace(/ (?:shared by|shared between) /g, ' ÷ ').replace(/ groups? of /g, ' × '), key = x => (x.match(/[+−×÷]/g) || []).sort().join('') + numsIn(x).sort((a, b) => a - b).join('|'), tight = x => x.replace(/[\s,]/g, '');
    return tight(t).includes(tight(o.x)) || (t.match(new RegExp(PX, 'g')) || []).some(m => key(m) === key(o.x));
  };
  // the tool's own plan already ends on the last sum of the parts: they are only steps on its way
  const planEnds = (p, o) => { const t = planText({ steps: p.steps.slice(-1) }).replace(/[\s,]/g, ''); return o.v.length === 1 && t.includes('=' + String(o.v[0])) && !t.includes(o.x.replace(/[\s,]/g, '')); };
  // a part in fractions ends in a fraction (or a whole number), not in "2.916667"
  const planForm = (p, o) => { if (/Then ÷ 1:|\b1 tens in\b/.test(planText(p))) return false; if (!/\//.test(o.x + o.a) || /\.\d/.test(o.x + o.a) || /÷/.test(o.x)) return true; let e = ''; try { e = p.eq ? p.eq(true) || '' : ''; } catch (x) { return true; } return !/\d\.\d/.test(planText({ steps: [], eq: () => e })); };
  // is the answer the tool's own plan ends with ("13 − 9 = 4": the 4) in one of the parts?
  const endsIn = (own, L) => {
    let e = ''; try { e = own.eq ? own.eq(true) || '' : ''; } catch (x) { return true; }
    const t = planText({ steps: [], eq: () => e }), i = t.lastIndexOf('='), v = i < 0 ? [] : numsIn(t.slice(i + 1));
    return !v.length || L.some(o => o.n.concat(o.v).some(k => near(k, v[v.length - 1])));
  };
  // every sum the plan says is true ("9 − 2 = 3" in a part about 8 − 5 means the tool read another part)
  const planTrue = p => [...planText(p).matchAll(new RegExp('(?<![\\d/.,\\w]|[+−×÷=(]\\s*)(' + PX + ')\\s*=\\s*(' + PN + ')(?![\\d/%]|[.,]\\d|\\s*[+−×÷r=])', 'g'))].every(m => { const a = partVal(m[1]), b = parseNum(m[2]); return !Number.isFinite(a) || !Number.isFinite(b) || /^\S+ ÷ \S+$/.test(m[1]) && Math.floor(a) === b || Math.abs(a - b) < 0.01 * Math.max(1, Math.abs(a) / 100); });
  const planHas = (p, o) => { const t = planText(p), N = numsIn(t); return o.n.concat(o.v).every(v => N.some(k => near(k, v))) && (!o.sg || new RegExp('[' + o.sg + ']').test(t)); };
  function planIn(ctx, part, cfg) {
    const def = ctx.def, keep = { s: ctx.s, start: ctx.start, loaded: ctx.loaded, cfg: ctx.cfg };
    try {
      return inPart(part, () => {
        let c = prepare(ctx.key, Object.assign({}, cfg), null); c.k = c.k || ctx.key; c = fitProb(def, ctx.key, c);
        const s = fresh(ctx, def.init(c, ctx) || {}); ctx.s = s; ctx.start = snap(s); ctx.loaded = c;
        const p = def.demo(ctx, probInfo()); return p && Array.isArray(p.steps) && p.steps.length ? { p, c, start: ctx.start } : null;
      });
    } catch (e) { return null; } finally { Object.assign(ctx, keep); }
  }
  // the parts this tool can work through, each with its own set-up, or null
  const planSays = (p, a) => new RegExp('(?<![\\d/.,]|\\d )' + a.replace(/\./g, '\\.') + '(?![\\d/]|[.,]\\d)').test(planText(p).replace(/\s+/g, ' '));
  function storyEnd(ctx, p) {
    if (ctx.opts.problem != null || ctx.opts.store || ctx.opts.as || !ctx.loaded || !probEl()) return '';
    const ms = window.AwsajMastery && window.AwsajMastery.sum && window.AwsajMastery.sum(probKey());
    return ms && ms.fin && !planSays(p, ms.fin.replace(/^The answer is |\.$/g, '')) ? ms.fin : verdictEnd(ctx, p);
  }
  // a set-up that works one sum of the problem and leaves others (always.js: rest) never ends as if the problem is done
  function restEnd(ctx, p) {
    const c = ctx.loaded || {}, t = Array.isArray(c.rest) ? planText(p) : ''; if (!t || /finish the problem/.test(t)) return '';
    const N = numsIn(t), n = c.rest.filter(v => !N.some(k => near(k, v))).length; return !n ? '' : c.chain ? 'Now use it to finish the problem.' : n > 1 ? 'Now do the other sums.' : 'Now do the other sum.';
  }
  // "Is Ali right?", "True or False?": the tool shows the sum, and the slide wants the word. The word comes from the answer key, never
  // from the tool's own sum, and only when the tool has shown every sum of the key ("So the answer is No, because 21 + 46 = 67, not 58.")
  function verdictEnd(ctx, p) {
    if (ctx.parts && ctx.partI < ctx.parts.length - 1) return '';
    const work = probWork(), K = work.replace(/\([^()]*\)/g, ' '), m = K.match(/^\W*(Yes|No|True|False)\b/); if (!m || (K.match(/\b(?:Yes|No|True|False)\b/g) || []).length !== 1) return '';
    const want = /^(Yes|True)$/.test(m[1]), said = planText({ steps: p.steps.slice(-1) }).replace(/\bWhy\?.*$/, '');
    if ((want ? /\b(?:yes|true|right|correct)\b(?<!\bnot \w+)/i : /\b(?:no|not|false|wrong|incorrect)\b/i).test(said)) return '';
    if (want && /\b(?:not|isn.t) (?:right|true|correct)\b|\bis (?:false|wrong)\b/i.test(said)) return '';      // the tool's own words say the opposite: a person looks at it (the tool check lists it)
    const N = numsIn((ctx.parts || []).map(o => o.p ? planText(o.p) : '').join(' ') + ' ' + planText(p)), rest = K.slice(m.index + m[0].length), sums = [...rest.matchAll(new RegExp('=\\s*(?:QR\\s*)?(' + PN + ')', 'g'))].map(x => parseNum(x[1])), need = sums.length ? sums : numsIn(rest);
    const has = v => N.some(k => near(k, v)); if (!(need.length && (need.every(has) || sums.length && has(sums[sums.length - 1])))) return '';
    const why = verdictWhy(m[1], rest, textOf(probEl(), false, true), said); return `So the answer is ${m[1]}${why ? ', because ' + why.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;') : ''}.`;
  }
  // why the word is right, in the answer key's own words: "No. It is QR 20. Khalid counted the notes." -> "it is QR 20". Of the key's
  // sentences it takes the one with the number the tool ends on. What only tells the student what to do ("Compare the tens") is no reason.
  const WHY_LOW = /^(?:It|The|Both|Same|They|There|That|This|These|Those|All|Each|Only|Every|Some|One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten|When|If|Not|Adding|Counting|We|You|Its|He|She|His|Her|Their|Equal|Fair|Hal(?:f|ves)|Thirds|Fourths|Fifths|Sixths|Eighths|Tens|Ones|Hundreds|Thousands|Tenths|Hundredths|Different|More|Less|Most|After|Before|For|With|Double|Factors|Angles|Points|Bottom|Top|Still|Now|Children|At|In|On|From|To|An|Multiples|Numbers|Digits|Halfway)\b/;
  const WHY_DO = /^(?:Use|Compare|Count|Look|Add|Subtract|Take|Start|Check|Line|Write|Draw|Try|Think|Multiply|Divide|Find|Work|Read|Put|Move|Make|Change|Keep|Remember|Go|Do|Don.t|Split|Swap|Exchange|Regroup|Round|Trade|Say|See|Turn|Always|Jump|Circle|Break|Estimate|Double \d+ again|Then|So|But|And|Any|Answers?|Accept|Example|Sample|One way|First|Next|Also|Yes|No|True|False|I)\b/;
  function verdictWhy(word, rest, words, last) {
    const no = /No|False/.test(word), end = numsIn(last), slide = words.replace(/\s+/g, ' '), LABEL = /^[A-Z]\w*(?: \w+)?: [\d,]+$/;
    let S = rest.replace(/\b(?:e\.g\.|for example),?\s*/gi, '').replace(/\s+([.,;])/g, '$1').replace(/^[\s.,:;·−–—-]+/, '').split(/(?<=[.!?])\s+(?=[A-Z0-9“])|\s+·\s+/)
      .map(t => t.trim().replace(/\. (?=[a-z]\b).*$/, '').replace(/[.!\s]+$/, '').replace(/^Because\s+/i, ''));
    S = S.map((t, i) => LABEL.test(t) && LABEL.test(S[i + 1] || '') ? t + ', ' + S[i + 1] : t).map(t => WHY_DO.test(t) && /^[^:=]*: ./.test(t) ? t.replace(/^[^:]*: /, '') : t);
    S = S.filter(t => t && t.length <= 90 && !/[?“”]/.test(t) && !WHY_DO.test(t)).map(t => {
      if (/^(?:−?[\d.,]*\d|\d+ \d+\/\d+|\d+\/\d+)$/.test(t)) return no ? 'the right number is ' + t : '';
      if (/^(?:[−\d.,;\s]+$|(?:All|Children): )/.test(t)) return '';
      const m = t.match(/^Missing (.+)$/); if (m) return m[1] + (/ and /.test(m[1]) ? ' are' : ' is') + ' missing';
      if (/^\d+ (?:groups|rows) of \d+$/.test(t)) return 'there are ' + t;
      if (/^1 part of /.test(t) || /^\d+ \d+\/\d+ [a-z]+$/.test(t)) return 'it is ' + t;
      // an amount with no verb: "60 minutes", "3 left and 1 up"
      if (/^(?:QR )?\d[\d.,/ ]*\b(?![^:]*[=<>:≠+×÷−])(?!.*\b(?:is|are|has|have|makes?|was|were|can|needs?|goes|means|equals?|rounds?|comes|does|leaves?|gives?|costs?|adds?|left over|of)\b)/.test(t))
        return (/^QR|^\d[\d.,/ ]*(?:dh|cm|m|km|mm|kg|g|L|mL|left|right|up|down|and|tens?|ones?|hundreds?|°|%|o.clock|a\.m|p\.m)\b/.test(t) ? 'it is ' : 'there are ') + t;
      return t.replace(/^Both (\d+)$/, 'Both are $1');
    }).filter(t => /[a-z]{2,}|[=<>≠]/.test(t));
    const has = v => t => numsIn(t).some(x => near(x, v));
    let t = S.find(t => /^[A-Z]\w* has (?:the )?(?:greater|more|less|smaller)\b(?: area)?$/.test(t)) || (end.length && S.find(has(end[end.length - 1]))) || S.find(t => end.some(v => has(v)(t))) || S[0]; if (!t) return '';
    if (WHY_LOW.test(t) || (/^A [a-z]+/.test(t) && !/^A (?:is|has|and|was|shows|goes|costs|does|can|covers)\b/.test(t))) t = t[0].toLowerCase() + t.slice(1);
    // the slide's own wrong number: "21 + 46 = 67, not 58"
    const e = no && t.match(/^([^=]*[+−×÷][^=]*) = ([\d.,/ ]*\d)$/), i = e ? slide.indexOf(e[1] + ' = ') : -1;
    const c = i < 0 ? null : slide.slice(i + e[1].length + 3).match(/^\d[\d,]*(?:\.\d+)?(?:\/\d+)?(?! ?[+−×÷/\d]| \d)/);
    return t + (c && c[0] !== e[2] ? ', not ' + c[0] : '');
  }
  // the Column method and the Area model go through every sum of a problem, not only the first one (always.js parts), when nothing else has parts for it
  function partsOf(ctx, own) {
    const r = partsOf0(ctx, own); if (r || ctx.opts.problem != null || ctx.opts.store || ctx.opts.as || own && own.all || !probEl() || !/^(column|areamodel)$/.test(ctx.key) || !window.AwsajAlways) return r;
    const L = window.AwsajAlways.partsNow(ctx.key); return L && !(own && L.every(o => planHas(own, o))) ? fitParts(ctx, null, L) : null;
  }
  function partsOf0(ctx, own) {
    if (ctx.opts.problem != null || ctx.opts.store || ctx.opts.as || own && own.all) return null;
    const el = probEl(); if (!el) return null;
    const words = textOf(el, false, true), work = probWork(el), L = partList(words, work);
    // the parts written by hand for this problem (ownparts.js)
    const mine = window.AwsajOwnParts && window.AwsajOwnParts.of(probKey(), ctx.key, work, words, ctx.def.key); if (mine) { const r = fitParts(ctx, null, mine); if (r) return r; }
    // (the counting tools read the whole slide, so they are asked once more with each part's own words only)
    if (L) { const r = fitParts(ctx, own, L) || fitParts(ctx, own, L.map(o => Object.assign({}, o, { pw: 1 }))); if (r) return r; }
    // a Mastery Practice story this tool cannot read ("Hamad walks 2/5 km each day for 3 days"): it works through the problem's
    // own sum (2/5 × 3 =) and ends with the story's answer and unit (mastery.js sum)
    // (also when its own plan never says the answer: "39/10 = 9 3/10 is false", but not what 39/10 is)
    const ms = window.AwsajMastery && window.AwsajMastery.sum && window.AwsajMastery.sum(probKey());
    if (ms && !(own && planSays(own, ms.a))) { const r = fitParts(ctx, null, [{ x: ms.t.replace(/ =$/, ''), t: ms.t, n: numsIn(ms.t), v: numsIn(ms.a), a: ms.a, lead: 'Work out.', fin: ms.fin }]); if (r) return r; }
    if (!window.AwsajProbParts) return null;
    // no plan at all, or a plan for one part of several: the problem read again as small sums (probparts.js)
    const tidy = t => String(t || '').replace(/★+/g, ' ').trim().replace(/(^|[?!:”]\s*|(?<!\d)\.\s*|\.\s+)[1-9]\. +(?=[A-Z])/g, '$1').replace(/(\d)\s*[-–]\s*(?=\d)/g, '$1 − ').replace(/[□_]+/g, ' ').replace(/\s+/g, ' ').trim();
    const Q = { g: String(grade() || '').toLowerCase(), k: ctx.def.key, c: ctx.loaded, W: tidy(words), X: tidy(picWords(el)), K: tidy(work) };
    // first the words; then the words with the picture's own writing, when that has a fraction or a decimal
    for (const q of [Q].concat(Q.X !== Q.W && /\d\/|\/\d|\d\.\d/.test(Q.X) ? [Object.assign({}, Q, { W: Q.X })] : [])) for (const R of window.AwsajProbParts.rules(q)) { if (own && R.length < 2 && !(R[0].claim && (q.W.match(/\b(?:True|Yes)\b/g) || []).length === 1 && !planHas(own, R[0]))) continue; const r = fitParts(ctx, own, R, q.W); if (r) return r; }
    // the parts read from the answer key too (keyparts.js), when the tool's own plan leaves out a number of the answer
    if (window.AwsajKeyParts && !(own && Q.K && planHas(own, { n: numsIn(Q.K.replace(/\([^()]*\)/g, ' ')), v: [] }))) for (const R of window.AwsajKeyParts(Q)) { if (own && (R[0].one ? planHas(own, { n: [], v: R[0].v }) : !R[0].line && !R[0].must && planEnds(own, R[R.length - 1]))) continue; const r = fitParts(ctx, R[0].line || R[0].one || R[0].must ? null : own, R, Q.W); if (r) return r; }
    return null;
  }
  // still no steps for this problem in this tool: the steps of showmore.js. It hands back a set-up with its steps inside (_p), or
  // parts, each with such a set-up; true when the tool now has one of them
  function moreOf(ctx) {
    if (!window.AwsajShowMore || ctx.opts.problem != null || ctx.opts.store || ctx.opts.as || ctx.loaded._p) return false;
    const el = probEl(); if (!el) return false;
    let r = null; try { r = window.AwsajShowMore(moreQ(ctx, el)); } catch (e) { r = null; } if (!r) return false;
    if (Array.isArray(r)) { const L = fitParts(ctx, null, r); if (!L) return false; ctx.parts = L; ctx.part = null; setPart(ctx, 0, true); return false; }
    const s = fresh(ctx, ctx.def.init(r, ctx) || {}); ctx.loaded = ctx._pl = r; restore(ctx, JSON.parse(snap(s))); ctx.s.ink = []; ctx.start = snap(ctx.s); if (ctx.def.onReset) ctx.def.onReset(ctx); return true;
  }
  // the problem as showmore.js reads it: W its words, X its words and the picture's writing, K its answer key, c the set-up
  const moreQ = (ctx, el) => { const t = x => String(x || '').replace(/★+/g, ' ').replace(/[–-](?=\s*\d)/g, '−').replace(/[□_]+/g, ' □ ').replace(/\s+/g, ' ').trim(); return { g: String(grade() || '').toLowerCase(), k: ctx.def.key, c: ctx.loaded, W: t(textOf(el, false, true)), X: t(picWords(el)), K: t(probWork(el)) }; };
  // the words with each piece of a picture's writing apart; a fraction drawn in the picture (a line with a number over and under it) is
  // read as a/b, with nothing for an empty box ("1/2 = /4")
  function picWords(el) {
    const c = el.cloneNode(true), at = (e, k) => +e.getAttribute(k), W = e => e.textContent.trim();
    c.querySelectorAll('svg').forEach(g => {
      const own = q => [...g.querySelectorAll(q)].filter(x => x.closest('svg') === g), T = own('text').filter(t => /^\d+$/.test(W(t))), B = own('rect').filter(r => at(r, 'width') < 70 && at(r, 'height') < 64);
      own('line').forEach(l => {
        const x1 = at(l, 'x1'), x2 = at(l, 'x2'), y = at(l, 'y1'); if (Math.abs(y - at(l, 'y2')) > 0.5 || x2 - x1 > 90 || x2 - x1 < 8) return; const m = (x1 + x2) / 2;
        const near1 = up => T.filter(t => !t.used && Math.abs(at(t, 'x') - m) < 5 && (up ? y - at(t, 'y') > 0 && y - at(t, 'y') < 26 : at(t, 'y') - y > 8 && at(t, 'y') - y < 50))[0], box = up => B.some(r => Math.abs(at(r, 'x') + at(r, 'width') / 2 - m) < 5 && (up ? Math.abs(at(r, 'y') + at(r, 'height') - y) < 14 : Math.abs(at(r, 'y') - y) < 14));
        const n = near1(true), d = near1(false); if (!(n && d || n && box(false) || d && box(true))) return;
        if (n && d) { n.textContent = W(n) + '/' + W(d); d.textContent = ''; n.used = d.used = 1; } else if (n) { n.textContent = W(n) + '/'; n.used = 1; } else { d.textContent = '/' + W(d); d.used = 1; }
      });
    });
    c.querySelectorAll('.sfrac, .fr, .frac').forEach(f => { const p = [...f.children].map(W), a = p[0] || '', z = p[p.length - 1] || ''; if (p.length > 1 && (!/\d/.test(a) || !/\d/.test(z))) f.textContent = ` ${/\d/.test(a) ? a : ''}/${/\d/.test(z) ? z : ''} `; });
    c.querySelectorAll('svg text').forEach(t => t.after(document.createTextNode(' '))); c.querySelectorAll('span, b, i').forEach(t => { if (!t.closest('.sfrac, .fr, .frac, .prompt')) t.after(document.createTextNode(' ')); }); return textOf(c);
  }
  const markFr = t => esc(t).replace(/(\d+|\?)\/(\d+)/g, '<span class="sfrac"><span class="fn">$1</span><span class="fd">$2</span></span>');
  function fitParts(ctx, own, L, W) {
    if (own && !L[0].ways && L.every(o => planHas(own, o))) return null;      // the tool's own plan has every part already
    // the tool's own plan works out the whole sum the problem asks for ("2 1/4 − 1 5/8"), and the parts only end with the same answer
    const last = L[L.length - 1].v; if (own && last.length === 1 && !/\bsteps?\b|\bways?\b|method|(?:partition|break (?:it |them )?apart)|then by|halve|split/i.test(W || '') && (String(W || '').match(new RegExp(PX, 'g')) || []).some(x => near(partVal(x), last[0]) && !L.some(o => o.x === x) && planHas(own, { n: numsIn(x), v: last }))) return null;
    // the last sum of the lesson's own working ("12 + 5 = QR 17") has its answer in one of the parts: no problem ends half way
    const E = [...String(probWork(probEl())).replace(/QR\s*/g, '').replace(/\s+/g, ' ').matchAll(new RegExp('(?:' + PX + ')\\s*=\\s*(' + PN + ')(?![\\d/%]| \\d|\\s*[+−×÷=])', 'g'))].map(m => parseNum(m[1])).pop();
    if (E != null && Number.isFinite(E) && !L[0].whole && !L[0].own && !L.some(o => o.n.concat(o.v).some(k => near(k, E)))) return null;
    if (own && !endsIn(own, L)) return null;                 // the parts miss the answer the tool's own plan ends with: keep that plan
    // the set-up without _p, the number line's saved plan for the whole problem
    const raw = JSON.parse(JSON.stringify(ctx.loaded, (k, v) => k === '_p' ? undefined : v)), nums = []; JSON.stringify(raw, (k, v) => { if (typeof v === 'number') nums.push(v); return v; });
    // the part the set-up was made for: its numbers are changed to each part's own
    const f = L.map(o => o.n.filter(v => nums.some(k => near(k, v))).length), j = f.indexOf(Math.max(...f)), A = L[j].n.concat(L[j].v);
    // (the number line's stops are made for one part: 65, 70, 100. Another part starts without them)
    for (const o of L) {
      const e = document.createElement('div'); e.innerHTML = `<div class="prompt">${esc(o.lead)}</div><div class="frame">${markFr(o.t)}</div><div class="answer">Answer: ${markFr(o.a)}</div>`; if (o.pw) e.dataset.pw = '1'; o.el = o.slide ? probEl() : e;
      const B = o.n.concat(o.v), swap = v => { const i = A.findIndex(a => near(a, v)); return i >= 0 && B[i] != null ? B[i] : v; };
      const as = o.n.length === L[j].n.length ? JSON.parse(JSON.stringify(raw, (k, v) => typeof v === 'number' ? swap(v) : v)) : raw;
      let r = [...(o.set || []).map(c => Object.assign({ k: ctx.key }, c))].concat(o.only ? [] : ctx.def.key === 'numberline' && o !== L[j] ? [{ k: ctx.key }, as, raw] : [as, raw, { k: ctx.key }]).map(c => () => planIn(ctx, o, c)).reduce((a, g) => { if (a) return a; const x = g(); return x && planHas(x.p, o) && (o.own || planTrue(x.p)) && planForm(x.p, o) && planShows(x.p, o) ? x : null; }, null);
      // no set-up of the slide fits this part: one made from its own sum (keyparts.js)
      if (!r && !o.slide && window.AwsajPartSets) for (const c of window.AwsajPartSets(ctx.def.key, o)) { const x = planIn(ctx, o, Object.assign({ k: ctx.key }, c)); if (x && planHas(x.p, o) && planTrue(x.p) && planForm(x.p, o)) { r = x; break; } }
      if (!r) return null;
      o.c = r.c;
    }
    return L;
  }
  const nextPartBtn = ctx => `<button type="button" class="dm-next" data-dm="part" data-i="${nextPart(ctx)}">${icon('fwd')}<span>Next: ${nextPart(ctx) + 1}</span></button>`;
  function setPart(ctx, i, keep) {
    const o = ctx.parts[i]; stopLoop(ctx); stopAnim(ctx); ctx.tr = null; ctx.stp = null; ctx.part = o; ctx.partI = i; ctx.sel = null; ctx._sideNo = null;
    inPart(o, () => { const s = fresh(ctx, ctx.def.init(o.c, ctx) || {}); ctx.loaded = ctx._pl = o.c; restore(ctx, JSON.parse(snap(s))); ctx.s.ink = []; ctx.start = snap(ctx.s); if (ctx.def.onReset) ctx.def.onReset(ctx); });
    replan(ctx, keep);
  }
  const partsHTML = ctx => ctx.parts && ctx.parts.length > 1 ? `<div class="wy-parts" role="group" aria-label="The parts of this problem">${ctx.parts.map((o, i) => `<button type="button" data-dm="part" data-i="${i}" aria-pressed="${i === ctx.partI}" aria-label="Part ${i + 1}: ${esc(o.x)}">${i + 1}</button>`).join('')}</div>` : '';
  // the end of a part: on to the next one
  const nextPart = ctx => ctx.parts && ctx.partI < ctx.parts.length - 1 ? ctx.partI + 1 : -1;
  // a step of the sheet's own steps with a picture: drawn in the tool's place (false: the tool draws itself)
  function ownPic(ctx) {
    const h = ctx.mode === 'show' && ctx.dplan && ctx.dplan.sheetOwn && ctx.stp && ctx.s.own; if (!h) return false;
    const b = ctx.v.box; b.innerHTML = h; const g = b.querySelector('svg'), w = g && g.viewBox.baseVal; if (!w || !w.width) return false;
    // a wide, low picture gets room above and below, so the words stay a good size
    const H = Math.max(w.height, w.width * 0.42), y = w.y - (H - w.height) / 2; g.setAttribute('viewBox', `${w.x} ${y} ${w.width} ${H}`);
    g.classList.add('dm-ownp'); ctx.W = w.width; ctx.H = H; fit(ctx); return true;
  }
  const one1 = t => typeof t === 'string' && /1(?:<\/[a-z]+>)? (?:equal )?(?:groups|rows|columns|plates|parts)\b/.test(t) ? t.replace(/\bare ((?:<[^>]+>)?1(?:<\/[a-z]+>)?) (equal )?(group|row|column|plate|part)s\b/g, 'is $1 $3').replace(/(?<![\d.,/×+−÷=-] ?)(?<![\d.,/]|of the )(1(?:<\/[a-z]+>)?) (equal )?(group|row|column|plate|part)s\b/g, '$1 $3') : t;
  function replan(ctx, keep) {
    stopAnim(ctx); if (ctx.tr) { ctx.tr = null; ctx.stp = null; }
    let p = null;
    if (ctx._pl !== ctx.loaded) { ctx.parts = ctx.part = null; ctx.partI = 0; }
    const own = before => { try { return ctx.loaded && window.AwsajSheetProblem && window.AwsajSheetShow ? window.AwsajSheetShow(ctx.def.key, ctx.loaded, before) : null; } catch (e) { return null; } };
    p = own(true);
    if (!p && ctx.def.demo && ctx.loaded) { try { p = inPart(ctx.part, () => ctx.def.demo(ctx, probInfo())); } catch (e) { p = null; } }
    // an MW4K sheet's problem that this tool has no Show me for: the sheet's own steps (lessons/sheet/steps.js)
    if (!(p && Array.isArray(p.steps) && p.steps.length)) p = own();
    ctx.dplan = p && Array.isArray(p.steps) && p.steps.length ? p : null;
    // set-up field ex: the problem has no numbers, so the steps use an example and say so. ex: { say: the first step's words, eq: [question, answer] } or 1
    const ex = ctx.dplan && ctx.loaded && ctx.loaded.ex;
    if (ex) {
      const z = p.steps[0], w = ex.say || z.say, D0 = p.steps.D0; p.steps = [Object.create(z, { say: { value: /^For example/.test(w) ? w : `<b>For example:</b> ${w}`, enumerable: true } })].concat(p.steps.slice(1)); if (D0) p.steps.D0 = D0;
      if (ex.eq) p.eq = d => `${window.AwsajTK.EQ.op(ex.eq[0])}${window.AwsajTK.EQ.a(ex.eq[1], d)}`;
    }
    // "1 equal groups", "1 groups of 4": one is one (the words may be made when they are read, so they are changed there)
    if (ctx.dplan) p.steps = Object.assign(p.steps.map(z => Object.create(z, { say: { get: () => slideWords(ctx, one1(z.say)), enumerable: true } })), p.steps.D0 ? { D0: p.steps.D0 } : null);
    // the part's closing line ("Yes. It makes 13.") goes after the answer, before Why; so does a Mastery story's ("The answer is
    // Hamad.", "0.6 = 6/10.") when the tool's own plan does not say the answer, or not who or what
    const fin = ctx.dplan && (ctx.part ? ctx.part.fin || verdictEnd(ctx, ctx.dplan) : storyEnd(ctx, ctx.dplan) || restEnd(ctx, ctx.dplan));
    if (fin) {
      const k = p.steps.length - 1, z = p.steps[k], f = ` <span class="dm-fin">${fin.replace(/(\d+)\/(\d+)/g, (m, n, d) => fracHTML(n, d))}</span>`, put = t => { const i = t.indexOf('<span class="dm-whyl">'); return i < 0 ? t + f : t.slice(0, i) + f + t.slice(i); };
      p.steps[k] = Object.create(z, { say: { get: () => put(z.say), enumerable: true } });      // the fraction tools' words are made when they are read
    }
    if (ctx.def.demo && ctx.loaded && ctx._pl !== ctx.loaded) {
      ctx._pl = ctx.loaded; let L = null; try { L = partsOf(ctx, ctx.dplan); } catch (e) { L = null; }
      if (L) { ctx.parts = L; return setPart(ctx, 0, keep); }
      if (!ctx.dplan && moreOf(ctx)) return replan(ctx, keep);
    }
    if (!ctx.dplan) { if (ctx.mode === 'show') { ctx.stp = null; } ctx.mode = 'try'; return; }
    // a press on Load in Try it stays in Try it (the class works on the problem); opening the tool starts on Show me
    ctx.mode = keep && ctx.mode === 'try' ? 'try' : LS.get(K_PREF + 'mode', 'show') === 'try' ? 'try' : 'show';
    if (ctx.mode === 'show') startDemo(ctx, 1, true); else if (guided(ctx)) startTry(ctx, 0, true);
  }
  /* the slide's colors in the tool (tk/slidecolors.js): the first draw of a problem looks at each step's picture without showing it */
  const slideWords = (ctx, h) => ctx.sl ? window.AwsajSlide.words(ctx, h) : h;
  function learnSlide(ctx) {
    const S = window.AwsajSlide, key = ctx.dplan || ctx.loaded; if (!S || !key || ctx._slk === key || !ctx.v.host.clientWidth) return; ctx._slk = key;
    const was = snap(ctx.s), st = ctx.stp, i = st && st.i, show = ctx.mode === 'show' && st && st.demo && st.list && !ctx.dplan.sheetOwn, an = ctx._anim, rev = ctx._hid;
    try { S.learn(ctx, look => {
      const n = show ? st.list.length : 0; for (let k = 0; k <= n; k += Math.max(1, Math.ceil(n / 8))) { if (show) goStepQuiet(ctx, k); inPart(ctx.part, () => ctx.def.draw(ctx)); look(); }
    }); } catch (e) { ctx.sl = null; }
    if (show) goStepQuiet(ctx, i); restore(ctx, JSON.parse(was)); ctx._anim = an; ctx._hid = rev; ctx.minFs = 0;
  }
  function startDemo(ctx, i, quiet) {
    const p = ctx.dplan; if (!p) return;
    stopLoop(ctx);
    if (!ctx.stp || !ctx.stp.demo) ctx.stp = { base: ctx.start || snap(ctx.s), list: p.steps, i: 0, play: false, looped: false, t: 0, demo: true };
    if (!quiet) goDemo(ctx, i); else { ctx.stp.i = 0; goStepQuiet(ctx, i); }
  }
  /* Ask, answer, why (Tim, 23 Dec: "dont give answers all at once"; findings: Show me and Steps audit). A step that works a
     number out asks it first (its own words with ? for the number, over the picture of the step before); the next press plays
     the motion and only then writes the number; after the answer one more press gives Why and Class echo, in full size.
     st.i still counts whole steps: st.ask = step i + 1 is asked, st.wait = its motion is playing, st.why = the end is on show.
     window.AWSAJ_ASK_OFF: one press a step (checks), as in the Steps. */
  const askOff = () => !!window.AWSAJ_ASK_OFF;
  function askStep(ctx, k) {
    const p = ctx.dplan, st = p && p.steps[k]; if (!st || !k || askOff() || st.noAsk) return '';
    const M = ctx._ask && ctx._ask.p === p ? ctx._ask.m : (ctx._ask = { p, m: {} }).m; if (k in M) return M[k];
    if (p.sheetOwn) return (M[k] = st.ask || '');
    const last = k === p.steps.length - 1; let t = null; try { t = taskOf(ctx, k, true); } catch (e) { t = null; }
    if (!t || !t.slots.length || (!last && !t.eq)) {
      // "How many 6s in 12? 2.": the step's own question first
      const q = endOf(String(st.say))[0].match(/^([^?]{3,120}\?)(?:<\/[a-z]+>)*(?:\s|<br>)+\S/); if (!q) return (M[k] = '');
      const d = document.createElement('div'); d.innerHTML = q[1]; return (M[k] = d.innerHTML);
    }
    // the words up to the end of the line that asks: what comes after it would say more than the question
    let h = t.html; const i = h.indexOf('data-slot'), e = h.indexOf('<br>', i); if (e > 0) h = h.slice(0, e);
    h = hideSaid(h, t.slots, String(inPart(ctx.part, probInfo).text || ''));
    return (M[k] = h.replace(/<span data-slot="\d+"><\/span>/g, '<b class="dm-q">?</b>'));
  }
  /* The question must not say its own answer (audit 06-R2: "3 of the 4 equal parts are shaded: ?", "3 + 2 = 5. 3/7 + 2/7 = ?").
     taskOf keeps a number the class has met before; here it is a ? too where the words use it as the answer: a sum's result, the
     parts counted, the last number of a skip count, the jumps counted. A number in a sum (6 − 0 = ?) stays, and so does
     "The last number is 5. There are ?": to say how many after a count is the thing to learn in Pre-K. */
  const FRW = '(?:hal(?:f|ves)|thirds?|fourths?|quarters?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|elevenths?|twelfths?|[a-z]+teenths?|[a-z]+tieths?|hundredths?)';
  const SAID_AFTER = new RegExp('^ (?:(?:more )?jumps?\\b|of (?:the )?[\\d▢]+ (?:equal parts|cubes|is\\b|are shaded))'), SAID_FR = new RegExp('^ ' + FRW + '\\b');
  function hideSaid(html, slots, prob) {
    // "12 is greater than 6: 12 ? 6": the word is the sign
    if (slots.some(s => s.opts && s.opts.includes('<'))) html = html.replace(/([\d.,]*\d) is (greater|less|more) than ([\d.,]*\d)(?=(?:<[^>]*>)*[:.] (?:<[^>]*>|So |\s)*\1(?:<[^>]*>|\s)*<span data-slot="\d+"><\/span>(?:<[^>]*>|\s)*\3(?![\d]|[.,]\d))/g, '$1 is <b class="dm-q">?</b> than $3');
    const V = new Set(slots.filter(s => !s.opts && !s.say).map(s => s.a)); if (!V.size) return html;
    const el = document.createElement('div'); el.innerHTML = html;
    const parts = []; let full = '';
    const walk = n => n.childNodes.forEach(c => {
      if (c.nodeType === 3) { const x = c.textContent.replace(/\s/g, ' '); parts.push([c, full.length]); full += x; } else if (c.nodeType !== 1) return;
      else if (c.matches('[data-slot]')) full += '▢'; else if (c.matches('.fr')) full += c.querySelector('[data-slot]') ? '▢' : '¤'; else walk(c);
    });
    walk(el);
    const first = full.indexOf('▢'), given = new Set(prob.match(NUMT) || []), hasFr = !!el.querySelector('.fr [data-slot]') || new RegExp('▢ ' + FRW).test(full);
    const says = (m, i) => {
      const was = full.slice(0, i), then = full.slice(i + m.length);
      if (/[+−×÷/]\s*$/.test(was) || /^(?:\/| ?(?:[a-z]+ ?)?[+−×÷=])/i.test(then)) return false;           // a number in the sum, or a part of 1/9
      const eq = was.match(/([^.:;=]*)=\s*(?:QR )?$/); if (eq) return !eq[1].includes('▢');              // the result (5 × ? = 50 keeps its 50)
      if (SAID_AFTER.test(then)) return true;
      if (hasFr && (/(?:^|[ :])[\d▢]+ of (?:the )?$/.test(was) && /^ (?:equal parts|are shaded)/.test(then) || /\bparts? of $/.test(was) || /^ parts? of [\d▢]/.test(then))) return true;
      if (hasFr && SAID_FR.test(then) && !/take away $/i.test(was)) return true;
      if (/\b(?:ends|meet) at $/.test(was)) return !was.includes('▢');
      const L = was.match(/(\d+), (\d+), $/); if (L && !/^(?:,| …| or\b)/.test(then) && !/factor|greatest/i.test(full)) { const d = L[2] - L[1]; return d > 1 && +m.replace(/,/g, '') - L[2] === d; }
      const J = was.match(/(\d+), (\d+) … $/); if (J) { const d = J[2] - J[1]; return d > 1 && !((+m.replace(/,/g, '') - J[2]) % d); }      // 9, 18, 27 … 90
      return i > first && !given.has(m);
    };
    parts.forEach(([c, at]) => {
      const x = c.textContent; let out = '', last = 0;
      x.replace(NUMT, (m, i) => { if (V.has(m) && says(m, at + i)) { out += esc(x.slice(last, i)) + '<b class="dm-q">?</b>'; last = i + m.length; } return m; });
      if (last) { const s = document.createElement('span'); s.innerHTML = out + esc(x.slice(last)); c.replaceWith(...s.childNodes); }
    });
    return el.innerHTML;
  }
  const endOf = say => { const i = String(say).search(/<span class="dm-(?:whyl|echo)">/); return i < 0 || askOff() ? [say, ''] : [say.slice(0, i), say.slice(i)]; };
  function clearPh(st) { st.ask = st.wait = st.why = false; clearTimeout(st.wt); }
  // one press of Next step: the question, or the step (its motion first), or the end
  function advance(ctx) {
    const st = ctx.stp, n = st.list.length; if (!st) return;
    if (st.wait) { stopAnim(ctx); st.wait = false; clearTimeout(st.wt); ctx.draw(); return; }
    if (st.i >= n) { if (!st.why && endOf(st.list[n - 1].say)[1]) { st.why = true; ctx.draw(); } return; }
    if (!st.ask && askStep(ctx, st.i)) { st.ask = true; stopAnim(ctx); ctx.draw(); return; }
    goDemo(ctx, st.i + 1, st.ask);
  }
  // goStep without drawing (mount and load draw once after)
  function goStepQuiet(ctx, i) {
    const st = ctx.stp, n = st.list.length; i = clamp(i, 0, n);
    restore(ctx, JSON.parse(st.base)); ctx.s.ink = ctx.s.ink || [];
    for (let k = 0; k < i; k++) { const f = st.list[k].run; if (f) { try { f(ctx.s); } catch (e) { /* */ } } }
    if (i === n) { ctx.s.revBefore = Object.assign({}, ctx.s.rev); ctx.s.all = true; if (ctx.def.answer) ctx.def.answer(ctx, true); } else ctx.s.all = false;
    st.i = i; ctx.stepI = i; clearPh(st);
  }
  function goDemo(ctx, i, asked) {
    const st = ctx.stp; if (!st) return;
    stopAnim(ctx);
    const fwd = i === st.i + 1, step = st.list[i - 1];
    if (fwd && step && step.anim && !RM()) ctx._anim = ctx._animF = () => { ctx._animT = performance.now(); ctx.hop = step.anim(ctx) || null; };
    clearPh(st); st.wait = !!(ctx._anim && (asked || i === st.list.length) && !askOff() && !ctx.tr);
    goStep(ctx, i);
    if (st.wait) {
      const ms = ctx.hop && ctx.hop.ms > 250 ? Math.min(ctx.hop.ms, 12000) : 0, done = () => { if (ctx.stp !== st || !st.wait) return; st.wait = false; if (ctx.root.isConnected) paintDemo(ctx); fit(ctx); };
      if (ms) st.wt = setTimeout(done, ms + 150); else done();
    }
  }
  // Play steps in Show me (Tim, 12 Dec): the steps go on by themselves, a step with a hop gets time to finish; it stops at
  // the answer, and any other tap stops it
  function demoPlay(ctx) {
    const st = ctx.stp; if (!st) return;
    ctx.allOn = false; clearTimeout(st.t); st.play = true;
    if (st.i >= st.list.length) { restore(ctx, JSON.parse(st.base)); st.i = 0; }
    const tick = () => {
      if (!LIVE.has(ctx) || !ctx.root.isConnected || ctx.stp !== st || !st.play || ctx.mode !== 'show') return;
      advance(ctx); const end = st.i >= st.list.length;
      if (end && (st.why || !endOf(st.list[st.i - 1].say)[1])) { st.play = false; return paintDemo(ctx); }
      const nx = st.list[st.i], ms = st.ask ? playWait() * 1000 : nx && nx.anim && !RM() ? TKX.demoHopMs : TKX.demoMs;
      st.t = setTimeout(tick, Math.max(ms, ctx.hop && ctx.hop.ms ? ctx.hop.ms + 1500 : 0));   // a long motion ends, then time to read
    };
    if (st.i === 0) tick(); else { paintDemo(ctx); st.t = setTimeout(tick, 400); }
  }
  // the room changed while a step was moving (its words made the step card taller): the new drawing moves from the start too
  function animAgain(ctx) {
    const h = ctx.hop, f = ctx._animF; if (!h || !f || performance.now() - ctx._animT > (h.ms || 1200)) return;
    if (h.stop) { try { h.stop(); } catch (e) { /* */ } } ctx.hop = null; ctx._anim = f;
  }
  function stopAnim(ctx) { ctx._anim = null; if (ctx.hop && ctx.hop.stop) { try { ctx.hop.stop(); } catch (e) { /* */ } } ctx.hop = null; }
  // def.blocksMode (Move blocks in base10_move.js): one more way to use the tool, with its own button beside the switch. It is not kept as
  // the tool's usual mode, and Undo stays inside it
  function setMode(ctx, m) {
    const mv = m === 'move' && ctx.def.blocksMode, off = ctx.def.blocksMode && ctx.def.blocksMode.on(ctx);
    if (!ctx.dplan || mv) m = 'try';
    if (!mv) LS.set(K_PREF + 'mode', m);
    stopAnim(ctx);
    if (ctx.stp) stopLoop(ctx);
    if (ctx.tr) { const st = ctx.stp; ctx.tr = null; ctx.stp = null; restore(ctx, JSON.parse(st.base)); }
    if (mv || off) ctx.hist = [];
    if (off) ctx.def.blocksMode.stop(ctx);
    if (mv) { if (ctx.dplan) restore(ctx, JSON.parse(ctx.start)); ctx.stp = null; ctx.allOn = false; ctx.mode = 'try'; ctx.s.all = false; mv.start(ctx); return ctx.draw(); }
    if (m === 'show') { ctx.mode = 'show'; ctx.stp = null; ctx.allOn = false; restore(ctx, JSON.parse(ctx.start)); startDemo(ctx, 1); return; }
    if (guided(ctx)) { ctx.stp = null; restore(ctx, JSON.parse(ctx.start)); return startTry(ctx, 0); }
    ctx.mode = 'try'; leaveSteps(ctx, true); ctx.s.all = false; ctx.draw();
  }
  function paintDemo(ctx) {
    const { v } = ctx, p = ctx.dplan;
    // Show me needs its steps: a move on the picture leaves them (ctx.act), which is Try it
    if (ctx.mode === 'show' && !(ctx.stp && ctx.stp.demo)) ctx.mode = 'try';
    const show = !!p && (ctx.mode === 'show' || !!ctx.tr), st = ctx.stp, n = show ? st.list.length : 0, i = show ? st.i : 0;
    ctx.root.classList.toggle('wy-dmon', show);
    ctx.root.classList.toggle('wy-hasdm', !!p);
    const sw = swapHTML(swapOf(ctx)) + moveHTML(ctx);      // (with Show me: the third button of its switch)
    v.mrow.hidden = !p && !sw; v.dm.hidden = !show;
    v.mrow.classList.toggle('wy-mrow-sw', !p && !!sw);
    v.bar.hidden = show; ctx.v.vals.parentNode.hidden = show;
    if (!p) { v.mrow.innerHTML = sw; v.dm.innerHTML = ''; return; }
    const askH = show && !ctx.tr && (st.ask || st.wait) ? askStep(ctx, st.ask ? i : i - 1) : '';
    let eq = p.eq ? slideWords(ctx, p.eq(show ? i >= n && !(st.wait && !ctx.tr) : !!(ctx.s.all || ctx.s.right))) : '';
    if (askH && (st.ask ? i + 1 : i) >= n) eq = String(eq).replace(/(<span class="eq-box"[^>]*>)(<\/span>)/, '$1<b class="dm-q">?</b>$2');
    v.mrow.innerHTML = partsHTML(ctx) + `<div class="wy-eqn">${eq || ''}</div>` +
      `<div class="wy-mode" role="group" aria-label="Show me or try it"><button type="button" data-mode="show" aria-pressed="${show && !ctx.tr}">${icon('play')}<span>Show me</span></button>` +
      `<button type="button" data-mode="try" aria-pressed="${(!show || !!ctx.tr) && !(ctx.def.blocksMode && ctx.def.blocksMode.on(ctx))}"><span>Try it</span></button>${moveHTML(ctx, true)}</div>` + swapHTML(swapOf(ctx)) +
      (show ? `<button type="button" class="wy-mi" data-dm="fb" title="Feedback on this tool" aria-label="Feedback on this tool">${icon('chat')}</button>` +
        `<button type="button" class="wy-mi" data-dm="gear" title="More: pen, bigger writing, help" aria-label="More">${icon('settings')}</button>` : '') +
      // plan.hint: one short line on what to try (Try it only), e.g. "Drag counters into the two parts."
      (!show && p.hint ? `<div class="wy-hint">${icon('hand') || ''}<span>${p.hint}</span></div>` : '');
    if (!show) { v.dm.innerHTML = ''; return; }
    ctx.root.classList.toggle('wy-tr', !!ctx.tr);
    if (ctx.tr) {
      v.dm.innerHTML = tryHTML(ctx);
      // the last step's number shows in the sum's answer box as it is written
      const t = ctx.tr, b = v.mrow.querySelectorAll('.eq-box'); if (!t.done && t.k === n - 1 && b.length === 1 && t.slots.length === 1 && t.slots[0].v && !t.slots[0].own) { b[0].textContent = t.slots[0].v; b[0].classList.add('wr'); }
      fit(ctx);      // the card grew or shrank: the picture keeps to the room that is left
      return;
    }
    if (ctx.allOn) {
      v.dm.innerHTML = `<ol class="dm-all">${st.list.map((x, k) => `<li><button type="button" data-dm="go" data-i="${k + 1}" class="${k + 1 === i ? 'on' : ''}${k + 1 === n ? ' ans' : ''}"><span class="dm-n">${k + 1}</span><span class="dm-t">${x.say}</span></button></li>`).join('')}</ol>` +
        `<div class="dm-nav"><button type="button" class="dm-back" data-dm="allx" aria-label="Back to one step at a time">${icon('back')}<span>One step</span></button><button type="button" class="dm-next" data-dm="replay" aria-label="Show me again">${icon('reset')}<span>Again</span></button></div>`;
      fit(ctx);
      return;
    }
    const step = st.list[i - 1] || { say: '' }, [say, end] = endOf(step.say), asks = !!askH, last = i >= n && !st.wait && (st.why || !end), num = st.ask ? i + 1 : i;
    v.dm.innerHTML = `<div class="dm-card${asks ? ' ask' : i >= n && !st.wait ? ' ans' : ''}${st.why ? ' why' : ''}" aria-live="polite"><span class="dm-n">${st.why ? icon('check') : num}</span><span class="dm-t">${asks ? askH : st.why ? end : i >= n ? say : step.say}</span></div>` +
      (p.opt ? `<button type="button" class="dm-opt" data-dm="opt" aria-pressed="${!!p.opt.on}">${esc(p.opt.label)}</button>` : '') +
      `<div class="dm-nav"><button type="button" class="dm-back" data-dm="back" aria-label="Back a step"${i <= 1 && !st.ask ? ' disabled' : ''}>${icon('back')}</button>` +
      // the last step: All steps sits where Play steps was (17 Dec: three buttons in one row squeezed the card and the
      // picture to a sliver in the side panel)
      (last ? '' : `<span class="dm-dots" aria-label="Step ${num} of ${n}">${st.list.map((_, k) => `<i class="${k < i ? 'on' : ''}"></i>`).join('')}</span>`) +
      (last && nextPart(ctx) >= 0 ? nextPartBtn(ctx) : `<button type="button" class="dm-next" data-dm="${last ? 'replay' : 'next'}" aria-label="${last ? 'Show me again' : 'Next step'}">${icon(last ? 'reset' : 'fwd')}<span>${last ? 'Again' : 'Next step'}</span></button>`) + '</div>' +
      (last ? `<button type="button" class="dm-play dm-allb" data-dm="all">${icon('list-ordered')}<span>All steps</span></button>` : `<button type="button" class="dm-play" data-dm="dplay" aria-pressed="${!!st.play}">${icon(st.play ? 'pause' : 'play')}<span>${st.play ? 'Pause' : 'Play steps'}</span></button>`);
    wordsFit(ctx);
  }
  /* the step's words, as big as their card allows (Tim, 24 Dec: "a bit small in the tool at the bottom"): the card is as tall as
     the buttons beside it, so a short step had tiny words over empty room. The size grows from the one in tk.css up to WORDS px
     (more with A+), only while the card, the buttons and the picture all keep the room they had; a long step stays as it was. */
  const WORDS = 30;
  function wordsFit(ctx) {
    const { dm, host } = ctx.v, c = dm.querySelector(':scope > .dm-card'), t = c && c.querySelector(':scope > .dm-t'); if (!t) return;
    t.style.fontSize = c.style.maxHeight = c.style.overflowY = ''; if (dm.hidden || !c.offsetHeight) return;
    const over = e => Math.max(0, e.scrollHeight - e.clientHeight), wide = e => Math.max(0, e.scrollWidth - e.clientWidth);
    const at = () => [dm.offsetHeight, host.clientHeight], was = at(), base = Math.round(parseFloat(getComputedStyle(t).fontSize)), top = Math.round(WORDS * Math.max(1, ctx.z || 1));
    // a long step in a short window: it scrolls inside its card, so the buttons stay in sight (26 Dec)
    if (over(dm) > 1 && !ctx.tr) { c.style.maxHeight = Math.max(72, c.offsetHeight - over(dm)) + 'px'; c.style.overflowY = 'auto'; }
    if (over(dm) > 1 || over(c) > 1 || wide(c) > 1) return;
    const fits = px => { t.style.fontSize = px + 'px'; const now = at(); return Math.abs(now[0] - was[0]) < 1 && Math.abs(now[1] - was[1]) < 1 && over(dm) <= 1 && over(c) <= 1 && wide(c) <= 1 && wide(t) <= 1; };
    let lo = base, hi = top;
    while (lo < hi) { const m = Math.ceil((lo + hi) / 2); if (fits(m)) lo = m; else hi = m - 1; }
    t.style.fontSize = lo > base ? lo + 'px' : '';
  }
  /* All steps (Tim, 26 Dec: the picture lay over the steps and the buttons fell off the bottom): the picture, the list and the two
     buttons share the room. The words start big and get smaller until every step shows; the list goes under the picture or beside it,
     whichever leaves the bigger picture. When even small words do not fit, only the list scrolls. */
  const ALL_PX = [22, 20, 18, 16, 15.9];      // the last one: the same words with less room around them (wy-alltight)
  function allFit(ctx, all) {
    const { dm, host } = ctx.v, r = ctx.root, main = host.parentNode, z = ctx.z || 1;
    const set = (beside, px, pic) => { r.classList.toggle('wy-allside', beside); r.classList.toggle('wy-alltight', px < 16); r.style.setProperty('--allpx', Math.round(px * Math.max(1, z)) + 'px'); r.style.setProperty('--allpic', Math.round(pic) + 'px'); };
    if (!all) { ctx._all = ''; r.classList.remove('wy-allside', 'wy-alltight'); return; }
    const ol = dm.querySelector('.dm-all'), nav = dm.querySelector('.dm-nav'), cs = getComputedStyle(main);
    const W = main.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight), H = main.clientHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom);
    if (!ol || !nav || W <= 0 || H <= 0) return;
    // chosen once for each room: a picture drawn to fit its room would change the choice again and again
    const key = [Math.round(W), Math.round(H), z, ol.textContent.length].join('|'); if (ctx._all === key) return;
    ctx._all = key;
    const head = HH(ctx), ar = ctx.W > 0 && ctx.H > 0 ? ctx.W / ctx.H : 1.6, wOf = (w, h) => Math.max(0, Math.min(w, (h - head) * ar));
    const stack = r.classList.contains('dmstack'), sides = !stack ? [true] : r.classList.contains('narrow') ? [false] : [false, true], best = wOf(W, H);
    let pick = null;
    for (const px of ALL_PX) {
      for (const beside of sides) {
        set(beside, px, 0);
        const need = [...ol.children].reduce((a, li) => a + li.offsetHeight + 6, 0) + nav.offsetHeight + 16;
        const pic = beside ? wOf(W - dm.offsetWidth - 14, H) : wOf(W, H - need - 16 - (ctx._hang || 0));
        if (need <= H && pic >= best * 0.45 && (!pick || pic > pick.pic)) pick = { beside, px, pic };
      }
      if (pick) break;
    }
    if (!pick) {
      const px = ALL_PX[ALL_PX.length - 1], under = wOf(W, H * 0.42);
      set(true, px, 0); const by = sides.includes(true) ? wOf(W - dm.offsetWidth - 14, H) : 0;
      pick = { beside: !sides.includes(false) || by >= under, px, pic: under };
    }
    set(pick.beside, pick.px, pick.beside ? 0 : H * 0.42 < pick.pic / ar + head ? H * 0.42 : pick.pic / ar + head);
  }
  // side panel, Show me: a long equation is written smaller so it stays on one line beside the switch
  function eqFit(ctx) {
    const e = ctx.v.mrow.querySelector('.wy-eqn'); if (!e) return;
    const m = ctx.v.mrow.classList; m.remove('wy-eqrow', 'wy-eqwrap');
    e.style.removeProperty('--eqs'); const r = ctx.root.classList;
    if (!e.firstChild || !r.contains('wy-dmon') || !r.contains('dmstack') || r.contains('narrow') || !e.clientWidth) return;
    e.style.justifyContent = 'flex-start';
    // the boxes' own edges do not get smaller, so it may take a second and third try
    const small = lo => { for (let i = 0, z = 1; i < 4 && e.scrollWidth > e.clientWidth && z > lo; i++) { z = Math.max(lo, z * e.clientWidth / e.scrollWidth * 0.94); e.style.setProperty('--eqs', z.toFixed(3)); } return e.scrollWidth <= e.clientWidth; };
    // still too long at the smallest size: its ends were cut off (27 Dec). It gets the first row to itself, the buttons the second, in letters a
    // class can read (smd.js made them small to fit on one line); the longest ones go on to a second line there, at a ";" when they have one
    const sm = e.querySelector('.sm-eq'), was = sm && (sm.dataset.fs || (sm.dataset.fs = sm.style.fontSize)); if (sm) sm.style.fontSize = was;
    if (!small(0.55)) {
      m.add('wy-eqrow'); e.style.removeProperty('--eqs'); if (sm) sm.style.fontSize = Math.max(0.8, parseFloat(was)) + 'em';
      if (!small(sm ? 0.8 : 0.62)) {
        m.add('wy-eqwrap'); e.style.setProperty('--eqs', '0.85'); if (sm) sm.style.fontSize = '1em';
        if (sm && !sm.querySelector('.eq-brk')) sm.querySelectorAll('.eq-w').forEach(w => { const x = w.textContent, at = x.indexOf(';'); if (at < 0 || w.children.length) return;
          const b = document.createElement('i'); b.className = 'eq-brk'; w.after(b); w.textContent = x.slice(0, at + 1).trim(); const r = x.slice(at + 1).trim(); if (r) { const s = document.createElement('span'); s.className = 'eq-w'; s.textContent = r; b.after(s); } });
      }
    }
    e.style.justifyContent = '';
  }
  /* the same number in a sister tool (Tim, 21 Dec: Base-ten blocks <-> Place value chart counters, "maybe it should be its
     own tool?"): def.swap(ctx) -> { k, label, title, ic, cfg } or null. One small button in the switch row; it opens that
     tool with the number on show (not the problem's set-up), in this tool's place */
  function swapOf(ctx) { let w = null; try { w = ctx.def.swap ? ctx.def.swap(ctx) : null; } catch (e) { w = null; } return w && w.k && DEFS[w.k] ? w : null; }
  const SWAP_IC = {
    counters: '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" aria-hidden="true"><circle cx="7" cy="7.5" r="4"/><circle cx="17" cy="7.5" r="4"/><circle cx="12" cy="17" r="4"/></svg>',
    blocks: '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="5" height="18"/><path d="M3 9h5M3 15h5"/><rect x="12" y="11" width="9" height="10"/></svg>' };
  const swapHTML = w => w ? `<button type="button" class="wy-swap" data-swap="${esc(w.k)}" title="${esc(w.title || w.label)}" aria-label="${esc(w.title || w.label)}">${SWAP_IC[w.ic] || icon(w.ic || 'grid-3x3')}<span>${esc(w.label)}</span></button>` : '';
  const moveHTML = (ctx, seg) => { const d = ctx.def.blocksMode; return d ? `<button type="button" class="${seg ? '' : 'wy-swap '}wy-mv" data-mv="1" aria-pressed="${!!d.on(ctx)}" title="${esc(d.title)}" aria-label="${esc(d.title)}">${icon('hand')}<span>${esc(d.label.split(' ')[0])}<span class="mv-w"> ${esc(d.label.split(' ').slice(1).join(' '))}</span></span></button>` : ''; };
  function doSwap(ctx) {
    const w = swapOf(ctx); if (!w) return;
    const cfg = Object.assign({ k: w.k }, w.cfg || {}, { _as: 1 }), A = window.AwsajAplus;
    stopLoop(ctx); stopAnim(ctx);
    if (ctx.win && ctx.win.isConnected) closeWin(ctx.win, false);
    if (A && A.openTool) A.openTool(cfg); else openWin(w.k, cfg);
  }
  function demoClick(ctx, e) {
    const b = e.target.closest && e.target.closest('button'); if (!b) return;
    if (b.dataset.swap) return doSwap(ctx);
    if (b.dataset.mv) return setMode(ctx, ctx.def.blocksMode.on(ctx) ? 'try' : 'move');
    if (b.dataset.mode) return setMode(ctx, b.dataset.mode);
    if (b.dataset.dm === 'part' && ctx.parts) { setPart(ctx, +b.dataset.i, true); return ctx.draw(); }
    const t = b.dataset.dm, st = ctx.stp; if (!t) return;
    if (tryClick(ctx, t, b)) return;
    if (t === 'fb') return feedback(ctx, b);
    if (t === 'gear') return gear(ctx);
    if (!st) return;
    if (t === 'dplay') { if (st.play) { stopLoop(ctx); return paintDemo(ctx); } return demoPlay(ctx); }
    stopLoop(ctx);
    if (t === 'next') return askOff() ? goDemo(ctx, st.i + 1) : advance(ctx);
    if (t === 'back') { if (st.why || st.ask) { clearPh(st); stopAnim(ctx); return ctx.draw(); } return goDemo(ctx, st.i - 1); }
    if (t === 'replay') { ctx.allOn = false; restore(ctx, JSON.parse(st.base)); st.i = 0; return goDemo(ctx, 1); }
    if (t === 'all') { ctx.allOn = true; return paintDemo(ctx); }
    if (t === 'allx') { ctx.allOn = false; paintDemo(ctx); return fit(ctx); }
    if (t === 'go') { ctx.allOn = false; return goDemo(ctx, +b.dataset.i); }
    if (t === 'opt' && ctx.dplan.opt) { const p = ctx.dplan; p.opt.set(!p.opt.on); const k = st.i; ctx.stp = null; replan(ctx); if (ctx.stp) goDemo(ctx, Math.min(k, ctx.stp.list.length)); else ctx.draw(); }
  }
  /* ---------------- Try it, one step at a time (Tim, 23 Dec: "A: one step at a time"; mockup tools-fit-22dec/24-try-it-mockup-1.png).
     The student works through the same steps as Show me. Each step is one short task with Check after it: "Not yet" and a
     hint (never the answer), then "Right!" and the step's own picture. The numbers go in on the keypad in the card.
     Every tool with a Show me plan has this with no code of its own: the step's words, with the number it works out left as a
     box (taskOf). A step may bring its own task instead:
       step.try = { ask, move, start(S, ctx), check(S, ctx), hint } or a function (ctx) that gives one, or false (just read it)
         ask    html; [[30]] is a box the student fills (30 = the right number), [[True|False:False]] is a choice
         move   true: the student works on the picture (the tool's own touch: mode 'try'); start(S, ctx) sets the picture up
                for it (S = the state after the steps before), check(S, ctx) gives true, or a short hint (html) when it is not right yet
         hint   the words after "Not yet." for a wrong number (else: too big / too small)
     def.ownTry = true: the tool has its own Try it with its own checks. More > "Use the tool freely" is the open tool. */
  const NUMT = /−?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?::\d\d)?/g;
  const nval = t => { t = String(t).replace(/[−–]/g, '-').replace(/,/g, '').trim(); return /^-?(\d+\.?\d*|\.\d+)$/.test(t) ? parseFloat(t) : t; };
  // tools whose own Try it is already hands-on (drag, sort, fold, trace) and says right or not yet
  const OWN_TRY = ['sequencecards', 'symmetry', 'tangram', 'topview', 'thermometer', 'rodtrain', 'numeralwrite', 'picturegraph'];
  const ownTry = (def, pl) => !(pl && pl.guide) && (!!def.ownTry || OWN_TRY.includes(def.key));      // plan.guide: this plan's steps make the Try it, also in a tool with its own
  const guided = ctx => !!(ctx.dplan && !ctx.dplan.sheetOwn && !ownTry(ctx.def, ctx.dplan) && !ctx.free && !LS.get(K_PREF + 'free', 0));
  const CHOICE = [[/^(true|false)$/i, ['True', 'False']], [/^(yes|no)$/i, ['Yes', 'No']], [/^[<>=]$/, ['<', '=', '>']], [/^(agree|disagree)$/i, ['Agree', 'Disagree']], [/^(odd|even)$/i, ['odd', 'even']],
    [/^(more|less)$/i, ['more', 'less']], [/^(greater|smaller)$/i, ['greater', 'smaller']], [/^(longer|shorter)$/i, ['longer', 'shorter']], [/^(heavier|lighter)$/i, ['heavier', 'lighter']]];
  function signSlot(a, w, seen, box) {
    if (!/^[^<>=+−×÷]*\d[^<>=+−×÷]*[<>][^<>=+−×÷]*\d[^<>=+−×÷]*$/.test(w) || a.querySelector('.fr') || (w.match(NUMT) || []).some(m => !seen.has(m))) return false;
    const T = []; (function walk(n) { n.childNodes.forEach(c => c.nodeType === 3 ? T.push(c) : walk(c)); })(a);
    const c = T.find(x => /[<>]/.test(x.textContent)), g = c && c.textContent.match(/[<>]/), s = document.createElement('span'); if (!g) return false;
    s.innerHTML = esc(c.textContent.slice(0, g.index)) + box(g[0], { opts: ['<', '=', '>'], own: 1 }) + esc(c.textContent.slice(g.index + 1)); c.replaceWith(...s.childNodes); return true;
  }
  // a step's task: its words with the numbers it works out as boxes. { html, slots: [{ a, opts, say, v }], move, ... }; no slots and no move: read it
  function taskOf(ctx, k, plain0) {      // plain0: Show me's question, from the step's own words
    const p = ctx.dplan, st = p.steps[k], last = k === p.steps.length - 1, slots = [];
    let t = plain0 ? null : st.try; if (typeof t === 'function') { try { t = t(ctx); } catch (e) { t = null; } }
    const box = (a, o) => { const same = !(o && o.own) && slots.findIndex(s => s.a === a && !s.own); const i = same !== false && same >= 0 ? same : slots.push(Object.assign({ a, v: '' }, o)) - 1; return `<span data-slot="${i}"></span>`; };
    if (t && (t.ask || t.move)) {
      const html = slideWords(ctx, String(t.ask || '')).replace(/\[\[([^\]]+)\]\]/g, (m, x) => { const c = x.match(/^(.*\|.*):(.*)$/); return c ? box(c[2], { opts: c[1].split('|') }) : box(x); });
      return { k, html, slots, move: !!t.move, start: t.start, check: t.check, hint: t.hint };
    }
    const el = document.createElement('div'); el.innerHTML = st.say; el.querySelectorAll('.dm-whyl, .dm-echo, .dm-rhyme' + (plain0 ? ', .dm-fin' : '')).forEach(x => x.remove()); let eqR = false;
    if (t === false) return { k, html: st.say, slots };
    // what the class knows already: the problem's numbers and the steps before
    const plain = h => { const d = document.createElement('div'); d.innerHTML = h; d.querySelectorAll('.dm-whyl, .dm-echo').forEach(x => x.remove()); return d.textContent; };
    const seen = new Set((String(inPart(ctx.part, probInfo).text || '') + ' ' + p.steps.slice(0, k).map(x => plain(x.say)).join(' ')).replace(/[–-](?=\d)/g, '−').match(NUMT) || []);
    const walk = (n, f) => { [...n.childNodes].forEach(c => c.nodeType === 3 ? f(c) : walk(c, f)); };
    const fill = (node, one) => walk(node, tx => { const h = esc(tx.textContent).replace(NUMT, m => one(m, !!(tx.parentNode.closest && tx.parentNode.closest('.fr')))); if (/data-slot/.test(h)) { const s = document.createElement('span'); s.innerHTML = h; tx.replaceWith(...s.childNodes); } });
    const A = [...el.querySelectorAll('.dm-a, .eq-a')];
    if (A.length) {
      A.forEach(a => {
        const w = a.textContent.trim();
        // Show me: "7 < 10" with both numbers given asks for the sign, not for the numbers
        if (plain0 && signSlot(a, w, seen, box)) return;
        if (/\d/.test(w)) return fill(a, (m, fr) => slots.length < 6 || slots.some(s => s.a === m && !s.own) ? box(m, fr ? { own: 1 } : null) : m);
        const c = CHOICE.find(x => x[0].test(w)); if (slots.length >= 6) return;
        a.innerHTML = c ? box(c[1].find(o => o.toLowerCase() === w.toLowerCase()), { opts: c[1], own: 1 }) : box(w, { say: 1, own: 1 });
      });
      // the same answer said once more in plain words is a box too, unless the class was given that number
      const L = slots.filter(s => !s.opts && !s.say && !s.own && !seen.has(s.a)).map(s => s.a); if (L.length) fill(el, m => L.includes(m) ? box(m) : m);
    } else {
      // a middle step: a sum's result ("40 ÷ 10 = 4"), else a new number in one of the parts' colors
      const C = [...el.querySelectorAll('.dm-o, .dm-g, .dm-p, .dm-fb')], tx = el.textContent, r = tx.match(new RegExp('=\\s*(' + NUMT.source + ')(?!.*=)')), want = [];
      if (r && !(tx.match(new RegExp('=\\s*' + NUMT.source + '\\s*[+−×÷]')))) { want.push(r[1]); eqR = true; }
      else C.forEach(c => (c.textContent.match(NUMT) || []).forEach(m => { if (!seen.has(m) && !want.includes(m) && want.length < 2) want.push(m); }));
      if (want.length) { const C2 = r && want[0] === r[1] ? null : C; if (C2) C2.forEach(c => fill(c, m => want.includes(m) ? box(m) : m)); else { const all = []; walk(el, x => all.push(x)); let eq = false; all.forEach(x => { const i = x.textContent.lastIndexOf('='); const s = document.createElement('span'); const cut = i >= 0 ? i + 1 : eq ? 0 : -1; if (i >= 0) eq = true; if (cut < 0) return; let n = 0; s.innerHTML = esc(x.textContent.slice(0, cut)) + esc(x.textContent.slice(cut)).replace(NUMT, m => m === want[0] && !n++ ? box(m) : m); x.replaceWith(...s.childNodes); }); } }
    }
    return { k, html: slots.length ? el.innerHTML : st.say, slots, eq: eqR };
  }
  // step k + 1 as a task (k steps are done). A step with nothing to work out just shows, with Next
  function startTry(ctx, k, quiet) {
    const p = ctx.dplan; if (!p) return; stopLoop(ctx); stopAnim(ctx); k = clamp(k, 0, p.steps.length - 1);
    ctx.tr = null; ctx.allOn = false; ctx.mode = 'show';
    if (!ctx.stp || !ctx.stp.demo) { ctx.stp = { base: ctx.start || snap(ctx.s), list: p.steps, i: 0, play: false, looped: false, t: 0, demo: true }; }
    const t = taskOf(ctx, k), ask = t.slots.length || t.move, was = ctx.stp.i;
    if (!ask) { t.read = true; ctx.tr = t; if (quiet || was !== k) { goStepQuiet(ctx, k); if (quiet) { goStepQuiet(ctx, k + 1); return; } } return goDemo(ctx, k + 1); }
    if (was !== k || t.move || quiet || !k) goStepQuiet(ctx, k);
    ctx.tr = t; t.at = 0; t.tries = 0; ctx.hist.length = 0;
    if (t.move) { ctx.mode = 'try'; if (t.start) { try { t.start(ctx.s, ctx); } catch (e) { /* the picture as it is */ } } }
    if (!quiet) ctx.draw();
  }
  function tryDone(ctx, shown) { const t = ctx.tr; t.ok = !shown; t.done = true; t.msg = ''; ctx.mode = 'show'; ctx.stp.i = t.k; goStepQuiet(ctx, t.k); goDemo(ctx, t.k + 1); }
  function tryCheck(ctx) {
    const t = ctx.tr; if (!t || t.done) return;
    const no = (m, i) => { t.msg = slideWords(ctx, m); t.bad = true; if (i != null) t.at = i; paintDemo(ctx); };
    const e = t.slots.findIndex(s => !s.say && s.v === ''); if (e >= 0) { t.bad = false; t.msg = t.slots[e].opts ? 'Pick one.' : t.slots.length > 1 ? 'Fill every box.' : 'Write a number in the box.'; t.at = e; return paintDemo(ctx); }
    if (t.move) { let r = true; if (t.check) { try { r = t.check(ctx.s, ctx); } catch (x) { r = true; } } if (r !== true) { t.tries++; return no(r || t.hint || 'Look at the picture.'); } }
    t.slots.forEach(s => { s.bad = !s.say && nval(s.v) !== nval(s.a); });
    const b = t.slots.findIndex(s => s.bad);
    if (b >= 0) { t.tries++; const s = t.slots[b], x = nval(s.v), y = nval(s.a); return no(t.hint || (s.opts ? 'Look at the picture again.' : typeof x === 'number' && typeof y === 'number' && !s.own ? `${esc(s.v)} is too ${x > y ? 'big' : 'small'}. ${t.tries > 1 ? 'Count again on the picture.' : 'Look at the picture.'}` : 'Look at the orange box.'), b); }
    tryDone(ctx, !t.move && t.slots.length && t.slots.every(s => s.say));
  }
  function tryKey(ctx, v) {
    const t = ctx.tr; if (!t || t.done || !t.slots.length) return; const s = t.slots[t.at] || t.slots[0]; if (s.opts || s.say) return;
    if (s.bad || (s.again && v !== 'del')) { s.v = ''; s.bad = false; } s.again = false;      // a wrong number, or a box tapped again: the next key starts it over
    if (v === 'del') s.v = s.v.slice(0, -1); else if (v === '−') s.v = s.v[0] === '−' ? s.v.slice(1) : '−' + s.v; else if ((v === '.' || v === ':') && s.v.includes(v)) return; else if (s.v.length < 9) s.v += v;
    t.msg = ''; t.bad = false; paintDemo(ctx);
  }
  function tryHTML(ctx) {
    const t = ctx.tr, st = ctx.stp, n = st.list.length, last = t.k === n - 1, ask = !t.read && !t.done;
    let words = t.done || t.read ? st.list[t.k].say : t.html;
    if (ask) words = words.replace(/<span data-slot="(\d+)"><\/span>/g, (m, i) => { const s = t.slots[i]; return `<button type="button" class="tr-s${+i === t.at ? ' on' : ''}${s.bad ? ' bad' : ''}" data-dm="tslot" data-i="${i}" aria-label="Box${s.v ? ': ' + esc(s.v) : ''}">${s.v ? esc(/^\d{4,}$/.test(s.v) ? (+s.v).toLocaleString('en-US') : s.v) : s.say ? '?' : '&nbsp;'}</button>`; });
    const cur = ask && (t.slots[t.at] || t.slots[0]), A = t.slots.map(s => s.a).join(' ');
    const key = (v, h, l) => `<button type="button" data-dm="tkey" data-v="${v}" aria-label="${l || v}">${h || v}</button>`;
    const pad = !cur || cur.say ? '' : cur.opts ? `<div class="tr-pad tr-pick" role="group" aria-label="Pick one">${cur.opts.map(o => `<button type="button" data-dm="topt" data-v="${esc(o)}" aria-pressed="${cur.v === o}">${esc(o)}</button>`).join('')}</div>`
      : `<div class="tr-pad" role="group" aria-label="Number keys">${'1234567890'.split('').map(d => key(d)).join('')}${/\./.test(A) ? key('.', '.', 'point') : ''}${/:/.test(A) ? key(':', ':', 'colon') : ''}${/−/.test(A) ? key('−', '−', 'below zero') : ''}${key('del', '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.25" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-6-7z"/><path d="m12 9.5 5 5m0-5-5 5"/></svg>', 'Delete')}</div>`;
    const head = t.done && t.ok ? '<b class="tr-ok">Right!</b> ' : ask && !t.msg && t.slots.length && t.slots.every(s => s.say) ? '<span class="tr-msg">Say your answer. Then Check.</span>' : t.msg ? (t.bad ? `<span class="tr-msg"><b>Not yet.</b> ${t.msg}</span>` : `<span class="tr-msg">${t.msg}</span>`) : '';
    return `<div class="dm-card tr-card${ask && t.bad ? ' bad' : ''}${t.done || (t.read && last) ? ' ans' : ''}" aria-live="polite"><span class="dm-n">${t.done && t.ok ? icon('check') : t.k + 1}</span><span class="dm-t"><span class="tr-of">Step ${t.k + 1} of ${n}</span>${head}${words}</span></div>` + pad +
      `<div class="dm-nav"><button type="button" class="dm-back" data-dm="tback" aria-label="Back a step"${t.k < 1 ? ' disabled' : ''}>${icon('back')}</button>` +
      (ask ? `<button type="button" class="dm-next tr-check" data-dm="tcheck">${icon('check')}<span>Check</span></button>` : last && nextPart(ctx) >= 0 ? nextPartBtn(ctx) : last ? `<button type="button" class="dm-next" data-dm="tagain">${icon('reset')}<span>Again</span></button>` : `<button type="button" class="dm-next" data-dm="tnext">${icon('fwd')}<span>Next step</span></button>`) + '</div>' +
      (ask && t.tries > 1 ? `<button type="button" class="dm-play tr-show" data-dm="tshow">${icon('play')}<span>Show this step</span></button>` : '');
  }
  function tryClick(ctx, t, b) {
    const r = ctx.tr; if (!r) return false;
    if (t === 'tcheck') tryCheck(ctx); else if (t === 'tkey') tryKey(ctx, b.dataset.v); else if (t === 'tshow') tryDone(ctx, true);
    else if (t === 'tslot') { r.at = +b.dataset.i; const s = r.slots[r.at]; s.again = true; if (s.say) tryDone(ctx, true); else paintDemo(ctx); }
    else if (t === 'topt') { const s = r.slots[r.at]; s.v = b.dataset.v; s.bad = false; r.msg = ''; r.bad = false; const e = r.slots.findIndex(x => x.v === '' && !x.say); if (e >= 0) r.at = e; paintDemo(ctx); }
    else if (t === 'tnext') startTry(ctx, r.k + 1); else if (t === 'tback') startTry(ctx, r.k - 1); else if (t === 'tagain') startTry(ctx, 0); else return false;
    try { ctx.v.dm.focus({ preventScroll: true }); } catch (e) { /* */ } return true;
  }
  function tryType(ctx, e) {
    const t = ctx.tr; if (!t || e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key;
    if (t.done || t.read) return;
    if (/^[0-9.:]$/.test(k)) tryKey(ctx, k); else if (k === '-') tryKey(ctx, '−'); else if (k === 'Backspace') tryKey(ctx, 'del'); else if (k === 'Enter' && !(e.target.closest && e.target.closest('button'))) tryCheck(ctx); else return;
    e.preventDefault(); e.stopPropagation(); try { ctx.v.dm.focus({ preventScroll: true }); } catch (x) { /* */ }
  }
  // the equation strip's parts: a given number (yellow), the answer box (empty, or the answer in blue), the sign
  const EQ = {
    g: x => `<span class="eq-g">${esc(x)}</span>`,
    a: (x, on) => on ? `<span class="eq-a">${esc(x)}</span>` : `<span class="eq-box" aria-label="the answer"></span>`,
    op: o => `<span class="eq-op">${o === '-' ? '−' : o === '*' ? '×' : o === '/' ? '÷' : o}</span>`,
    // the end of a Show me (Tim, 11 Dec): a Why line (why the answer is right) and a Class echo line (short, numbers bold blue)
    why: x => `<span class="dm-whyl"><span class="dm-tag dm-why-t">Why?</span> ${x}</span>`,
    // Tim (11 Dec, later): plain Class echo wording, no rhymes; a rhyme argument is ignored
    echo: x => `<span class="dm-echo"><span class="dm-tag dm-echo-t">Class echo</span> ${x}</span>`,
    b: x => `<b>${x}</b>`,
    // a check ("15 − 6 = 9") is not a reason: it is said as what the numbers mean (parts and whole, equal groups)
    reason: x => { const t = String(x); let m;
      if ((m = t.match(/^Check: (.+?) − (.+?) = (.+?)\.$/))) return `${m[2]} and ${m[3]} are the 2 parts. ${m[1]} is the whole.`;
      if ((m = t.match(/^Check: ([^+]+?) \+ ([^+]+?) = (.+?)\.$/))) return `${m[3]} is the whole. ${m[1]} and ${m[2]} are its 2 parts. Take one part away and the other is left.`;
      if ((m = t.match(/^Check: ([^×+]+?) × ([^×+]+?)(?: \+ ([^×+]+?))? = ([^=]+?)(?:, and (.+?)(?: \+ (.+?) = .+?| more (?:make|is) .+?))?\.$/))) { const r = m[3] || m[6] || m[5], n = m[3] ? '' : ` make ${m[4]}`;
        return r ? `${m[1]} equal groups of ${m[2]}${n || ' fit'}. The ${r} left ${r === '1' ? 'is' : 'are'} too few to share.` : `${m[1]} equal groups of ${m[2]} make ${m[4]}, with none left over.`; }
      return t; },
    // why a sum worked out place by place is right: an exchange keeps the number the same; no exchange, like goes with like
    placeWhy: (op, L) => { const T = L.map(v => String(v).replace(/,/g, '')); if (T.some(v => !/^\d+(\.\d+)?$/.test(v))) return '';
      const N = { '-3': 'thousandth', '-2': 'hundredth', '-1': 'tenth', 0: 'one', 1: 'ten', 2: 'hundred', 3: 'thousand', 4: 'ten thousand', 5: 'hundred thousand', 6: 'million', 7: 'ten million' }, F = Math.max(...T.map(v => (v.split('.')[1] || '').length)), I = Math.max(...T.map(v => v.split('.')[0].length));
      const dg = (v, p) => { const [i, d = ''] = v.split('.'); return p < 0 ? +(d[-p - 1] || 0) : +(i[i.length - 1 - p] || 0); }; if (F > 3 || I > 7) return ''; let c = 0;
      for (let p = -F; p < I; p++) { const s = op === '+' ? T.reduce((x, v) => x + dg(v, p), 0) : dg(T[0], p) - dg(T[1], p);
        if (op === '+' ? s > 9 : s < 0) return op === '+' ? `10 ${N[p]}s and 1 ${N[p + 1]} are the same amount. So the exchange does not change the total.` : `1 ${N[p + 1]} and 10 ${N[p]}s are the same amount. So the exchange does not change ${L[0]}.`; c += s; }
      const P = []; for (let p = -F; p < I; p++) if (T.every(v => dg(v, p))) P.push(N[p] + 's'); if (!P.length) return '';
      const both = P.slice(0, 2).map(w => op === '+' ? `${w} to ${w}` : `${w} from ${w}`).join(', and '); return `Same places go together: ${op === '+' ? 'add' : 'take'} ${both}.`; },
    end: (why, echo, rhyme) => (why ? EQ.why(EQ.reason(why)) : '') + (echo ? EQ.echo(echo, rhyme) : ''),
  };

  /* ---------------- fraction parts (Tim 14 Dec: "show each part and how they join", 3/8 + 4/8): the problem's own
     fractions with ONE denominator, added (2 to 4 of them) or subtracted (2), read from the problem on screen. Every fraction
     tool plays the same steps: part 1 in blue, part 2 in orange (part 3 green, part 4 purple), then they join (or the
     second part is taken away) and the total is said. FJ.parse() -> { op: '+' | '-', d, n: [3, 4], total } or null. */
  const FJ = {
    fill: ['#90C2F5', '#FFC48A', '#A5D6A7', '#CDB4F0'],                // part fills, in order (blue, orange, green, purple)
    ink: ['#0D47A1', '#B85600', '#1B6B32', '#5E35B1'],                 // the same parts' words
    cls: ['dm-fb', 'dm-o', 'dm-g', 'dm-p'],
    NAMES: { 1: ['whole', 'wholes'], 2: ['half', 'halves'], 3: ['third', 'thirds'], 4: ['fourth', 'fourths'], 5: ['fifth', 'fifths'], 6: ['sixth', 'sixths'], 7: ['seventh', 'sevenths'], 8: ['eighth', 'eighths'], 9: ['ninth', 'ninths'], 10: ['tenth', 'tenths'], 12: ['twelfth', 'twelfths'], 100: ['hundredth', 'hundredths'] },
    unit(d, n) { const w = FJ.NAMES[d] || [d + 'th', d + 'ths']; return n === 1 ? w[0] : w[1]; },
    words: (n, d) => `${n} ${FJ.unit(d, n)}`,
    sp: (i, x) => `<span class="${FJ.cls[i % 4]}">${esc(x)}</span>`,
    // stacked fractions drawn in a picture (a number over a short line over a number) -> "3/8 + 4/8", left to right
    svgText(el) {
      const out = [];
      (el ? [...el.querySelectorAll('svg')].filter(v => !(v.parentElement && v.parentElement.closest('svg'))) : []).forEach(svg => {
        const T = [...svg.querySelectorAll('text')].map(t => ({ t: t.textContent.trim(), x: +t.getAttribute('x') || 0, y: +t.getAttribute('y') || 0 })).filter(o => o.t);
        [...svg.querySelectorAll('line')].forEach(l => {
          const x1 = +l.getAttribute('x1'), x2 = +l.getAttribute('x2'), y = +l.getAttribute('y1');
          if (Math.abs(y - +l.getAttribute('y2')) > 1 || Math.abs(x2 - x1) > 90 || Math.abs(x2 - x1) < 8) return;
          const cx = (x1 + x2) / 2, w = Math.abs(x2 - x1) / 2 + 6, near = o => Math.abs(o.x - cx) <= w && /^\d{1,3}$/.test(o.t);
          const up = T.filter(o => near(o) && o.y < y && y - o.y < 60).sort((a, b) => b.y - a.y)[0], dn = T.filter(o => near(o) && o.y > y && o.y - y < 60).sort((a, b) => a.y - b.y)[0];
          if (up && dn) out.push({ x: cx, s: up.t + '/' + dn.t });
        });
        T.filter(o => /^[+\-−–=]$/.test(o.t)).forEach(o => out.push({ x: o.x, s: o.t }));
      });
      return out.sort((a, b) => a.x - b.x).map(o => o.s).join(' ');
    },
    parse(text) {
      let t = text; if (t == null) { try { const el = probEl(); t = (textOf(el, false, true) || '') + ' ' + FJ.svgText(el); } catch (e) { return null; } }
      t = String(t || '');
      const fr = []; const re = /(\d{1,3})\s*\/\s*(\d{1,3})(?![\d\/])\s*([+\-−–])?/g; let m, ops = [];
      while ((m = re.exec(t))) { if (/\d/.test(t[m.index - 1] || '')) continue; fr.push([+m[1], +m[2]]); if (m[3]) ops.push(m[3] === '+' ? '+' : '-'); }
      const add = ops.length ? ops.every(o => o === '+') : /\badd\b|\bsum\b|\baltogether\b|\bin all\b/i.test(t);
      const sub = ops.length ? ops.every(o => o === '-') : /\bsubtract\b|\btake away\b|\bdifference\b|\bleft\b/i.test(t);
      if (fr.length < 2 || (!add && !sub)) return null;
      const d = fr[0][1]; if (d < 2 || d > 100 || !fr.every(f => f[1] === d)) return null;
      // the fractions before "=" are the parts; one after it (a given answer) is left out
      let parts = fr; const eq = t.indexOf('='); if (eq > 0) { const before = t.slice(0, eq).match(/(\d{1,3})\s*\/\s*(\d{1,3})/g) || []; if (before.length >= 2) parts = fr.slice(0, before.length); }
      if (add && parts.length >= 2 && parts.length <= 4) return { op: '+', d, n: parts.map(f => f[0]), total: parts.reduce((a, f) => a + f[0], 0) };
      if (sub && parts.length === 2 && parts[0][0] >= parts[1][0]) return { op: '-', d, n: parts.map(f => f[0]), total: parts[0][0] - parts[1][0] };
      return null;
    },
    // the step words, the same in every tool
    say(J, k) {
      const W = n => FJ.words(n, J.d), ord = ['first', 'second', 'third', 'fourth'];
      if (J.op === '+') {
        if (k < J.n.length) return k === 0 ? `Show the first part: ${FJ.sp(0, W(J.n[0]))}.` : `Show the ${ord[k]} part in a new color: ${FJ.sp(k, W(J.n[k]))}.`;
        const sum = J.n.map((n, i) => FJ.sp(i, W(n))).join(' + ');
        return `Put them together: ${sum} = ${EQ.a(W(J.total), true)}.` + EQ.end(`Same size parts: add the ${FJ.unit(J.d, 2)}.`, `${J.n.map(n => '<b>' + n + '</b> ' + FJ.unit(J.d, n)).join(' plus ')} is <b>${J.total}</b> ${FJ.unit(J.d, J.total)}.`);
      }
      if (k === 0) return `Show the whole amount: ${FJ.sp(0, W(J.n[0]))}.`;
      if (k === 1) return `Mark the part to take away: ${FJ.sp(1, W(J.n[1]))}.`;
      return `Take it away: ${FJ.sp(0, W(J.n[0]))} − ${FJ.sp(1, W(J.n[1]))} = ${EQ.a(W(J.total), true)} left.` + EQ.end(`Same size parts: take away the ${FJ.unit(J.d, 2)}.`, `<b>${J.n[0]}</b> ${FJ.unit(J.d, J.n[0])} take away <b>${J.n[1]}</b> is <b>${J.total}</b> ${FJ.unit(J.d, J.total)}.`);
    },
    count: J => J.op === '+' ? J.n.length + 1 : 3,
  };

  /* ---------------- fraction shapes (tools audit 18 Dec, Tim: "Build all of it as shown", 24-fraction-shapes-before-after.png
     G-I): one shape kit for every fraction tool (mixedfrac, fractionbar, fractionstrips, fracamount, partition). Bars,
     circles, squares, triangles and hexagons, cut into ANY number of exactly equal parts: a bar into strips; a circle into
     sectors; a square, an (equilateral) triangle or a (regular) hexagon by a fan from its centre (the triangle's inside
     centre) at equal steps round the edge. Every edge of these shapes is the same distance from that centre, so each part
     (a triangle of base = one step of the edge, height = that distance) has exactly the same area. partition.js cuts its
     shapes with the same geo / fan.
     The teacher's pick is remembered (one localStorage key, no student data) and carried to the other fraction tools: a
     tool uses the set-up's own shape first, else the pick, else its own default (bars for the bar tools).
     FS.parts(kind, d, x, y, w, h) -> { kind, cx, cy, edge (svg path), parts: [{ path, poly, c: [x, y] (label point) }],
     bb: { x, y, w, h } (what is drawn) }; FS.head(ctx, o) draws the pill row over the picture (Shapes, and Mixed |
     Improper | Both on a tool that can go past 1 whole). */
  const FS = {
    KINDS: [['bar', 'Bars'], ['circle', 'Circles'], ['square', 'Squares'], ['triangle', 'Triangles'], ['hexagon', 'Hexagons']],
    VIEWS: [['mixed', 'Mixed'], ['improper', 'Improper'], ['both', 'Both']],
    KEY: 'awsajTK:fracShape',
    norm(v) { const t = String(v == null ? '' : v).toLowerCase(); return /circ|pie|round/.test(t) ? 'circle' : /squ/.test(t) ? 'square' : /tri/.test(t) ? 'triangle' : /hex/.test(t) ? 'hexagon' : /bar|rect|strip/.test(t) ? 'bar' : null; },
    pick(dflt) { const v = FS.norm(LS.get(FS.KEY, null)); return v || dflt || null; },
    // a teacher's pick: kept, and every other open fraction tool that follows the pick draws again in it
    setPick(v, from) { const k = FS.norm(v); if (!k) return; LS.set(FS.KEY, k); LIVE.forEach(c => { if (c !== from && c.def && c.def.fsTool && c.root.isConnected) { try { c.draw(); } catch (e) { /* */ } } }); },
    // the shape a tool draws now: its own pick (this window), the set-up's shape, the teacher's pick, the tool's default
    cur(ctx, setup, dflt) { return (ctx && ctx._fsShp) || FS.norm(setup) || FS.pick(dflt) || dflt || 'bar'; },
    area(p) { let a = 0; for (let i = 0; i < p.length; i++) { const q = p[i], r = p[(i + 1) % p.length]; a += q[0] * r[1] - r[0] * q[1]; } return Math.abs(a) / 2; },
    // an outline (points, clockwise on screen) walked by its edge length: at(t) is the point a fraction t of the way round;
    // c is the fan's centre: the inside centre of a triangle, else the middle of the points (a regular shape's centre)
    geo(pts, tri) {
      const n = pts.length, seg = pts.map((p, i) => Math.hypot(pts[(i + 1) % n][0] - p[0], pts[(i + 1) % n][1] - p[1])), per = seg.reduce((a, b) => a + b, 0);
      const cum = [0]; seg.forEach(l => cum.push(cum[cum.length - 1] + l / per));
      const lerp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
      const at = t => { t = ((t % 1) + 1) % 1; let i = 0; while (i < n - 1 && cum[i + 1] <= t) i++; return lerp(pts[i], pts[(i + 1) % n], (t - cum[i]) / (cum[i + 1] - cum[i] || 1)); };
      let c = [pts.reduce((a, p) => a + p[0], 0) / n, pts.reduce((a, p) => a + p[1], 0) / n];
      if (tri && n === 3) { const [A, B, C] = pts, a = Math.hypot(B[0] - C[0], B[1] - C[1]), b = Math.hypot(A[0] - C[0], A[1] - C[1]), cc = Math.hypot(A[0] - B[0], A[1] - B[1]); c = [(a * A[0] + b * B[0] + cc * C[0]) / (a + b + cc), (a * A[1] + b * B[1] + cc * C[1]) / (a + b + cc)]; }
      return { pts, cum, at, c };
    },
    // the fan: one part from each cut ts[i] round the edge to the next, all meeting at ctr (default the centre)
    fan(G, ts, ctr) {
      ts = ts.slice().sort((a, b) => a - b); ctr = ctr || G.c; const M = G.pts.length;
      return ts.map((ta, i) => { let tb = i + 1 < ts.length ? ts[i + 1] : ts[0] + 1; if (tb <= ta) tb += 1; const poly = [ctr, G.at(ta)];
        for (let k = 0; k < 2 * M; k++) { const tv = G.cum[k % M] + Math.floor(k / M); if (tv > ta + 1e-9 && tv < tb - 1e-9) poly.push(G.pts[k % M]); }
        poly.push(G.at(tb)); return poly; });
    },
    // the outline of a shape, as big as fits the box, centred (squares start at the middle of the top edge, so 2 parts are
    // left and right halves and 4 parts are 4 little squares; triangles and hexagons start at the top corner)
    outline(kind, x, y, w, h) {
      const cx = x + w / 2, cy = y + h / 2;
      if (kind === 'square') { const s = Math.min(w, h) / 2; return [[cx, cy - s], [cx + s, cy - s], [cx + s, cy + s], [cx - s, cy + s], [cx - s, cy - s]]; }
      if (kind === 'triangle') { const a = Math.min(w, h / 0.8660254), th = a * 0.8660254; return [[cx, cy - th / 2], [cx + a / 2, cy + th / 2], [cx - a / 2, cy + th / 2]]; }
      if (kind === 'hexagon') { const R = Math.min(w / 1.7320508, h / 2); return Array.from({ length: 6 }, (_, i) => { const a = -Math.PI / 2 + i * Math.PI / 3; return [cx + R * Math.cos(a), cy + R * Math.sin(a)]; }); }
      return [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
    },
    parts(kind, d, x, y, w, h) {
      kind = FS.norm(kind) || 'bar'; d = Math.max(1, Math.round(d) || 1);
      const f = v => (+v).toFixed(2), pth = poly => 'M' + poly.map(p => f(p[0]) + ' ' + f(p[1])).join(' L') + 'Z', cen = poly => [poly.reduce((a, p) => a + p[0], 0) / poly.length, poly.reduce((a, p) => a + p[1], 0) / poly.length];
      if (kind === 'bar') {
        const parts = Array.from({ length: d }, (_, i) => { const poly = [[x + i * w / d, y], [x + (i + 1) * w / d, y], [x + (i + 1) * w / d, y + h], [x + i * w / d, y + h]]; return { path: pth(poly), poly, c: [x + (i + 0.5) * w / d, y + h / 2] }; });
        return { kind, d, cx: x + w / 2, cy: y + h / 2, edge: `M${f(x)} ${f(y)}h${f(w)}v${f(h)}h${f(-w)}Z`, parts, bb: { x, y, w, h } };
      }
      if (kind === 'circle') {
        const r = Math.min(w, h) / 2, cx = x + w / 2, cy = y + h / 2, pt = a => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
        const parts = Array.from({ length: d }, (_, i) => {
          const a0 = -Math.PI / 2 + i * 2 * Math.PI / d, a1 = a0 + 2 * Math.PI / d, n = Math.max(2, Math.ceil(48 / d)), poly = d === 1 ? [] : [[cx, cy]];
          for (let k = 0; k <= n; k++) poly.push(pt(a0 + (a1 - a0) * k / n));
          if (d === 1) poly.pop();
          const am = (a0 + a1) / 2, lr = d === 1 ? 0 : d === 2 ? r * 0.5 : r * 0.62;
          const path = d === 1 ? `M${f(cx - r)} ${f(cy)}A${f(r)} ${f(r)} 0 1 1 ${f(cx + r)} ${f(cy)}A${f(r)} ${f(r)} 0 1 1 ${f(cx - r)} ${f(cy)}Z`
            : `M${f(cx)} ${f(cy)}L${f(pt(a0)[0])} ${f(pt(a0)[1])}A${f(r)} ${f(r)} 0 ${d === 2 ? 1 : 0} 1 ${f(pt(a1)[0])} ${f(pt(a1)[1])}Z`;
          return { path, poly, c: [cx + lr * Math.cos(am), cy + lr * Math.sin(am)] };
        });
        return { kind, d, cx, cy, r, edge: `M${f(cx - r)} ${f(cy)}A${f(r)} ${f(r)} 0 1 1 ${f(cx + r)} ${f(cy)}A${f(r)} ${f(r)} 0 1 1 ${f(cx - r)} ${f(cy)}Z`, parts, bb: { x: cx - r, y: cy - r, w: 2 * r, h: 2 * r } };
      }
      const pts = FS.outline(kind, x, y, w, h), G2 = FS.geo(pts, kind === 'triangle');
      // the square's outline starts at the middle of its top edge (a point on a side, so its parts stay exact): its centre is the box's
      if (kind === 'square') G2.c = [x + w / 2, y + h / 2];
      const polys = d === 1 ? [G2.pts.slice()] : FS.fan(G2, Array.from({ length: d }, (_, i) => i / d));
      const xs = G2.pts.map(p => p[0]), ys = G2.pts.map(p => p[1]);
      // a part's label: part way from the centre to the middle of its edge (inside every part, even a thin one)
      const lab = poly => { if (d === 1) return G2.c; const m = cen(poly.slice(1)); const k = d <= 3 ? 0.55 : 0.62; return [G2.c[0] + (m[0] - G2.c[0]) * k / 0.75, G2.c[1] + (m[1] - G2.c[1]) * k / 0.75]; };
      return { kind, d, cx: G2.c[0], cy: G2.c[1], edge: pth(G2.pts), parts: polys.map(poly => ({ path: pth(poly), poly, c: lab(poly) })), bb: { x: Math.min(...xs), y: Math.min(...ys), w: Math.max(...xs) - Math.min(...xs), h: Math.max(...ys) - Math.min(...ys) }, G: G2 };
    },
    // the line from the centre to the edge a fraction t of the way round (a fraction wall's line on a shape)
    ray(P, t) {
      if (P.kind === 'circle') { const a = -Math.PI / 2 + 2 * Math.PI * t; return [[P.cx, P.cy], [P.cx + P.r * Math.cos(a), P.cy + P.r * Math.sin(a)]]; }
      if (P.kind === 'bar') { const x = P.bb.x + P.bb.w * Math.min(1, t); return [[x, P.bb.y], [x, P.bb.y + P.bb.h]]; }
      return [[P.cx, P.cy], P.G.at(t)];
    },
    // a small picture of each shape for its pill (a 3-part cut)
    icon(kind) {
      const P = FS.parts(kind, 3, 2, kind === 'bar' ? 8 : 2, 28, kind === 'bar' ? 14 : 28);
      return `<svg class="fs-ic" viewBox="0 0 32 32" aria-hidden="true">${P.parts.map((p, i) => `<path d="${p.path}" fill="${i < 2 ? '#F6B26B' : '#fff'}" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>`).join('')}</svg>`;
    },
    css() {
      if (document.getElementById('tk-css-fs')) return;
      const st = document.createElement('style'); st.id = 'tk-css-fs';
      st.textContent = `.wyt .wy-head.fs-on { overflow: visible; z-index: 3; }
.wyt .fs-pills { position: absolute; left: 50%; top: 4px; transform: translateX(-50%); display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 6px 8px; width: max-content; max-width: var(--fsw, 100%); }
.wyt .fs-grp { display: flex; gap: 6px; align-items: center; background: var(--win2, #F6F3EC); border: 1px solid var(--line, #E5DED1); border-radius: 34px; padding: 3px; }
.wyt .fs-pill { min-width: 52px; min-height: 52px; padding: 0 12px; display: inline-flex; align-items: center; justify-content: center; gap: 6px; border: 2px solid #1565C0; border-radius: 30px; background: #fff; color: #1565C0; font: 700 calc(15px * var(--z, 1)) Lexend, var(--ui, sans-serif); cursor: pointer; box-shadow: none; }
.wyt .fs-pill.fs-sh { padding: 0 8px; }
.wyt .fs-pill[aria-pressed="true"] { background: #1565C0; color: #fff; }
.wyt .fs-pill .fs-ic { width: 30px; height: 30px; }
.wyt .fs-pill .fs-t { white-space: nowrap; }
.wyt.slim .fs-pill.fs-sh .fs-t, .wyt .fs-pills.fs-ico .fs-pill.fs-sh .fs-t { display: none; }
.wyt.slim .fs-pill { min-width: 44px; min-height: 44px; padding: 0 9px; font-size: calc(14px * var(--z, 1)); }
.wyt.slim .fs-pill.fs-sh { padding: 0 5px; }
.wyt.slim .fs-pill .fs-ic { width: 26px; height: 26px; }
.wyt.slim .fs-grp { gap: 3px; padding: 2px; }
.wyt.slim .fs-pills { gap: 4px 5px; top: 2px; }
@media (min-width: 1600px) { .wyt .fs-pill, .wyt.slim .fs-pill { min-width: 60px; min-height: 60px; } .wyt .fs-pill .fs-ic { width: 32px; height: 32px; } }`;
      document.head.appendChild(st);
    },
    /* the pill row over the picture: o.kinds (the shapes this tool can draw; null: none), o.shape (the one drawn), o.view
       (null: no Mixed | Improper | Both; '' none picked yet), o.hide (no row). A tap calls def.fsPick(ctx, kind) /
       def.fsView(ctx, view). Call at the start of draw (it sets the head's height, the picture's room). */
    head(ctx, o) {
      const h = ctx.v.head;
      if (!o || o.hide || (!o.kinds && o.view == null)) { if (h.dataset.fs) { h.innerHTML = ''; delete h.dataset.fs; h.classList.remove('fs-on'); ctx.headH = 0; h.style.height = '0px'; } return; }
      FS.css();
      const rw = (ctx.v.host && ctx.v.host.clientWidth) || 0;
      const key = JSON.stringify([o.kinds, o.shape, o.view, rw, ctx.root.classList.contains('slim'), ctx.z]);
      if (h.dataset.fs !== key) {
        h.dataset.fs = key; h.classList.add('fs-on');
        const sh = o.kinds ? `<div class="fs-grp" role="group" aria-label="Shape">${o.kinds.map(k => { const lab = (FS.KINDS.find(x => x[0] === k) || [k, k])[1];
          return `<button type="button" class="fs-pill fs-sh" data-fs="${k}" aria-pressed="${k === o.shape}" title="${lab}" aria-label="${lab}">${FS.icon(k)}<span class="fs-t">${lab}</span></button>`; }).join('')}</div>` : '';
        // a narrow room (under 480 px): the shapes only; Mixed | Improper | Both waits behind the gear (Count as)
        const vw = o.view != null && !(o.kinds && rw && rw < 480) ? `<div class="fs-grp" role="group" aria-label="Count as">${FS.VIEWS.map(([k, lab]) => `<button type="button" class="fs-pill" data-fsv="${k}" aria-pressed="${k === o.view}">${lab}</button>`).join('')}</div>` : '';
        // shapes and views in a room under 1000 px: the shapes show their pictures only, so the pills keep to one row
        h.innerHTML = `<div class="fs-pills${sh && vw && rw && rw < 1000 ? ' fs-ico' : ''}" style="--fsw:${rw ? rw - 8 + 'px' : '100%'}">${sh}${vw}</div>`;
        if (!h._fsOn) { h._fsOn = true; h.addEventListener('click', e => { const b = e.target.closest && e.target.closest('button'); if (!b) return; const c = h.closest('.wyt')._tk; if (!c) return;
          if (b.dataset.fs && c.def.fsPick) c.def.fsPick(c, b.dataset.fs); else if (b.dataset.fsv && c.def.fsView) c.def.fsView(c, b.dataset.fsv); }); }
      }
      const row = h.firstElementChild, hh = Math.ceil((row ? row.offsetHeight : 0) + (ctx.root.classList.contains('slim') ? 6 : 10));
      if (hh > 10 && ctx.headH !== hh) { ctx.headH = hh; h.style.height = hh + 'px'; }
    },
    // the Mixed | Improper | Both words for c parts of d (panel H): mixed counts the wholes then the parts, improper counts every part
    words(c, d) {
      const w = Math.floor(c / d), r = c % d, U = n => FJ.unit(d, n);
      const mx = w ? `${w === 1 ? '1 whole' : w + ' wholes'}${r ? ` and ${r} ${U(r)}` : ''}` : `${r} ${U(r)}`;
      const cnt = c <= 4 ? Array.from({ length: c }, (_, i) => i + 1).join(', ') : `1, 2, 3 … ${c}`;
      // the wholes counted on, then the parts: "1, 2 wholes and 3 fourths"
      const wc = w > 1 ? (w <= 5 ? Array.from({ length: w }, (_, i) => i + 1).join(', ') : `1, 2 … ${w}`) + ' wholes' + (r ? ` and ${r} ${U(r)}` : '') : mx;
      return { mixed: `Mixed counts wholes, then parts: ${wc}.`, improper: `Improper counts every part: ${cnt} ${U(c)}.`, mx, im: `${c} ${U(c)}` };
    },
  };

  /* ---------------- models (TOOLS_PLAN decision 5): a set-up with models: [cfg, cfg, ...] and align: 'stack' | 'side' |
     'overlay' draws them in ONE tool, lined up for comparison. models(cfg) gives the list (each model gets the set-up's
     shared keys; answer / answers / label stay with their own model) and the alignment. */
  function models(cfg) {
    cfg = cfg || {};
    const base = {}; Object.keys(cfg).forEach(x => { if (!['models', 'align', 'answer', 'answers', 'label', 'k'].includes(x)) base[x] = cfg[x]; });
    const list = Array.isArray(cfg.models) && cfg.models.length ? cfg.models.filter(m => m && typeof m === 'object').map(m => Object.assign({}, base, m)) : [Object.assign({}, cfg)];
    return { list, align: cfg.align || (list.length > 1 ? 'stack' : null), many: list.length > 1 };
  }

  /* ---------------- touch (TOOLS_PLAN decision 7): tap to add, drag to move, drag off the tool to take away.
     touch(ctx, o) on the picture: o.grab(el) -> a ref when the press is on a thing that moves; o.tap(el, p, e) a tap
     (no drag) anywhere; o.over(ref, p, out) -> words for the ghost while dragging; o.drop(ref, p, e) a drop on the
     picture; o.remove(ref) a drop off the picture (the ghost says "Take it away"); o.paint(g, el, first) a drag from a
     press that grabbed nothing (fraction bar shading). p is in drawing units. Every change is one move (Undo). */
  function touch(ctx, o) {
    const { v } = ctx; let g = null, ghost = null;
    const outside = e => { const r = (ctx.svg() || v.box).getBoundingClientRect(), m = 14; return e.clientX < r.left - m || e.clientX > r.right + m || e.clientY < r.top - m || e.clientY > r.bottom + m; };
    v.box.addEventListener('pointerdown', e => {
      if (e.button || !ctx.svg() || wandOn()) return;
      g = { x: e.clientX, y: e.clientY, el: e.target, ref: o.grab ? o.grab(e.target) : null, mode: null };
      if (!g.ref && document.body.classList.contains('mg-drag')) { g = null; return; }      // with the Magic pen a drag moves a piece; it does not shade
      try { v.box.setPointerCapture(e.pointerId); } catch (er) { /* synthetic */ }
    });
    v.box.addEventListener('pointermove', e => {
      if (!g) return;
      if (!g.mode && Math.hypot(e.clientX - g.x, e.clientY - g.y) > 12) {
        if (g.ref) { closePops(); g.mode = 'drag'; ghost = document.createElement('div'); ghost.className = 'wy wy-ghost'; document.body.appendChild(ghost); if (o.lift) o.lift(g.ref, true); }
        else if (o.paint) { g.mode = 'paint'; o.paint(g, g.el, true); }
        else g.mode = 'none';
      }
      if (g.mode === 'drag') {
        const out = outside(e), t = out ? { text: 'Take it away', out: true } : (o.over ? o.over(g.ref, svgPt(ctx.svg(), e), e) : null);
        ghost.style.left = e.clientX + 'px'; ghost.style.top = e.clientY + 'px';
        ghost.textContent = t && t.text ? t.text : ''; ghost.hidden = !(t && t.text); ghost.classList.toggle('go', !!(t && t.go)); ghost.classList.toggle('out', !!(t && t.out));
      } else if (g.mode === 'paint') { const el = document.elementFromPoint(e.clientX, e.clientY); if (el && v.box.contains(el)) o.paint(g, el, false); }
    });
    const end = e => {
      if (!g) return; const G0 = g; g = null;
      if (ghost) { ghost.remove(); ghost = null; }
      if (o.lift && G0.ref && G0.mode === 'drag') o.lift(G0.ref, false);
      if (e.type !== 'pointerup') return ctx.draw();
      if (!G0.mode) return o.tap ? o.tap(G0.el, ctx.svg() ? svgPt(ctx.svg(), e) : [0, 0], e) : null;
      if (G0.mode === 'drag') { if (outside(e)) return o.remove ? ctx.act(() => o.remove(G0.ref)) : ctx.draw(); return o.drop ? o.drop(G0.ref, svgPt(ctx.svg(), e), e) : ctx.draw(); }
      if (G0.mode === 'paint' && o.paintEnd) return o.paintEnd(G0);
      ctx.draw();
    };
    v.box.addEventListener('pointerup', end); v.box.addEventListener('pointercancel', end);
  }

  // big keypad, the 0-9 digit picker for a single digit, or a choice list; ok() returns false when the value does not fit
  function askValue(ctx, anchor, ed) {
    if (!ed) return;
    const done = n => { ctx.save(); if (ed.ok(n) === false) { ctx.hist.pop(); ctx.toast(ed.bad || 'That number does not fit'); } ctx.draw(); };
    const zz = () => { if (pop) { pop.style.setProperty('--z', ctx.z || 1); place(pop, anchor.getBoundingClientRect ? anchor.getBoundingClientRect() : anchor, 'below', ctx.v.bar.getBoundingClientRect()); } };
    if (ed.choice) { choice({ anchor, title: ed.title, value: ed.value, options: ed.choice, onPick: done }); return zz(); }
    if (ed.digits) { digits({ anchor, value: ed.value, title: ed.title, max: ed.max != null ? ed.max : 9, onPick: done }); return zz(); }
    keypad({ anchor, title: ed.title, value: ed.value, dot: ed.dot, neg: ed.neg, onOk: x => { const n = ed.text ? x : parseNum(x); if (!ed.text && !Number.isFinite(n)) return ctx.toast(ed.bad || 'That number does not fit'); done(n); } }); zz();
  }

  /* ---------------- the context bubble: 2-4 actions, each with a hint; disabled actions say why */
  const BUB_STAY = /^(more|less|add|add5|add10|sub|sub10|copy|next|prev|roll|again|plus|minus|inc|dec|up|down|step|one|take1)$/;
  const bubbleStay = () => { try { return localStorage.getItem('awsajTK:bubbleStay') === '1'; } catch (e) { return false; } };   // test suites only
  function bubble(ctx, at, spec, onClose) {
    let view = 'acts', colId = null;
    const el = popup('', at, 'wy-bub', 'above', () => { ctx.sel = null; unmark(ctx); if (onClose) onClose(); });
    el._ctx = ctx; el.style.setProperty('--z', ctx.z || 1); el.setAttribute('role', 'menu');
    const paint = () => {
      const sp = spec(); if (!sp) return closePops();
      if (view === 'col') {
        const a = sp.acts.find(x => x.id === colId), cur = a.colour.get(), sw = ctx.def.swatches || COLORS;
        el.innerHTML = `<div class="wy-bt">${esc(a.colTitle || 'Pick a color')}</div><div class="wy-sw">` +
          sw.map(([c, n]) => `<button type="button" data-c="${c}" title="${n}" aria-label="${n}" style="--sw:${c}"${cur === c ? ' aria-pressed="true"' : ''}></button>`).join('') +
          `<button type="button" data-c="" class="none" title="No color" aria-label="No color">${icon('none')}</button></div>` +
          `<button type="button" class="wy-back" data-v="acts">${icon('back')}<span>Back</span></button>`;
      } else {
        el.innerHTML = `<div class="wy-bt">${esc(sp.title)}</div>` + sp.acts.map(a => `<button type="button" class="wy-act${a.pri ? ' pri' : ''}" role="menuitem" data-a="${a.id}"${a.dis ? ' aria-disabled="true"' : ''}>` +
          `${icon(a.ic)}<span><b>${esc(a.label)}</b>${a.hint ? `<small>${esc(a.hint)}</small>` : ''}</span>${a.colour ? icon('fwd') : ''}</button>`).join('');
      }
      place(el, at, 'above', ctx.v.bar.getBoundingClientRect());
    };
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      const sp = spec(); if (!sp) return closePops();
      if (b.dataset.v) { view = 'acts'; return paint(); }
      if (b.dataset.c != null) { const a = sp.acts.find(x => x.id === colId); ctx.save(); a.colour.set(b.dataset.c || null); view = 'acts'; ctx.draw(); return bubbleStay() ? paint() : closePops(); }
      const a = sp.acts.find(x => x.id === b.dataset.a); if (!a) return;
      if (a.dis) return ctx.toast(a.why || 'Not now');
      if (a.colour) { view = 'col'; colId = a.id; return paint(); }
      ctx.act(a.run);
      // Tim, 29 Nov (tool audit A2): the bubble closes after an action; a repeat step (1 more, take 1, next, roll) keeps it open
      if (a.close || !(a.stay || BUB_STAY.test(a.id) || bubbleStay())) return closePops();
      paint();
    });
    el.addEventListener('keydown', e => {
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      const bs = [...el.querySelectorAll('button')], i = bs.indexOf(document.activeElement);
      e.preventDefault(); const n = bs[(i + (e.key === 'ArrowDown' ? 1 : -1) + bs.length) % bs.length]; if (n) n.focus();
    });
    paint();
    const f = el.querySelector('button'); if (f) f.focus({ preventScroll: true });
    return el;
  }
  const unmark = ctx => ctx.v.box.querySelectorAll('.hi, .sel').forEach(x => x.classList.remove('hi', 'sel'));
  // keyboard: every tappable part is a focusable button (Enter / Space opens its bubble)
  function focusables(ctx) {
    if (!ctx.def.parts) return;
    ctx.v.box.querySelectorAll(ctx.def.parts).forEach(el => { el.setAttribute('tabindex', '0'); el.setAttribute('role', 'button'); el.setAttribute('aria-label', ctx.def.partLabel ? ctx.def.partLabel(ctx, el) : 'Part'); });
  }

  /* ---------------- feedback on a tool (lessons/_kit/TRACKER_FEEDBACK.md)
     With the lesson player: its dialog, scope "This tool", the tool tags below. Without it (a page that mounts a tool on its
     own): a small form here that sends the same note the same way (POST TRACKER/api/feedback; a note that cannot be sent
     waits in localStorage awsaj_feedback_queue, shared with player.js and sitefb.js, and goes on the next load, every
     3 minutes and when the network comes back). Keep TOOL_FB_TAGS the same as FB_TAGS.tool in player.js. */
  const TOOL_FB_TAGS = ["Doesn't do what I wanted", 'Looks wrong (picture or drawing)', "A button doesn't work", 'Too clunky / too many steps',
    'Too small or too big', 'Wrong numbers', 'Need a feature'];
  const TOOL_FB_GOOD = ['Love it', 'Students got it', 'Idea to improve', 'Add more like this'];   // = FB_GOOD in player.js (Tim 22 Dec, two groups)
  const TOOL_FB_ASK = 'What were you trying to do, and what happened?';
  const FBPILL = () => `${icon('chat')}<span class="wyfbw">Feedback</span>`;
  const TRACKER = 'https://awsaj-math-tracker-api.tjm-my-worker.workers.dev';
  const FBQ = 'awsaj_feedback_queue', FBQ_MAX = 500;
  const fbQueue = () => { try { const q = JSON.parse(localStorage.getItem(FBQ) || '[]'); return Array.isArray(q) ? q : []; } catch (e) { return []; } };
  const fbSetQueue = q => { try { localStorage.setItem(FBQ, JSON.stringify(q.slice(-FBQ_MAX))); return true; } catch (e) { return false; /* private mode */ } };
  const fbSending = new Set();   // notes on their way now, so fbFlush() leaves them alone
  const fbAuth = () => { try { return JSON.parse(localStorage.getItem('awsaj_trk') || 'null') || {}; } catch (e) { return {}; } };
  function fbUa() {
    const u = navigator.userAgent || '', b = u.match(/(Edg|OPR|Firefox|Chrome|Version)\/(\d+)/) || [];
    const name = ({ Edg: 'Edge', OPR: 'Opera', Version: 'Safari' })[b[1]] || b[1] || 'browser';
    const os = /Windows/.test(u) ? 'Windows' : /CrOS/.test(u) ? 'ChromeOS' : /Android/.test(u) ? 'Android' : /iPhone|iPad/.test(u) ? 'iOS' : /Mac/.test(u) ? 'Mac' : /Linux/.test(u) ? 'Linux' : '?';
    const touch = (navigator.maxTouchPoints || 0) > 0, sw = screen.width, sh = screen.height, big = Math.max(sw, sh);
    const device = touch && big >= 1800 ? 'board' : touch && big < 1100 ? 'tablet/phone' : touch ? 'touch laptop' : big >= 1800 ? 'desktop' : 'laptop';
    return { ua: `${name} ${b[2] || ''} · ${os} · ${device} · screen ${sw}x${sh} · window ${innerWidth}x${innerHeight}`.replace(/\s+/g, ' '), device };
  }
  // the tracker refuses any field named student, name, id or score: tool values travel as JSON text
  const fbWire = it => { const o = Object.assign({}, it); delete o.name; delete o.no; o.note = String(o.note || '').slice(0, 8000);
    ['toolCfg', 'toolState'].forEach(k => { if (o[k] != null && typeof o[k] !== 'string') o[k] = JSON.stringify(o[k]); }); return o; };
  async function fbSend(item) {
    const a = fbAuth(), h = { 'content-type': 'application/json' }; if (a.token) h.authorization = 'Bearer ' + a.token;
    const body = JSON.stringify(fbWire(item)), stop = new AbortController(), tm = setTimeout(() => stop.abort(), 20000); // no answer in 20 s (a slow line) counts as not sent; keepalive: the send goes on when the page closes
    const r = await fetch(TRACKER + '/api/feedback', { method: 'POST', headers: h, body, signal: stop.signal, keepalive: body.length < 20000 }).finally(() => clearTimeout(tm));
    if (!r.ok) { const e = new Error('tracker ' + r.status); e.status = r.status; throw e; }
  }
  const fbRefused = e => e.status === 400 || e.status === 413 || e.status === 422, fbDrafts = {};   // fbDrafts: words typed for a tool and not sent yet
  let fbFlushing = false;
  async function fbFlush() {
    if (fbFlushing || (window.AwsajPlayer && window.AwsajPlayer.feedbackFlush) || window.AwsajSiteFb) return;   // they send the queue
    const q = fbQueue().filter(x => !fbSending.has(x.cid) && !(x.no >= 5)); if (!q.length) return;
    fbFlushing = true; const left = []; let stop = false; const qid = x => x.cid || (x.at + '|' + x.note);
    try { for (const it of q) { if (stop) { left.push(it); continue; }
      try { await fbSend(it); } catch (e) { left.push(it); if (fbRefused(e)) it.no = (it.no || 0) + 1; else stop = true; } } }
    finally { const was = new Set(q.map(qid)); fbSetQueue(left.concat(fbQueue().filter(x => !was.has(qid(x))))); fbFlushing = false; }
  }
  setTimeout(() => fbFlush().catch(() => { }), 4000);
  setInterval(() => fbFlush().catch(() => { }), 3 * 60 * 1000);
  window.addEventListener('online', () => fbFlush().catch(() => { }));
  // one note about this tool, the same columns the player sends (TRACKER_FEEDBACK.md)
  function fbToolItem(ctx, tool, note, tags) {
    const a = fbAuth(), T = a.teacher || null, U = fbUa(), L = window.LESSON || {}, Q = tool.q || null;
    const line = 'Tool: ' + tool.k + (tool.cfg ? ' · ' + JSON.stringify(tool.cfg) : '') + (tool.state ? ' · now ' + JSON.stringify(tool.state).slice(0, 600) : '');
    return { type: 'tool', lesson: L.id || location.pathname, grade: L.grade || null, title: L.title || document.title || null,
      view: 'tool', slide: null, section: Q ? Q.label : null, page: (Q && Q.page) || null,
      kind: tags.join(', ') || 'Other', note: (note || '(no note)') + '\n\n' + (Q ? 'Problem: ' + Q.label + (Q.key ? ' [' + Q.key + ']' : '') + '\n' : '') + line + '\nTool feedback (' + ctx.def.title + ') · ' + location.href,
      text: note, tags, teacher: T ? (T.name || T.email || null) : null, teacherId: T ? (T.id || null) : null,
      problem: Q ? (Q.key || Q.label) : null, problemLabel: Q ? Q.label : null, problemText: Q ? Q.text || null : null,
      tool: tool.k, toolCfg: tool.cfg || null, toolState: tool.state || null, planned: false,
      at: new Date().toISOString(), url: location.pathname + location.search + location.hash, ua: U.ua, device: U.device, version: 'tk ' + (ME.split('?')[1] || 'kit'),
      cid: Date.now().toString(36) + Math.random().toString(36).slice(2, 8) };
  }
  function feedback(ctx, anchor) {
    dropCoach(); closePops();
    const AP = window.AwsajPlayer;
    const tool = Object.assign({ k: ctx.key, cfg: Object.keys(ctx.cfg).length ? Object.assign({ k: ctx.key }, ctx.cfg) : null, q: AP && AP.currentProblem ? AP.currentProblem() : null },
      ctx.win && ctx.win._tool ? ctx.win._tool : {}, { state: ctx.summary() });
    if (AP && AP.feedback) return AP.feedback({ type: 'tool', tool, title: ctx.def.title });
    const p = popup(`<div class="wy-fbh">${icon('chat')}<b>Feedback on this tool</b><span>${esc(ctx.def.title)}</span></div>` +
      `<div class="wy-fbq">What is it about? Pick any that fit.</div>` +
      `<div class="wy-fbtags" role="group" aria-label="What is it about?"><div class="wy-fbg wy-fbg-bad">Something wrong?</div>${TOOL_FB_TAGS.map(t => `<button type="button" data-t="${esc(t)}" aria-pressed="false">${esc(t)}</button>`).join('')}<div class="wy-fbg wy-fbg-good">What works, or an idea</div>${TOOL_FB_GOOD.map(t => `<button type="button" data-t="${esc(t)}" aria-pressed="false">${esc(t)}</button>`).join('')}</div>` +
      `<textarea aria-label="Your note" maxlength="4000" placeholder="${esc(TOOL_FB_ASK)}"></textarea>` +
      `<div class="wy-fbctx">Sent with your note: this tool, its settings, what it shows now, the lesson and your device. Only the site owner reads it. <b>Do not write student names.</b></div>` +
      `<div class="wy-fbmsg" role="status"></div><div class="wy-fbrow"><button type="button" class="wy-back cx">Cancel</button><button type="button" class="wy-back send">Send</button></div>`,
      anchor.getBoundingClientRect(), 'wy-fb');
    p.setAttribute('role', 'dialog'); p.setAttribute('aria-label', 'Feedback on this tool');
    const msg = p.querySelector('.wy-fbmsg');
    p.querySelector('.wy-fbtags').addEventListener('click', e => { const b = e.target.closest('button[data-t]'); if (b) { b.setAttribute('aria-pressed', String(b.getAttribute('aria-pressed') !== 'true')); msg.textContent = ''; } });
    const ta = p.querySelector('textarea'); ta.value = fbDrafts[ctx.key] || '';      // a tap outside closes the form: the words come back
    ta.addEventListener('input', () => { msg.textContent = ''; fbDrafts[ctx.key] = ta.value; });
    p.querySelector('textarea').focus();
    p.querySelector('.cx').onclick = () => { delete fbDrafts[ctx.key]; closePops(); };
    p.querySelector('.send').onclick = async () => {
      const note = p.querySelector('textarea').value.trim(), tags = [...p.querySelectorAll('.wy-fbtags [aria-pressed="true"]')].map(b => b.dataset.t);
      if (!note && !tags.length) { p.querySelector('.wy-fbmsg').textContent = 'Please pick what it is about, or write a note first.'; return; }
      const item = fbToolItem(ctx, tool, note, tags);
      // saved on this device first, so a page that closes on a slow connection cannot lose it (the same in player.js and sitefb.js)
      const kept = fbSetQueue(fbQueue().concat([item])), go = p.querySelector('.send');
      if (kept) { closePops(); ctx.toast('Saved. Sending…'); } else { go.disabled = true; msg.textContent = 'Sending…'; }
      fbSending.add(item.cid);
      try { await fbSend(item); fbSetQueue(fbQueue().filter(x => x.cid !== item.cid)); if (!kept) closePops(); delete fbDrafts[ctx.key]; ctx.toast('Thank you. Your feedback was sent.'); setTimeout(() => fbFlush().catch(() => { })); }
      catch (e) { if (fbRefused(e)) { fbSetQueue(fbQueue().filter(x => x.cid !== item.cid)); if (kept) ctx.toast('Not sent. Please open Feedback again and make the note shorter.'); else msg.textContent = 'Not sent. Please make the note shorter and press Send again.'; }
        else if (kept) ctx.toast('Saved on this device. It will be sent when you are online.'); else msg.textContent = 'Not sent. Please check the internet and press Send again.'; }
      finally { fbSending.delete(item.cid); go.disabled = false; }
    };
  }

  /* ---------------- ink on the tool (pen, highlighter, eraser, 🪄 colour parts) */
  function inkBtn(ctx) { return ctx.v.bar.querySelector('.wyink'); }
  function setInk(ctx, on) {
    ctx.ink.on = on; closePops();
    ctx.v.inkbar.hidden = !on; ctx.v.vals.hidden = on; ctx.v.pen.hidden = !(on || ctx.ink.player); if (on && ctx.gearOn) gear(ctx, false);
    const b = inkBtn(ctx); if (b) b.setAttribute('aria-pressed', String(on));
    paintInkBar(ctx); fit(ctx);
  }
  function paintInkBar(ctx) {
    const t = ctx.ink.tool, c = ctx.ink.c, sw = c === 'ink' ? 'var(--ink)' : c;
    const B1 = (id, ico, lab) => `<button type="button" data-ink="${id}" aria-pressed="${t === id}" title="${lab}" aria-label="${lab}">${icon(ico)}<span>${lab}</span></button>`;
    ctx.v.inkbar.innerHTML = `<div class="wy-ib">${B1('pen', 'pencil', 'Pen')}${B1('hi', 'hi', 'Highlighter')}${B1('eraser', 'eraser', 'Eraser')}${B1('magic', 'wand', 'Color parts')}` +
      `<button type="button" data-ink="c" title="Color" aria-label="Pick the color"><i class="wy-dot" style="--sw:${sw}"></i></button></div>` +
      `<span class="wy-inkhint">${t === 'magic' ? 'Tap or drag over parts to color them' : 'Draw on the tool. Done = use the tool again'}</span>` +
      `<div class="wy-ib"><button type="button" data-ink="clear" title="Clear the ink" aria-label="Clear the ink">${icon('trash')}<span>Clear</span></button><button type="button" class="done" data-ink="done" title="Done drawing" aria-label="Done drawing">${icon('check')}<span>Done</span></button></div>`;
  }
  function inkBar(ctx) {
    ctx.v.inkbar.addEventListener('click', e => {
      const b = e.target.closest('[data-ink]'); if (!b) return;
      const k = b.dataset.ink;
      if (k === 'done') return setInk(ctx, false);
      if (k === 'clear') { const was = ctx.s.ink; ctx.setInk([]); if (was.length) inkPast(ctx, was); return ctx.toast('Ink cleared'); }
      if (k === 'c') {
        const p = popup(`<div class="wy-bt">Color</div><div class="wy-sw">` + INKC.map(([c, n]) => `<button type="button" data-c="${c}" title="${n}" aria-label="${n}" style="--sw:${c === 'ink' ? 'var(--ink)' : c}"${ctx.ink.c === c ? ' aria-pressed="true"' : ''}></button>`).join('') + '</div>', rectAt(b), 'wy-bub', 'below');
        p.onclick = ev => { const sb = ev.target.closest('[data-c]'); if (!sb) return; ctx.ink.c = sb.dataset.c; savePref(ctx); closePops(); paintInkBar(ctx); };
        return;
      }
      ctx.ink.tool = k; savePref(ctx); paintInkBar(ctx);
    });
  }
  const pathD = d => d.map((p, i) => (i ? 'L' : 'M') + p[0] + ' ' + p[1]).join('') + (d.length === 1 ? 'l.1 0' : '');
  // a pen stroke is a closed loop when it ends near where it began (a hand-drawn circle rarely closes exactly)
  function closedLoop(d) {
    if (!d || d.length < 8) return false;
    let len = 0, x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    d.forEach((p, i) => { if (i) len += Math.hypot(p[0] - d[i - 1][0], p[1] - d[i - 1][1]); x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); y0 = Math.min(y0, p[1]); y1 = Math.max(y1, p[1]); });
    const gap = Math.hypot(d[0][0] - d[d.length - 1][0], d[0][1] - d[d.length - 1][1]);
    return x1 - x0 > 12 && y1 - y0 > 12 && gap <= Math.max(30, len * 0.15);
  }
  function inPoly(d, x, y) { let o = false; for (let i = 0, j = d.length - 1; i < d.length; j = i++) { const [xi, yi] = d[i], [xj, yj] = d[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) o = !o; } return o; }
  function inkFillAt(ctx, cx, cy, c) {
    const svg = ctx.svg(), ink = ctx.s.ink || []; if (!svg || !ink.length) return false;
    const [x, y] = svgPt(svg, { clientX: cx, clientY: cy });
    // the smallest closed loop around the tap (a loop drawn inside another fills on its own)
    let best = -1, ba = Infinity;
    ink.forEach((st, i) => { if (st.t !== 'pen' && st.t !== 'hi' || !closedLoop(st.d) || !inPoly(st.d, x, y)) return;
      let a = 0; st.d.forEach((p, k) => { const q = st.d[(k + 1) % st.d.length]; a += p[0] * q[1] - q[0] * p[1]; }); a = Math.abs(a); if (a < ba) { ba = a; best = i; } });
    if (best < 0) return false;
    const st = Object.assign({}, ink[best]); if (st.f === c) delete st.f; else st.f = c;
    ctx.setInk(ink.map((x, i) => i === best ? st : x)); inkPast(ctx, ink); return true;
  }
  // the pen on a tool shares the player's one Undo and Redo (Tim, 23 Dec: every pen works on every surface). was: the
  // ink before the change; the change is on the tool already
  function inkPast(ctx, was) {
    const now = ctx.s.ink.slice(), k = inkStep(ctx), H = (window.AwsajPlayer || {}).hist; if (!H || !H.push) return;
    const put = l => { if (inkStep(ctx) === k) ctx.setInk(l.slice()); else if (ctx._inkBy) ctx._inkBy[k] = l.slice(); };
    H.push(() => put(was), () => put(now), () => ctx.root.isConnected);
  }
  // each step of Show me keeps its own ink, as the Steps view does; Try it has its own
  const inkStep = ctx => ctx.stp ? 'd' + ctx.stp.i : 'try';
  function stepInk(ctx) {
    const k = inkStep(ctx);
    if (!ctx._inkBy || ctx._inkFor !== ctx.start) { ctx._inkBy = ctx._inkBy ? {} : { try: ctx.s.ink || [] }; ctx._inkFor = ctx.start; if (k !== 'try') ctx.s.ink = []; }
    else if (k !== ctx._inkK) { ctx._inkBy[ctx._inkK] = ctx._inkL; ctx.s.ink = ctx._inkBy[k] || []; }
    ctx._inkK = k; ctx._inkL = ctx.s.ink = ctx.s.ink || []; ctx._inkBy[k] = ctx._inkL;
  }
  function paintInk(ctx) {
    stepInk(ctx);
    const svg = ctx.svg(); if (!svg) return;
    const old = svg.querySelector('.wy-ink'); if (old) old.remove();
    const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'wy-ink');
    g.innerHTML = (ctx.s.ink || []).map((st, i) => st.f ? `<path class="wy-inkf" d="${pathD(st.d)}Z" style="fill:${esc(st.f)}"/>` : '').join('') + (ctx.s.ink || []).map((st, i) => `<path data-ink="${i}" class="${st.t}" d="${pathD(st.d)}" style="stroke:${st.c === 'ink' ? 'var(--ink)' : esc(st.c)}"/>`).join('');
    svg.appendChild(g);
  }
  function under(ctx, e) { const p = ctx.v.pen; p.style.pointerEvents = 'none'; const el = document.elementFromPoint(e.clientX, e.clientY); p.style.pointerEvents = ''; return el; }
  function pen(ctx) {
    const { v, def } = ctx; let cur = null, mode = null, last = null, was = null;
    ctx.setInk = l => { ctx.s.ink = l; paintInk(ctx); persist(ctx); };
    const Pt = e => svgPt(ctx.svg(), e).map(n => Math.round(n));
    const erase = p => { const s = ctx.s, n = s.ink.length; s.ink = s.ink.filter(st => !st.d.some(q => Math.hypot(q[0] - p[0], q[1] - p[1]) < 24)); if (s.ink.length !== n) paintInk(ctx); };
    const magic = (e, first) => {
      const el = under(ctx, e), id = el && def.part ? def.part(ctx, el) : null; if (!id || id === last) return;
      last = id; const c = ctx.ink.c === 'ink' ? COLORS[0][0] : ctx.ink.c;
      def.setCol(ctx, id, first && def.getCol(ctx, id) === c ? null : c); ctx.draw();
    };
    const tool = () => ctx.ink.on ? ctx.ink.tool : playerTool();
    v.pen.addEventListener('pointerdown', e => {
      if (e.button || !ctx.svg()) return; v.pen.setPointerCapture(e.pointerId); mode = tool(); last = null; was = ctx.s.ink.slice(); e.stopPropagation();
      const col = ctx.ink.on ? ctx.ink.c : playerColour();
      if (mode === 'pen' || mode === 'hi') { cur = { t: mode, c: col, d: [Pt(e)] }; ctx.s.ink.push(cur); paintInk(ctx); }
      else if (mode === 'eraser') erase(Pt(e));
      else if (mode === 'magic') { ctx.save(); magic(e, true); }
    });
    v.pen.addEventListener('pointermove', e => {
      if (!mode) return;
      if (cur) { const p = Pt(e), l = cur.d[cur.d.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) < 3) return; cur.d.push(p); const el = ctx.svg().querySelector(`.wy-ink [data-ink="${ctx.s.ink.length - 1}"]`); if (el) el.setAttribute('d', pathD(cur.d)); }
      else if (mode === 'eraser') erase(Pt(e));
      else if (mode === 'magic') magic(e, false);
    });
    const up = () => { if (mode) persist(ctx); if (mode && was && was.length !== ctx.s.ink.length) inkPast(ctx, was); cur = null; mode = null; last = null; was = null; };
    v.pen.addEventListener('pointerup', up); v.pen.addEventListener('pointercancel', up);
  }
  // the player's own pen / highlighter / eraser over a tool window draws into the tool's ink (TOOL_DESIGN 5.2)
  function playerTool() { const t = (window.AwsajPlayer && window.AwsajPlayer.tool && window.AwsajPlayer.tool()) || 'pen'; return t === 'eraser' ? 'eraser' : /^h/.test(t) ? 'hi' : 'pen'; }
  function playerColour() { const sw = document.querySelector('#bar .sw.on'); return (sw && sw.dataset.col) || 'ink'; }
  function syncPlayerPen() {
    const on = document.body.classList.contains('inking');
    LIVE.forEach(ctx => { ctx.ink.player = on; ctx.v.pen.hidden = !(ctx.ink.on || on); });
  }
  new MutationObserver(syncPlayerPen).observe(document.documentElement.contains(document.body) ? document.body : document.documentElement, { attributes: true, attributeFilter: ['class'] });
  const watchPen = () => { new MutationObserver(syncPlayerPen).observe(document.body, { attributes: true, attributeFilter: ['class'] }); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', watchPen);
  else if (window.AwsajToolsReady) window.AwsajToolsReady.then(syncPlayerPen);      // a lesson, after it is ready: the pen may be on already

  /* ---------------- help: ? popover with steps, tiny demos, Show me, teacher tips */
  function helpAnchor(ctx) { return (ctx.win && ctx.win.querySelector('.wyhelp')) || ctx.root.querySelector('.wyhelp') || ctx.root; }
  function help(ctx, i, tab = 'use', anchor) {
    const { def } = ctx, steps = def.help || [], n = steps.length; if (!n) return;
    i = clamp(i, 0, n - 1);
    const st = steps[i]; anchor = anchor || helpAnchor(ctx);
    dropCoach();
    const body = tab === 'use'
      ? `<div class="wy-demo">${demo(st.demo)}</div><p class="wy-say"><span class="wy-n">${i + 1}</span><span>${esc(st.say)}</span></p>` +
        `<div class="wy-hnav"><button type="button" data-h="back"${i ? '' : ' disabled'}>${icon('back')}Back</button><button type="button" class="pri" data-h="show">${icon('tap')}Show me</button>` +
        `<button type="button" data-h="next">${i < n - 1 ? 'Next' : 'Done'}${icon(i < n - 1 ? 'fwd' : 'check')}</button></div>` +
        `<div class="wy-dots">${steps.map((_, j) => `<i${j === i ? ' class="on"' : ''}></i>`).join('')}<span>Step ${i + 1} of ${n}</span></div>`
      : `<ul class="wy-tips">${(def.tips || []).map(t => `<li><span>${esc(t)}</span></li>`).join('')}</ul>` +
        `<button type="button" class="wy-again" data-h="again">${icon('reset')}Show the tips</button>`;
    const el = popup(`<div class="wy-hh"><b>How to use</b>${esc(def.title)}</div><div class="wy-htabs" role="tablist">` +
      `<button type="button" role="tab" data-ht="use" aria-selected="${tab === 'use'}">For students</button><button type="button" role="tab" data-ht="teach" aria-selected="${tab === 'teach'}">For the teacher</button></div>` + body,
    rectAt(anchor), 'wy-help', 'below');
    el._ctx = ctx; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'How to use ' + def.title); el.dataset.step = i; el.dataset.tab = tab;
    el.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.ht) return help(ctx, i, b.dataset.ht, anchor);
      const h = b.dataset.h;
      if (h === 'back') help(ctx, i - 1, 'use', anchor);
      if (h === 'next') { if (i < n - 1) help(ctx, i + 1, 'use', anchor); else closePops(); }
      if (h === 'show') showMe(ctx, st, () => { if (ctx.root.isConnected) help(ctx, i, 'use', anchor); });
      if (h === 'again') { LS.del(K_COACH + ctx.def.key); closePops(); coach(ctx, true); }
    });
    const f = el.querySelector('[data-h="show"], [data-h="again"]'); if (f) f.focus({ preventScroll: true });
  }
  // tiny looping demos for the help steps (SMIL; still pictures when "reduce motion" is on)
  function demo(kind) {
    const rm = RM(), A = x => rm ? '' : x;
    const tip = path => `<circle r="13" class="d-tip" cx="0" cy="0">${A(`<animateMotion dur="2.6s" repeatCount="indefinite" path="${path}"/>`)}</circle>`;
    const sticks = (x, y, n, w = 8) => Array.from({ length: n }, (_, i) => `<rect class="d-stick" x="${x + i * (w + 3)}" y="${y}" width="${w}" height="60" rx="2"/>`).join('');
    const ten = (x, y) => sticks(x, y, 10, 3.2) + `<rect x="${x - 2}" y="${y + 26}" width="66" height="7" rx="2" fill="var(--band10)"/>`;
    const D = {
      tap: `${ten(70, 45)}<g opacity="${rm ? 1 : 0}"><rect class="d-box" x="140" y="22" width="150" height="96" rx="14"/><rect x="152" y="34" width="126" height="22" rx="7" fill="var(--accent)"/>` +
        `<rect x="152" y="62" width="126" height="22" rx="7" fill="var(--win2)" stroke="var(--line)"/><rect x="152" y="90" width="126" height="18" rx="7" fill="var(--win2)" stroke="var(--line)"/>` +
        A('<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.4;.5;1" dur="2.6s" repeatCount="indefinite"/>') + `</g>${tip('M140 140 L88 78 L88 78 L88 78')}`,
      drag: `<rect class="d-box" x="18" y="20" width="130" height="110" rx="14"/><rect class="d-box" x="172" y="20" width="130" height="110" rx="14"/>` +
        `<text x="83" y="40" text-anchor="middle" class="d-mut" font-size="13">from</text><text x="237" y="40" text-anchor="middle" class="d-mut" font-size="13">to</text>` +
        `<g>${ten(64, 55)}${A('<animateTransform attributeName="transform" type="translate" values="0 0;0 0;150 0;150 0" keyTimes="0;.2;.75;1" dur="2.6s" repeatCount="indefinite"/>')}</g>${tip('M82 85 L82 85 L232 85 L232 85')}`,
      circle: `${sticks(70, 45, 10)}<ellipse cx="124" cy="75" rx="76" ry="46" class="d-acc" pathLength="100" stroke-dasharray="100" stroke-dashoffset="${rm ? 0 : 100}">${A('<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.7;1" dur="2.6s" repeatCount="indefinite"/>')}</ellipse>` +
        `<text x="250" y="80" class="d-ink" font-size="22" font-weight="700">= 1 ten</text>${tip('M124 29 A76 46 0 1 1 123.9 29')}`,
      paint: Array.from({ length: 8 }, (_, i) => { const t = (0.08 + i * 0.09).toFixed(2); return `<rect class="d-cell" x="${24 + i * 34}" y="30" width="34" height="90"/>` +
        `<rect x="${24 + i * 34}" y="30" width="34" height="90" fill="#9ecbe8" stroke="var(--grid-line)" opacity="${rm && i < 5 ? 1 : 0}">${A(`<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;${t};${(+t + 0.02).toFixed(2)};1" dur="2.6s" repeatCount="indefinite"/>`)}</rect>`; }).join('') + tip('M40 75 L290 75 L290 75'),
      colour: Array.from({ length: 7 }, (_, i) => `<rect class="d-cell" x="${30 + i * 30}" y="20" width="30" height="80" style="fill:${i < 3 ? '#E53935' : '#1E88E5'}"/>`).join('') +
        COLORS.map(([c], i) => `<circle cx="${42 + i * 34}" cy="122" r="12" fill="${c}"/>`).join('') + `<text x="250" y="66" class="d-ink" font-size="20" font-weight="700">0.3 + 0.4</text>${tip('M45 60 L105 60 L105 60 L165 60 L165 60')}`,
      field: `<rect class="d-q" x="100" y="40" width="120" height="70" rx="14"/><text x="160" y="88" text-anchor="middle" font-size="40" font-weight="700" fill="var(--q)">?` +
        `${A('<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.45;.5;1" dur="2.6s" repeatCount="indefinite"/>')}</text>` +
        `<text x="160" y="88" text-anchor="middle" font-size="40" font-weight="700" class="d-ink" opacity="${rm ? 1 : 0}">264${A('<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.45;.5;1" dur="2.6s" repeatCount="indefinite"/>')}</text>${tip('M240 140 L170 80 L170 80 L170 80')}`,
      jump: `<line x1="20" y1="110" x2="300" y2="110" class="d-line"/>` + [40, 110, 180, 250].map(x => `<line x1="${x}" y1="100" x2="${x}" y2="120" class="d-line"/>`).join('') +
        `<path d="M40 104 Q110 10 180 104" class="d-acc" pathLength="100" stroke-dasharray="100" stroke-dashoffset="${rm ? 0 : 100}" style="stroke:var(--jump);stroke-dasharray:100">${A('<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.7;1" dur="2.6s" repeatCount="indefinite"/>')}</path>${tip('M40 104 Q110 10 180 104')}`,
      step: `<circle cx="100" cy="75" r="28" class="d-box"/><text x="100" y="84" text-anchor="middle" font-size="30" class="d-ink">−</text><circle cx="220" cy="75" r="28" class="d-box"/>` +
        `<text x="220" y="85" text-anchor="middle" font-size="30" class="d-ink">+</text><text x="160" y="86" text-anchor="middle" font-size="30" font-weight="700" class="d-ink">Tens</text>${tip('M260 140 L220 75 L220 75 L240 100 L220 75')}`,
      ink: `<rect class="d-box" x="40" y="20" width="240" height="110" rx="14"/><path d="M80 90 C110 40 150 40 170 80 S230 110 250 60" class="d-line" style="stroke:#E53935;stroke-width:5" pathLength="100" stroke-dasharray="100" stroke-dashoffset="${rm ? 0 : 100}">${A('<animate attributeName="stroke-dashoffset" values="100;0;0" keyTimes="0;.7;1" dur="2.6s" repeatCount="indefinite"/>')}</path>${tip('M80 90 C110 40 150 40 170 80 S230 110 250 60')}`,
    };
    return `<svg viewBox="0 0 320 150" aria-hidden="true">${D[kind] || D.tap}</svg>`;
  }
  // "Show me": a ghost finger plays the step's gesture on the real tool (nothing changes in the tool)
  function showMe(ctx, st, after) {
    closePops(); dropCoach();
    const sh = st.show && st.show(ctx); if (!sh || !sh.pts.length || sh.pts.some(p => !p)) { if (after) after(); return; }
    const p0 = sh.pts[0], pts = sh.tap ? [[p0[0] + 80, p0[1] + 90], p0, p0, p0, p0] : sh.pts;
    const tr = document.createElementNS(NS, 'svg'); tr.setAttribute('class', 'wy wy-trail');
    if (!sh.tap) tr.innerHTML = `<polyline points="${pts.map(p => p.join(',')).join(' ')}"/>`;
    const hand = document.createElement('div'); hand.className = 'wy wy-hand'; hand.innerHTML = HAND;
    document.body.append(tr, hand); document.body.classList.add('wy-showing');
    const kf = pts.map((p, i) => ({ transform: `translate(${p[0]}px, ${p[1]}px) scale(${sh.tap && (i === 2 || i === 4) ? 0.82 : 1})` }));
    ctx.toast(st.say);
    const rm = RM(), an = hand.animate(kf, { duration: rm ? 500 : (sh.tap ? 1400 : 2000), easing: 'ease-in-out', fill: 'forwards' });
    an.onfinish = () => setTimeout(() => { hand.remove(); tr.remove(); document.body.classList.remove('wy-showing'); if (after) after(); }, rm ? 100 : 400);
  }

  /* ---------------- the tool's tips: one at a time, only when asked (the ? help's "Show the tips"; Tim, 6 Dec: no tips pop
     up by themselves) */
  function coach(ctx, force) {
    if (!force) return;
    const marks = ctx.def.coach || [], n = marks.length; if (!n) return;
    let i = 0;
    const done = () => { dropCoach(); LS.set(K_COACH + ctx.def.key, 1); };
    const show = () => {
      dropCoach(); if (!ctx.root.isConnected || !ctx.root.offsetParent) return;
      const m = marks[i], r = m.at(ctx); if (!r || !(r.width > 0)) { i++; return i < n ? show() : done(); }
      coachCtx = ctx;
      ringEl = document.createElement('div'); ringEl.className = 'wy wy-ring';
      Object.assign(ringEl.style, { left: r.left - 8 + 'px', top: r.top - 8 + 'px', width: r.width + 16 + 'px', height: r.height + 16 + 'px' });
      coachEl = document.createElement('div'); coachEl.className = 'wy wy-coach'; coachEl.setAttribute('role', 'dialog'); coachEl.setAttribute('aria-live', 'polite'); coachEl.setAttribute('aria-label', 'Tip ' + (i + 1) + ' of ' + n);
      coachEl.innerHTML = `<p><span class="wy-cn">Tip ${i + 1} of ${n}</span>${esc(m.say)}</p><div><button type="button" data-c="skip">Skip tips</button>` +
        `<button type="button" class="pri" data-c="ok">${i < n - 1 ? 'Next tip' : 'Got it'}${icon('check')}</button></div>`;
      document.body.append(ringEl, coachEl);
      place(coachEl, { left: r.left - 8, top: r.top - 8, right: r.right + 8, bottom: r.bottom + 8, width: r.width + 16, height: r.height + 16 }, m.side || 'below');
      coachEl.addEventListener('click', e => { const b = e.target.closest('[data-c]'); if (!b) return; if (b.dataset.c === 'skip') return done(); i++; if (i < n) show(); else done(); });
    };
    setTimeout(show, force ? 30 : 450);
  }
  function resetCoach() { LS.keys(K_COACH).forEach(LS.del); }

  /* ---------------- helpers for help steps and coach marks: drawing units -> screen */
  function P2S(ctx, x, y) { const svg = ctx.svg(); if (!svg || !svg.getScreenCTM()) return null; const p = svg.createSVGPoint(); p.x = x; p.y = y; const q = p.matrixTransform(svg.getScreenCTM()); return [q.x, q.y]; }
  function R2S(ctx, x, y, w, h) { const a = P2S(ctx, x, y), b = P2S(ctx, x + w, y + h); return a && b && { left: a[0], top: a[1], right: b[0], bottom: b[1], width: b[0] - a[0], height: b[1] - a[1] }; }
  const scope = ctx => ctx.win || ctx.root;
  const elC = (ctx, sel) => { const el = scope(ctx).querySelector(sel); if (!el) return null; const r = rectAt(el); return r.width ? [r.left + r.width / 2, r.top + r.height / 2] : null; };
  const elR = (ctx, sel) => { const el = scope(ctx).querySelector(sel); return el ? rectAt(el) : null; };
  const ellipse = (ctx, cx, cy, rx, ry) => Array.from({ length: 25 }, (_, i) => { const a = i / 24 * 2 * Math.PI - Math.PI / 2; return P2S(ctx, cx + rx * Math.cos(a), cy + ry * Math.sin(a)); });
  const HELPBTN = { at: ctx => elR(ctx, '.wyhelp'), say: 'Stuck? Tap ? any time for step-by-step help.', side: 'below' };

  /* ================================================================ the floating window (a player .panel) */
  const navTop = () => (window.AwsajNav && window.AwsajNav.top && !document.body.classList.contains('dock-zoom')) ? window.AwsajNav.top : 0;
  const area = () => (window.AwsajAplus && window.AwsajAplus.area ? window.AwsajAplus.area() : { l: 4, t: navTop() + 4, r: window.innerWidth - 4, b: window.innerHeight - 64 - 4 });   // A+: between its header and bar
  // the problem in view (the picked one, the You Do pop-up, the sheet's problem): the window tries not to cover it
  function problemRect() {
    const pick = document.querySelector('#ydpop:not([hidden]) .ypi') || sheetFocus() || document.querySelector('#stage section.on .picked');
    const el = pick || document.querySelector('#stage section.on .wcell, #stage section.on .acell, #stage section.on .ccell, #stage section.on .ylist > li, #stage section.on .ecell');
    if (!el) return null;
    const r = el.getBoundingClientRect(); return r.width ? r : null;
  }
  function keepOn(p) {
    if (!p || !p.isConnected || p.dataset.docked === '1') return;
    const A = area();
    let w = p.offsetWidth, h = p.offsetHeight;
    if (w > A.r - A.l) { w = A.r - A.l; p.style.width = w + 'px'; }
    if (h > A.b - A.t) { h = A.b - A.t; p.style.height = h + 'px'; }
    let x = p.offsetLeft, y = p.offsetTop;
    if (x + w > A.r) x = A.r - w; if (x < A.l) x = A.l;
    if (y + h > A.b) y = A.b - h; if (y < A.t) y = A.t;
    p.style.left = Math.round(x) + 'px'; p.style.top = Math.round(y) + 'px';
    p.style.maxWidth = 'none'; p.style.maxHeight = 'none';
    const b = p.querySelector('.pb2'); if (b) { b.style.maxHeight = 'none'; b.style.zoom = ''; }
  }
  // the window's natural height for a width: title bar + header + the picture at its own shape
  function naturalH(p, ctx, w) {
    const ph = (p.querySelector('.ph') || {}).offsetHeight || 64, top = (ctx.v.vals.parentNode.offsetHeight || 80) + (ctx.v.bar.offsetHeight || 76) + (ctx.root.classList.contains('wy-sayon') ? 0 : (ctx.v.say.offsetHeight || 0)), note = ctx.v.note.offsetHeight || 0;
    const picW = Math.max(100, w - 34);
    return Math.round(ph + top + note + 22 + HH(ctx) + picW * ctx.H / ctx.W);
  }
  function placeWin(p, ctx, keep) {
    const A = area(), AW = A.r - A.l, AH = A.b - A.t, def = ctx.def;
    if (keep && keep.width) {
      p.style.width = keep.width; p.style.height = keep.height; p.style.left = keep.left; p.style.top = keep.top; keepOn(p); return;
    }
    const band = def.place === 'band';
    // wide by default (tool audit fault 5, 11 Dec): at half the screen the picture was a thumbnail and the buttons wrapped
    let w = clamp(def.winW ? def.winW(ctx, AW) : (band ? Math.min(1400, AW) : Math.min(1120, AW * 0.7)), 420, AW);
    if (!band && !def.small) w = Math.max(w, Math.min(AW, 1000, AW * 0.75));   // never a thumbnail window (def.small: a timer, dice)
    p.style.width = Math.round(w) + 'px'; fit(ctx);
    let h = clamp(naturalH(p, ctx, w), 260, AH);
    const pr = problemRect(), MINH = Math.min(AH, band ? 380 : 420);
    // the window sits beside or under the problem in view when the free space there is big enough to use the tool
    let x = A.r - w, y = band ? A.b - h : A.t + Math.max(0, (AH - h) * 0.15);
    if (pr) {
      const right = A.r - pr.right - 10, left = pr.left - A.l - 10, below = A.b - pr.bottom - 10, above = pr.top - A.t - 10;
      const ov = (xx, yy, ww, hh) => Math.max(0, Math.min(xx + ww, pr.right) - Math.max(xx, pr.left)) * Math.max(0, Math.min(yy + hh, pr.bottom) - Math.max(yy, pr.top));
      const opts = [];
      // beside the problem only when that leaves the tool most of its width (tool audit fault 5)
      const side0 = Math.min(w, Math.max(600, w * 0.9));
      if (!band && right >= side0) { const ww = Math.min(w, right), hh = clamp(naturalH(p, ctx, ww), 260, AH); opts.push([A.r - ww, A.t + Math.max(0, Math.min(pr.top - A.t, AH - hh)), ww, hh]); }
      if (!band && left >= side0) { const ww = Math.min(w, left), hh = clamp(naturalH(p, ctx, ww), 260, AH); opts.push([A.l, A.t + Math.max(0, Math.min(pr.top - A.t, AH - hh)), ww, hh]); }
      if (below >= MINH) { const hh = Math.min(h, below); opts.push([A.r - w, A.b - hh, w, hh]); }
      if (above >= MINH) { const hh = Math.min(h, above); opts.push([A.r - w, A.t, w, hh]); }
      opts.push([x, y, w, h], [A.l, y, w, h], [x, band ? A.t : A.b - h, w, h], [A.l, band ? A.t : A.b - h, w, h]);
      let best = opts[0], bo = Infinity; opts.forEach(o => { const v = ov(o[0], o[1], o[2], o[3]); if (v < bo - 1) { bo = v; best = o; } });
      [x, y, w, h] = best;
    }
    p.style.width = Math.round(w) + 'px'; p.style.height = Math.round(h) + 'px';
    p.style.left = Math.round(x) + 'px'; p.style.top = Math.round(y) + 'px';
    keepOn(p);
  }
  function winChrome(p, ctx) {
    const ph = p.querySelector('.ph'), pt = p.querySelector('.ph .pt'), btns = p.querySelector('.ph .pbtns');
    p.classList.add('wyp', 'wy'); p.dataset.tk = ctx.def.key; p.dataset.place = ctx.def.place || 'tab';
    p.style.setProperty('--z', ctx.z);
    if (pt && ctx.def.icon && !pt.querySelector('.wyico')) pt.insertAdjacentHTML('afterbegin', `<span class="wyico" aria-hidden="true">${ctx.def.icon}</span>`);
    // the title bar holds only the title and close (TOOLS_PLAN, 4 Dec): help, pen, A− / A+ and Feedback are in the bottom
    // bar's gear (the player's own title-bar buttons stay wired but are hidden by tk.css)
    void btns;
    const lab = (sel, t) => { const b = p.querySelector(sel); if (b) { b.title = t; b.setAttribute('aria-label', t); } return b; };
    // the feedback button is a pill with its word ("Feedback"), so teachers find it (the curriculum lead, Dec 2026);
    // in a narrow title bar (an A+ tab) only the icon shows, still a 44 px pill with an outline
    const fbb = lab('.ph .pfb', 'Feedback on this tool');
    if (fbb) { fbb.title = 'Feedback on this tool: tell us what is wrong or what you need'; fbb.classList.add('wyfbp'); fbb.innerHTML = FBPILL();
      fbb.onclick = e => { e.stopPropagation(); feedback(ctx, e.currentTarget); }; }
    [['.ph .sm', 'down']].forEach(([s, n]) => { const b = p.querySelector(s); if (b) b.innerHTML = icon(n); });   // A− / A+ stay text (the curriculum lead)
    lab('.ph .zm', 'Smaller writing').onclick = e => { e.stopPropagation(); ctx.setZoom(ctx.z - 0.15); };
    lab('.ph .zp', 'Bigger writing').onclick = e => { e.stopPropagation(); ctx.setZoom(ctx.z + 0.15); };
    const x = lab('.ph .x', 'Close');
    x.innerHTML = icon('close');
    x.onclick = e => { e.stopPropagation(); closeWin(p, true); };
    // resize: the round ⇲ handle sets the window's size (the tool is redrawn to fit, never scaled)
    const rz = document.createElement('b'); rz.className = 'wyrz'; rz.title = 'Drag to make the tool bigger or smaller'; rz.innerHTML = icon('resize'); p.appendChild(rz);
    let r0 = null;
    rz.addEventListener('pointerdown', e => { e.stopPropagation(); e.preventDefault(); rz.setPointerCapture(e.pointerId); if (p.dataset.docked === '1' && window.AwsajDock) window.AwsajDock.undock(p); r0 = { x: e.clientX, y: e.clientY, w: p.offsetWidth, h: p.offsetHeight }; });
    rz.addEventListener('pointermove', e => { if (!r0) return; e.stopPropagation(); const A = area();
      p.style.width = clamp(r0.w + e.clientX - r0.x, 380, A.r - p.offsetLeft) + 'px'; p.style.height = clamp(r0.h + e.clientY - r0.y, 240, A.b - p.offsetTop) + 'px'; });
    const end = () => { if (r0) { r0 = null; keepOn(p); } };
    rz.addEventListener('pointerup', end); rz.addEventListener('pointercancel', end);
    p._fit = () => keepOn(p);
    p._wyFit = () => { if (p.dataset.docked === '1') return; const h = naturalH(p, ctx, p.offsetWidth), A = area(); if (Math.abs(h - p.offsetHeight) > 4) p.style.height = clamp(h, 240, A.b - A.t) + 'px'; keepOn(p); };
    // A+ / A− on a floating window: the window grows (or shrinks) with the writing, so the picture grows and still fits (tool audit A8)
    p._wyZoom = (z0, z1) => { if (p.dataset.docked === '1' || p.parentElement !== document.body || !z0 || z0 === z1) return; const A = area();
      p.style.width = Math.round(clamp(p.offsetWidth * z1 / z0, 380, A.r - A.l)) + 'px'; fit(ctx); };
    p._tkH = w => naturalH(p, ctx, w);
    p._tkWant = () => wantH(ctx);
  }
  function closeWin(p, byX) {
    const ctx = p._tk; if (ctx) { if (byX) ctx.close(); else { persist(ctx, true); ctx.destroy(); } }
    if (coachCtx === ctx) dropCoach();
    if (pop && pop._ctx === ctx) closePops();
    p.remove();
  }
  /* a tool opened with no set-up (the Tools menu, All tools): the focused problem's own set-up for this tool, when it has
     one (its best tools, its support card's tools, its old .gtools row); the 100 square in a lesson about multiples of N
     shades the multiples of N. Otherwise nothing (the tool's own defaults). (tool_read, item 8) */
  const PIECES = ['pv100', 'pv10', 'pv1'];
  // Settings > Tools > "When a tool opens" (Tim, 28 Nov): blank (the default) or with this problem's numbers.
  // Automated test browsers keep the problem's numbers, as before.
  // ON for everyone (Tim 14 Dec: "always have the problems loaded on the tool when it opens"); a new key, so a teacher who
  // had the old default (off) gets the problem loaded too. Settings > Tools can still turn it off on this device.
  const LOADP = 'awsajTK:loadProblem2';
  function loadProblem() { try { return localStorage.getItem(LOADP) !== 'false'; } catch (e) { return true; } }
  function setLoadProblem(on) { try { localStorage.setItem(LOADP, on ? 'true' : 'false'); } catch (e) { /* private mode */ } }
  function setupFor(key) {
    const def = DEFS[key]; if (!def) return null;
    const keys = [key].concat(key === def.key ? (def.aliases || []).filter(a => !PIECES.includes(a)) : []);
    try { if (window.AwsajPlayer.offNow().some(o => keys.includes(o.k) || keys.includes(o.was))) return null; } catch (e) { /* no player */ }      // taken off by the tool check: not with that set-up
    const list = [], add = (el, a) => { let l = []; try { l = JSON.parse(el.dataset[a] || '[]'); } catch (e) { l = []; } if (Array.isArray(l)) list.push(...l.filter(c => c && typeof c === 'object')); };
    try {
      document.querySelectorAll('#guide > .gbest-top, #guideBody > .gbest-top').forEach(el => add(el, 'best'));
      const th = document.querySelector('#guideBody .gthis'), qs = th ? th.querySelectorAll('.gq') : [];
      const host = th && (qs.length > 1 ? th.querySelector('.gq.gpick') : th);
      if (host) {
        host.querySelectorAll('.gbest').forEach(el => add(el, 'best'));
        host.querySelectorAll('.gstool').forEach(el => add(el, 'best'));
        host.querySelectorAll('.gtools').forEach(el => add(el, 'tools'));
      }
    } catch (e) { /* no guide */ }
    const real = c => Object.keys(c).some(x => x !== 'k' && x !== 'label');
    const hit = list.find(c => keys.includes(c.k) && real(c));
    if (hit) { const c = Object.assign({}, hit); if (c.k !== key) c.k = key; return c; }
    { const c = window.AwsajAlways && window.AwsajAlways.setup(def.key); if (c) return Object.assign({}, c, { k: key }); }      // Column method, Area model: the problem's own sum
    if (def.key === 'hundred') {
      const L = window.LESSON || {}, txt = (L.notes || []).join(' ').replace(/&quot;/g, '"');
      const m = txt.match(/"k":\s*"hundred"[^}]*?"multiples":\s*(\d+)/) || String(L.title || '').match(/\bmultiples of (\d+)\b/i);
      if (m && +m[1] > 1 && +m[1] <= 50) return { k: key, multiples: +m[1] };
    }
    return null;
  }
  // open (or replace) the tool's window; with no cfg a second press closes it, like every player tool
  function closeOther(key) { const d = DEFS[key], el = d && document.getElementById(d.winId || ('p-' + d.key)); if (el) closeWin(el, false); return !!el; }
  function openWin(key, cfgRaw) {
    const AP = window.AwsajPlayer, def = DEFS[key]; if (!AP || !AP.panel || !def) return null;
    // merged tools (tool audit, Tim 11 Dec): a tool can hand a set-up to the tool that now does its job (Share mat and
    // Counters for a ÷ problem -> Share and group). def.redirect(cfg, problem) -> { k, ...cfg } or null
    if (def.redirect && !(cfgRaw && (cfgRaw._noRedirect || cfgRaw._as))) {
      let to = null; try { to = def.redirect(norm(cfgRaw), probInfo()); } catch (e) { to = null; }
      if (to && to.k && to.k !== key && DEFS[to.k]) { const o = closeOther(key); void o; return openWin(to.k, Object.assign({}, to, { _noRedirect: true, _from: key })); }
    }
    let cfg = norm(cfgRaw), steps = null;
    // _as: a sister tool's button (doSwap): the number it showed, as it is (not the problem's set-up, not an offer)
    const as = !!cfg._as; delete cfg._as;
    let has = Object.keys(cfg).length > 0;
    const offer = !as && real(cfg) ? cfg : null;      // the ★ chip's set-up: "Load this problem" loads it (when the problem data has none)
    const id = def.winId || ('p-' + def.key), old = document.getElementById(id);
    // opened by the player for a new problem: auto, unless the teacher had opened this tool (a clicked tool stays clicked)
    const auto = AUTO && (!old || old.dataset.tkAuto === '1');
    // with the setting on, the tool opens loaded: the same set-up as "Load this problem" (whole problem, answer hidden)
    if (!as && loadProblem() && (offer || !old)) { const r = resolve(key, offer); if (r) { cfg = r.cfg; steps = r.steps; has = true; } }
    else if (offer) cfg = { k: cfg.k || key };   // blank: the tool's own start
    let keep = null;
    if (old) {
      if (!has) { closeWin(old, false); return null; }
      keep = old.dataset.docked === '1' ? null : { left: old.style.left, top: old.style.top, width: old.style.width, height: old.style.height };
      closeWin(old, false);
    }
    const title = cfg.label ? fracText(String(cfg.label)) : esc(def.titleFor ? def.titleFor(key, cfg) : def.title);   // titleFor: wave 1A (an alias with its own title)
    let ctx = null;
    AP.panel(id, title, body => {
      const p = body.closest('.panel') || body.parentNode;
      p.classList.add('wyp', 'wy'); p.style.width = '860px'; p.style.height = '600px';
      ctx = mount(key, body, cfg, { win: p, offer, steps, as });
    });
    const p = document.getElementById(id);
    if (!p || !ctx) return ctx;
    if (auto) p.dataset.tkAuto = '1'; else delete p.dataset.tkAuto;
    winChrome(p, ctx);          // after panel() has wired its own title-bar buttons: the kit's A− / A+ / 💬 / ✕ replace them
    const body = p.querySelector('.pb2'); if (body) body.style.zoom = '';
    placeWin(p, ctx, keep);
    fit(ctx);
    requestAnimationFrame(() => { if (p.isConnected) { if (!keep) { const A = area(), h = clamp(naturalH(p, ctx, p.offsetWidth), 260, A.b - A.t); if (h < p.offsetHeight - 4) p.style.height = h + 'px'; } keepOn(p); fit(ctx); } });
    return ctx;
  }
  // the tool in any box, set up for the problem as openWin does (its sister tool when that one does the job): the Steps tab of an MW4K sheet
  function embed(key, host, cfgRaw) {
    let def = DEFS[key], k = key, c = cfgRaw; if (!def) return null;
    if (def.redirect) { let to = null; try { to = def.redirect(norm(c), probInfo()); } catch (e) { to = null; } if (to && to.k && to.k !== key && DEFS[to.k]) { k = to.k; c = to; } }
    c = norm(c); delete c._noRedirect; const offer = real(c) ? c : null, r = resolve(k, offer);
    return mount(k, host, r ? r.cfg : c, { offer, steps: r ? r.steps : null });
  }
  if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener('loadingdone', () => LIVE.forEach(wordsFit));      // the real font is not as wide as the stand-in
  window.addEventListener('resize', () => LIVE.forEach(ctx => { if (ctx.win) keepOn(ctx.win); fit(ctx); }));

  /* ================================================================ registry, switch, settings */
  const beta = () => LS.get(K_BETA, 1) !== 0;
  function wants(k) { const d = DEFS[k]; return !!d && beta() && d.beta !== false; }
  const AwsajTool = window.AwsajTool = {
    define(def) {
      if (!def || !def.key) return;
      DEFS[def.key] = def; (def.aliases || []).forEach(a => { DEFS[a] = def; });
      // the old implementation stays selectable: ⚙ "New tools (beta)" off opens it
      const X = window.LESSON_TOOLS_EXTRA;
      [def.key].concat(def.aliases || []).forEach(k => {
        if (!X || !X[k] || X[k]._wy) return;
        const old = X[k][1];
        X[k][1] = function (c) { return wants(k) ? openWin(k, c) : old.apply(this, arguments); };
        X[k]._wy = true; X[k]._old = old;
      });
      return def;
    },
    defs: DEFS,
  };
  function addSettings() {
    const m = document.getElementById('dockMenu'); if (!m || m.querySelector('.wyset')) return !!m;
    const box = document.createElement('div'); box.className = 'wyset';
    box.innerHTML = `<div class="dmg">Tools:</div><label><input type="checkbox" data-wy="beta"> ✨ New tools (beta): the redesigned tools in the new touch design</label>` +
      `<div class="dmg">Tool colors:</div><label class="dmi"><input type="radio" name="wyTheme" value="light"> Light</label><label class="dmi"><input type="radio" name="wyTheme" value="dark"> Dark</label><label class="dmi"><input type="radio" name="wyTheme" value="auto"> Like this device</label>` +
      '';
    m.appendChild(box);
    const sync = () => { box.querySelector('[data-wy="beta"]').checked = beta(); box.querySelectorAll('[name="wyTheme"]').forEach(r => { r.checked = r.value === theme.get(); }); };
    box.querySelector('[data-wy="beta"]').onchange = e => { LS.set(K_BETA, e.target.checked ? 1 : 0); toastP(e.target.checked ? 'New tools on: open a tool again to see it' : 'Old tools on: open a tool again to see it'); };
    box.querySelectorAll('[name="wyTheme"]').forEach(r => { r.onchange = () => theme.set(r.value); });
    const cfgBtn = document.getElementById('dockCfg'); if (cfgBtn) cfgBtn.addEventListener('click', sync);
    sync(); return true;
  }
  const toastP = t => { try { window.AwsajPlayer.nav.toast(t); } catch (e) { /* no player */ } };
  (function waitMenu() { let n = 0; const iv = setInterval(() => { if (addSettings() || ++n > 120) clearInterval(iv); }, 250); })();

  /* Adding and subtracting start with the smallest place (Ana, 28 Dec 2026): the ones, then the tens; the dirhams, then the
     riyals. These lessons teach a different way (jump the tens first, add the wholes first), so their tools keep that way. */
  const BIG_FIRST = /^g2-add-and-subtract-within-100-on-a-number-line/;
  const bigFirst = () => BIG_FIRST.test((location.pathname.match(/\/lessons\/([^/]+)\//) || [])[1] || '');
  // the place of a number with one digit that is not 0: 300 -> 2, 40 -> 1, 7 -> 0, 0.2 -> -1; null for 25
  function onePlace(v) { const [i, d] = String(Math.round(Math.abs(v) * 1e6) / 1e6).split('.'), s = i.replace(/^0+/, '') + (d || ''), t = s.replace(/^0+|0+$/g, ''); if (t.length !== 1) return null; return d ? -(d.length) : i.length - 1; }
  // jump sizes, or the parts of a number, with the smallest place first: [30, 5, 3] -> [5, 3, 30]. Other lists stay as they are
  function onesFirst(l) {
    const p = l.map(onePlace); if (l.length < 2 || bigFirst() || p.includes(null) || p.some((x, i) => i && x > p[i - 1])) return l;
    return l.map((v, i) => ({ v, i })).sort((a, b) => p[a.i] - p[b.i] || a.i - b.i).map(x => x.v);
  }
  window.AwsajTK = {
    define: AwsajTool.define, defs: DEFS, open: openWin, mount, embed, wants, beta, setBeta: on => LS.set(K_BETA, on ? 1 : 0),
    live: () => [...LIVE], closePops, fbTags: TOOL_FB_TAGS, fbAsk: TOOL_FB_ASK, fbFlush, popup, resetCoach, theme, place: k => (DEFS[k] || {}).place || null,
    // for tool defs
    setupFor, loadProblem, setLoadProblem, problemChanged,
    // the shared frame (TOOLS_PLAN, 4 Dec): load config resolution, models, touch, steps timing (tests shorten it)
    resolve, prepare, models, touch, guideSteps, probEl, slideEl, partEl, textOf, numsIn, timing: TKX, probExpr, EQ, FJ, FS,
    util: { bigFirst, onesFirst, esc, clamp, fmt, num, int, parseNum, norm, grade, fracHTML, fracText, T, icon, NS, COLORS, P2S, R2S, elC, elR, ellipse, HELPBTN, svgPt, hitAt, pt, rectAt, size: ctxSize, LS, jumpHead },
  };
})();
