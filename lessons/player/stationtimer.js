/* Station timer (Tim, 5 Dec; SPED_ELL_DECISIONS.md "Station rotation" and "Stations timing").
   ONE timer for the Stations page (home/stations.js, loaded by index.html) and the lesson player (slides, sheet / PDF,
   the paper player; loaded by lessons/player/player.js), so the settings and the running round are the same everywhere.
   - Settings: groups 2 or 3, minutes 15 / 18 / 20 (15 by default; 2 groups: about 22), kept on this device in
     localStorage "awsaj_stations" (with the Stations page's independent work choice).
   - The round: localStorage "awsaj_stations_timer" {round, run, endAt, left, up, done, vis, upd}. A running round is kept
     as its absolute end time (endAt, ms), so every tab and every reload shows the same time and nothing drifts. At 0 the
     round is over: "Time is up: rotate" (red) and the rotation moves to the next round; after the last one, "Rotation
     done". Any tab that sees the end first writes it; the result is the same whichever tab does it.
   - In the player: hidden until the teacher starts it (the "Stations timer" button in the top bar, or More >
     Stations timer), or a round is already running (started on the Stations page). Then a compact chip in the top bar
     (never over the slide); a tap opens a small panel: the time, Start / Pause / Reset, groups, minutes and which group
     goes where this round. Close (X) hides it; a running round keeps going and the chip comes back at time up.
   - The full-screen link (fullscreen-link.js) carries the timer in the URL (?stimer=...), so the new tab shows the
     same running timer. No sound.
   API: window.AwsajStationTimer = { state, start, pause, reset, setOpt, opts, subscribe, encode, adopt, ROT, NAME, COL } */
(function () {
  'use strict';
  if (window.AwsajStationTimer) return;
  const OKEY = 'awsaj_stations', TKEY = 'awsaj_stations_timer', STALE = 3 * 3600e3;
  const ROT = { 3: [['L', 'S', 'I'], ['I', 'L', 'S'], ['S', 'I', 'L']], 2: [['L', 'I'], ['I', 'L']] };
  const NAME = { L: 'Lesson', S: 'Small group instruction', I: 'Independent practice' };
  const WHO = { L: 'teacher', S: 'instructional assistant', I: 'on their own' };
  const COL = { L: '#1A1614', S: '#0F7C7A', I: '#6B4FBB' };
  const now = () => Date.now();
  const rd = k => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
  const wr = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } };

  // ---------- settings (shared with the Stations page)
  function opts() {
    const o = rd(OKEY) || {};
    return { groups: o.groups === 2 ? 2 : 3, min: [15, 18, 20, 22].indexOf(o.min) >= 0 ? o.min : 15, work: ['warmup', 'sheet', 'homework', 'ixl'].indexOf(o.work) >= 0 ? o.work : 'warmup' };
  }
  const minsFor = g => g === 2 ? [15, 18, 20, 22] : [15, 18, 20];
  // a new setting starts the rotation again (as on the Stations page); 3 groups x 15 or 2 groups x about 22
  function setOpt(k, v) {
    const o = Object.assign({}, rd(OKEY) || {}, opts());
    o[k] = v;
    if (k === 'groups' && v === 3 && o.min === 22) o.min = 15;
    if (k === 'groups' && v === 2 && o.min === 15) o.min = 22;
    if (minsFor(o.groups).indexOf(o.min) < 0) o.min = 15;
    wr(OKEY, o);
    if (k === 'groups' || k === 'min') reset(); else emit();
  }

  // ---------- the round
  const fresh = (o, vis) => ({ round: 0, run: false, up: false, done: false, endAt: 0, left: o.min * 60, vis: vis || 'auto', upd: now() });
  function raw() {
    const o = opts(), n = now(); let t = rd(TKEY);
    if (!t || typeof t !== 'object' || typeof t.round !== 'number') return fresh(o);
    if (n - (t.run ? t.endAt : t.upd) > STALE) return fresh(o);       // yesterday's rotation: start again
    if (t.round >= o.groups) t.round = o.groups - 1;
    // the end of a round: the same result in every tab (written with the end time, not this tab's time)
    if (t.run && n >= t.endAt) {
      const last = t.round >= o.groups - 1;
      t = { round: last ? t.round : t.round + 1, run: false, up: true, done: last, endAt: 0, left: o.min * 60, vis: t.vis === 'closed' ? 'auto' : t.vis, upd: t.endAt };
      wr(TKEY, t);
    }
    return t;
  }
  function state() {
    const o = opts(), t = raw();
    const left = t.run ? Math.max(0, (t.endAt - now()) / 1000) : Math.min(o.min * 60, Math.max(0, +t.left || o.min * 60));
    const active = !!(t.run || t.up || t.done || t.round > 0 || left < o.min * 60 - 0.5);
    return { groups: o.groups, min: o.min, round: t.round, run: !!t.run, up: !!t.up, done: !!t.done, endAt: t.endAt || 0, left, upd: t.upd || 0, vis: t.vis || 'auto', active,
      shown: t.vis === 'open' || (t.vis !== 'closed' && active), paused: !t.run && !t.up && !t.done && left < o.min * 60 - 0.5 };
  }
  const save = (s, ch) => { const t = { round: s.round, run: s.run, up: s.up, done: s.done, endAt: s.endAt, left: s.left, vis: s.vis, upd: now() }; Object.assign(t, ch); wr(TKEY, t); emit(); };
  function start(vis) {
    const s = state(); if (s.done || s.run) return;
    const left = s.up || s.left <= 0 ? s.min * 60 : s.left;
    save(s, { run: true, up: false, done: false, left, endAt: now() + left * 1000, vis: vis || (s.vis === 'closed' ? 'auto' : s.vis) });
  }
  function pause(vis) { const s = state(); if (!s.run) return; save(s, { run: false, left: s.left, endAt: 0, vis: vis || s.vis }); }
  function reset(vis) { const s = state(); wr(TKEY, fresh(opts(), vis || s.vis)); emit(); }
  function setVis(v) { const s = state(); if (s.vis !== v) save(s, { vis: v, upd: s.upd }); }

  // ---------- one tick for every view on this page (4 a second) and other tabs' changes
  const subs = [];
  let iv = 0;
  function emit() { const s = state(); subs.slice().forEach(f => { try { f(s); } catch (e) { } }); }
  function subscribe(f) {
    subs.push(f); if (!iv) iv = setInterval(emit, 250);
    try { f(state()); } catch (e) { }
    return () => { const i = subs.indexOf(f); if (i >= 0) subs.splice(i, 1); if (!subs.length) { clearInterval(iv); iv = 0; } };
  }
  addEventListener('storage', e => { if (e.key === TKEY || e.key === OKEY) emit(); });

  // ---------- the URL (the full-screen link): groups-min-round-flag-number-updated-vis
  //   flag r: running (number = end time, ms), p: stopped or paused (number = seconds left x 10), u: time up, d: done
  function encode() {
    const s = state();
    const f = s.run ? 'r' : s.done ? 'd' : s.up ? 'u' : 'p';
    return [s.groups, s.min, s.round, f, s.run ? s.endAt : Math.round(s.left * 10), s.upd, s.vis.charAt(0)].join('-');
  }
  function adopt(str) {
    const m = /^([23])-(\d{2})-(\d)-([rpud])-(\d+)-(\d+)-([aoc])$/.exec(String(str || '')); if (!m) return false;
    const g = +m[1], mi = +m[2], r = +m[3], f = m[4], num = +m[5], upd = +m[6], vis = { a: 'auto', o: 'open', c: 'closed' }[m[7]];
    if (minsFor(g).indexOf(mi) < 0 || r >= g) return false;
    const cur = rd(TKEY);
    if (cur && typeof cur.upd === 'number' && cur.upd >= upd) return false;     // this device has a newer change
    const o = Object.assign({}, rd(OKEY) || {}, { groups: g, min: mi }); wr(OKEY, o);
    wr(TKEY, { round: r, run: f === 'r', up: f === 'u' || f === 'd', done: f === 'd', endAt: f === 'r' ? num : 0, left: f === 'r' ? mi * 60 : num / 10, vis, upd });
    emit(); return true;
  }

  const T = window.AwsajStationTimer = { state, start, pause, reset, setOpt, setVis, opts, subscribe, encode, adopt, ROT, NAME, WHO, COL, minsFor };
  const fmt = s => { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  T.fmt = fmt;

  /* ======================================================================================= the lesson player */
  if (!window.AwsajPlayer) return;            // the Stations page draws its own (home/stations.js)
  const root = document.documentElement;
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const TIMER = '<line x1="10" x2="14" y1="2" y2="2"/><line x1="12" x2="15" y1="14" y2="11"/><circle cx="12" cy="14" r="8"/>';   // Lucide timer
  const XI = '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>', UPI = '<path d="m18 15-6-6-6 6"/>';
  const svg = (inner, w) => `<svg viewBox="0 0 24 24" width="${w || 20}" height="${w || 20}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${inner}</svg>`;

  // the URL from the full-screen link: this tab starts from it (unless this device has a newer change)
  const q = (location.search.match(/[?&]stimer=([^&#]+)/) || [])[1];
  if (q) adopt(decodeURIComponent(q));

  const CSS = `
#stChip{display:inline-flex;align-items:center;gap:7px;height:44px;min-width:44px;padding:0 12px;margin-left:auto;margin-right:8px;border-radius:12px;border:2px solid #9AA0AC;background:#fff;color:#1A1614;font:700 17px Lexend,'Segoe UI',sans-serif;white-space:nowrap;cursor:pointer;flex:none;box-sizing:border-box;touch-action:manipulation}
#stChip:focus-visible,#stPanel button:focus-visible,#stPanel a:focus-visible{outline:3px solid #1F5FA8;outline-offset:2px}
#stChip.off{padding:0;justify-content:center;width:44px;border-color:#C9CCD3}
#stChip .st-c-t{font-variant-numeric:tabular-nums}
#stChip small{font:600 13px Lexend,'Segoe UI',sans-serif;color:#454A55}
#stChip.run{border-color:#1F5FA8}
#stChip.pause{border-style:dashed}
#stChip.up{background:#B3261E;border-color:#B3261E;color:#fff}
#stChip.up small{color:#fff}
#stChip.done{background:#E7F3E8;border-color:#2E7D32;color:#1B5E20}
#stChip ~ #coachChip,#stChip ~ #apHdrPrint,#stChip ~ #navPrint{margin-left:0!important}
#stPanel{position:fixed;z-index:85;box-sizing:border-box;background:#fff;color:#1A1614;border-radius:14px;box-shadow:0 12px 40px rgba(0,0,0,.3);border:1px solid #C9CCD3;padding:12px 14px;font:16px Lexend,'Segoe UI',sans-serif;overflow:auto;display:grid;gap:10px;align-content:start}
#stPanel[hidden]{display:none}
#stPanel .st-h{display:flex;align-items:center;gap:8px}
#stPanel .st-h b{flex:1;font-size:18px}
#stPanel .st-ib{width:44px;height:44px;border-radius:10px;border:1.5px solid #C9CCD3;background:#fff;color:#1A1614;display:inline-flex;align-items:center;justify-content:center;cursor:pointer;flex:none}
#stPanel .st-clock{border:2px solid #1A1614;border-radius:12px;padding:8px 12px;display:grid;gap:2px}
#stPanel .st-clock.up{background:#B3261E;border-color:#B3261E;color:#fff}
#stPanel .st-clock.done{background:#E7F3E8;border-color:#2E7D32;color:#1B5E20}
#stPanel .st-time{font-size:40px;font-weight:800;line-height:1.05;font-variant-numeric:tabular-nums}
#stPanel .st-clock.up .st-time,#stPanel .st-clock.done .st-time{font-size:28px}
#stPanel .st-round{font-size:14px;font-weight:600}
#stPanel .st-btns{display:flex;gap:8px;flex-wrap:wrap}
#stPanel .st-btn{min-height:44px;padding:0 16px;border-radius:10px;border:2px solid #1A1614;background:#fff;color:#1A1614;font:700 16px Lexend,'Segoe UI',sans-serif;cursor:pointer}
#stPanel .st-btn.pri{background:#1F5FA8;border-color:#1F5FA8;color:#fff}
#stPanel .st-btn:disabled{opacity:.5;cursor:default}
#stPanel .st-opt{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:14px;font-weight:600;color:#454A55}
#stPanel .st-seg{display:inline-flex;border:1.5px solid #9AA0AC;border-radius:10px;overflow:hidden}
#stPanel .st-seg button{min-width:44px;min-height:40px;border:0;border-left:1.5px solid #9AA0AC;background:#fff;color:#1A1614;font:700 16px Lexend,'Segoe UI',sans-serif;cursor:pointer}
#stPanel .st-seg button:first-child{border-left:0}
#stPanel .st-seg button[aria-pressed=true]{background:#1A1614;color:#fff}
#stPanel .st-k{font-size:13px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#454A55;margin:0}
#stPanel .st-rot{list-style:none;margin:0;padding:0;display:grid;gap:5px}
#stPanel .st-rot li{display:flex;align-items:center;gap:8px;font-size:15px}
#stPanel .st-rot li b{min-width:66px}
#stPanel .st-rot li span{flex:1;color:#fff;border-radius:8px;padding:6px 10px;font-weight:700}
#stPanel .st-rot li small{display:block;font-weight:500;font-size:12.5px}
#stPanel .st-link{font-size:14px;color:#1F5FA8;font-weight:600}
@media print{#stChip,#stPanel{display:none!important}}`;

  let chip = null, panel = null, open = false, S = state(), linked = false, barAdded = false;
  // the lesson (for the Stations page link): /lessons/<slug>/, or the paper player's back=lessons/<slug>/
  const slug = (location.pathname.match(/\/lessons\/([a-z0-9-]+)\/[^/]*$/) || [])[1] ||
    ((decodeURIComponent((location.search.match(/[?&]back=([^&#]+)/) || [])[1] || '')).match(/lessons\/([a-z0-9-]+)/) || [])[1] || '';
  const siteRoot = (() => { const m = location.pathname.match(/^(.*\/)lessons\//); return m ? m[1] : '/'; })();

  function host() {
    // next to the pacing chip (top bar, or the thin strip when the top is folded); else left of Print
    const cc = $('coachChip');
    if (cc && cc.parentElement && cc.getClientRects().length) return [cc.parentElement, cc];
    if (root.classList.contains('aplus') && $('aphdr') && $('apHdrPrint')) return [$('aphdr'), $('apHdrPrint')];
    if ($('navbar') && $('navPrint')) return [$('navbar'), $('navPrint')];
    return null;
  }
  function ensure() {
    if (!document.body) return;
    if (!$('stCss')) { const st = document.createElement('style'); st.id = 'stCss'; st.textContent = CSS; document.head.appendChild(st); }
    if (!chip) {
      chip = document.createElement('button'); chip.type = 'button'; chip.id = 'stChip'; chip.setAttribute('aria-haspopup', 'dialog'); chip.setAttribute('aria-expanded', 'false');
      chip.addEventListener('click', e => { e.stopPropagation(); if (!S.shown) { setVis('open'); expand(true); } else expand(!open); });
      chip.addEventListener('pointerdown', e => e.stopPropagation());
    }
    if (!panel) {
      panel = document.createElement('div'); panel.id = 'stPanel'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Stations timer'); panel.hidden = true;
      panel.addEventListener('click', onPanel); panel.addEventListener('pointerdown', e => e.stopPropagation());
      document.body.appendChild(panel);
    }
    const h = host();
    if (h && (chip.parentElement !== h[0] || chip.nextElementSibling !== h[1])) h[0].insertBefore(chip, h[1]);
    // the full-screen link carries the timer (only while it shows)
    if (!linked && window.AwsajFullLink) { linked = true; window.AwsajFullLink.addState(() => ({ query: { stimer: state().shown ? encode() : null } })); }
    // More > Stations timer (the simple toolbar)
    if (!barAdded && window.AwsajBar && window.AwsajBar.on) {
      barAdded = true;
      window.AwsajBar.add({ id: 'stimer', g: 'Lesson', label: 'Stations timer', ic: 'timer', title: 'The station rotation timer: the same one as the Stations page',
        run: () => { setVis('open'); expand(true); }, active: () => state().shown, avail: () => true });
    }
  }
  function expand(v) {
    open = !!v; if (!panel) return;
    panel.hidden = !open || !S.shown; chip.setAttribute('aria-expanded', String(!panel.hidden));
    draw(); if (!panel.hidden) place();
  }
  function act(fn) { fn('open'); }
  function onPanel(e) {
    e.stopPropagation();
    const b = e.target.closest('button'); if (!b || b.disabled) return;
    if (b.dataset.stAct === 'start') act(start);
    else if (b.dataset.stAct === 'pause') act(pause);
    else if (b.dataset.stAct === 'reset') act(reset);
    else if (b.dataset.stAct === 'hide') expand(false);
    else if (b.dataset.stAct === 'close') { setVis('closed'); expand(false); if (chip) chip.focus(); }
    else if (b.dataset.stGroups) { setOpt('groups', +b.dataset.stGroups); setVis('open'); }
    else if (b.dataset.stMin) { setOpt('min', +b.dataset.stMin); setVis('open'); }
  }
  const phase = s => !s.shown ? 'off' : s.done ? 'done' : s.up ? 'up' : s.run ? 'run' : s.paused ? 'pause' : 'ready';
  let lastChip = '', lastPanel = '';
  function draw() {
    if (!chip) return;
    const s = S, ph = phase(s);
    let c;
    if (ph === 'off') c = svg(TIMER, 22);
    else if (ph === 'up') c = svg(TIMER) + '<span>Time is up: rotate</span>';
    else if (ph === 'done') c = svg(TIMER) + '<span>Rotation done</span>';
    else c = svg(TIMER) + `<span class="st-c-t">${fmt(s.left)}</span><small>${ph === 'pause' ? 'Paused · ' : ''}Round ${s.round + 1}</small>`;
    const label = ph === 'off' ? 'Stations timer' : ph === 'up' ? 'Stations timer: time is up, rotate' : ph === 'done' ? 'Stations timer: rotation done' : `Stations timer: round ${s.round + 1} of ${s.groups}, ${fmt(s.left)} left${ph === 'pause' ? ', paused' : ''}`;
    const key = ph + c;
    if (key !== lastChip) { lastChip = key; chip.innerHTML = c; chip.className = ph; chip.dataset.st = ph; chip.title = ph === 'off' ? 'Stations timer: the same one as the Stations page' : label; chip.setAttribute('aria-label', label); }
    if (!panel || panel.hidden) return;
    const rot = ROT[s.groups][s.round] ? ROT[s.groups].map(row => row[s.round]) : [];
    const timeTxt = s.done ? 'Rotation done' : s.up ? 'Time is up: rotate' : fmt(s.left);
    const head = s.up && !s.done ? `Round ${s.round + 1}: go to` : `Round ${s.round + 1}`;
    const p = `<div class="st-h"><b>Stations timer</b>` +
      `<button type="button" class="st-ib" data-st-act="hide" title="Make it small" aria-label="Make it small">${svg(UPI)}</button>` +
      `<button type="button" class="st-ib" data-st-act="close" title="Close the timer" aria-label="Close the timer">${svg(XI)}</button></div>` +
      `<div class="st-clock ${s.done ? 'done' : s.up ? 'up' : ''}" data-st-clock="${s.done ? 'done' : s.up ? 'up' : s.run ? 'run' : 'stop'}" aria-live="polite"><span class="st-time">${timeTxt}</span>` +
      `<span class="st-round">Round ${s.round + 1} of ${s.groups} · ${s.groups * s.min} minutes in all</span></div>` +
      `<div class="st-btns">` + (s.run ? `<button type="button" class="st-btn" data-st-act="pause">Pause</button>` :
        `<button type="button" class="st-btn pri" data-st-act="start"${s.done ? ' disabled' : ''}>${s.up && !s.done ? 'Start round ' + (s.round + 1) : 'Start'}</button>`) +
      `<button type="button" class="st-btn" data-st-act="reset">Reset</button></div>` +
      `<div class="st-opt">Groups <span class="st-seg" role="group" aria-label="Groups">${[2, 3].map(n => `<button type="button" data-st-groups="${n}" aria-pressed="${s.groups === n}">${n}</button>`).join('')}</span>` +
      `Minutes <span class="st-seg" role="group" aria-label="Minutes per station">${minsFor(s.groups).map(n => `<button type="button" data-st-min="${n}" aria-pressed="${s.min === n}">${n}</button>`).join('')}</span></div>` +
      `<p class="st-k">${head}</p><ul class="st-rot" data-st-round="${s.round}">` +
      rot.map((k, g) => `<li data-st-g="${g + 1}"><b>Group ${g + 1}</b><span style="background:${COL[k]}">${NAME[k]}<small>${WHO[k]}</small></span></li>`).join('') + '</ul>' +
      (s.groups === 2 ? '<p class="st-k" style="text-transform:none;letter-spacing:0;font-weight:500">2 groups: the instructional assistant helps at independent practice.</p>' : '') +
      (slug ? `<a class="st-link" href="${esc(siteRoot + 'index.html#stations=lessons/' + slug + '/')}" target="_blank" rel="noreferrer">Open the Stations page</a>` : '');
    if (p !== lastPanel) {
      const f = document.activeElement && panel.contains(document.activeElement) ? (document.activeElement.dataset.stAct || document.activeElement.dataset.stGroups || document.activeElement.dataset.stMin) : null;
      lastPanel = p; panel.innerHTML = p;
      if (f) { const el = panel.querySelector(`[data-st-act="${f}"],[data-st-groups="${f}"],[data-st-min="${f}"]`) || panel.querySelector('[data-st-act=start],[data-st-act=pause]'); if (el) el.focus(); }
    }
  }
  // the part of the screen with the lesson content: the slide card, or the sheet's pages in view
  function contentRect() {
    let mode = 'slides'; try { mode = window.AwsajPlayer.nav.mode(); } catch (e) { }
    if (mode === 'sheet') {
      const rs = ((window.AwsajPlayer.sheetPages && window.AwsajPlayer.sheetPages()) || []).map(p => p.el && p.el.getBoundingClientRect()).filter(r => r && r.width && r.bottom > 0 && r.top < innerHeight);
      if (rs.length) return { left: Math.min(...rs.map(r => r.left)), right: Math.max(...rs.map(r => r.right)) };
    }
    const st = $('stage'); const r = st && st.getBoundingClientRect();
    return r && r.width ? { left: r.left, right: r.right } : null;
  }
  function place() {
    if (!panel || panel.hidden) return;
    const c = chip && chip.getBoundingClientRect(), top = Math.max(8, c && c.height ? c.bottom + 8 : 70);
    const bar = [...document.querySelectorAll('#sbar, #apbar, #bar')].find(x => x.getClientRects().length && getComputedStyle(x).visibility !== 'hidden');
    const bottom = bar ? bar.getBoundingClientRect().top : innerHeight;
    const cr = contentRect(), vw = innerWidth;
    let left, w;
    const rightRoom = cr ? vw - cr.right - 16 : vw, leftRoom = cr ? cr.left - 16 : 0;
    if (rightRoom >= 300) { w = Math.min(400, rightRoom); left = vw - 8 - w; }
    else if (leftRoom >= 300) { w = Math.min(400, leftRoom); left = 8; }
    else { w = Math.min(400, vw - 16); left = vw - 8 - w; }              // no room beside it: over the page, until it is closed
    Object.assign(panel.style, { left: left + 'px', top: top + 'px', width: w + 'px', maxHeight: Math.max(220, bottom - top - 8) + 'px' });
  }
  // the title in the A+ top bar is centered over the whole bar: keep it clear of the chips on either side
  function fitTitle() {
    const ttl = document.querySelector('html.coach #aphdr .ttl'); if (!ttl || !chip || !chip.getClientRects().length || chip.parentElement !== $('aphdr')) return;
    const kids = [...$('aphdr').children].filter(x => x !== ttl && x.getClientRects().length), mid = innerWidth / 2;
    const l = Math.max(0, ...kids.map(x => x.getBoundingClientRect()).filter(r => r.right <= mid).map(r => r.right));
    const r = Math.min(innerWidth, ...kids.map(x => x.getBoundingClientRect()).filter(r => r.left >= mid).map(r => r.left));
    const w = Math.max(120, 2 * Math.min(mid - l, r - mid) - 24) + 'px';
    if (ttl.style.maxWidth !== w) ttl.style.maxWidth = w;
  }
  function tick(s) {
    const was = S; S = s;
    ensure();
    if (was && was.shown && !s.shown && open) expand(false);
    if (panel && open && s.shown && panel.hidden) expand(true);
    draw(); place(); fitTitle();
  }
  addEventListener('resize', () => { place(); fitTitle(); });
  function boot() { subscribe(tick); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
