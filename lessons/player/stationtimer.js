/* Station timer (Tim, 5 Dec; SPED_ELL_DECISIONS.md "Station rotation" and "Stations timing").
   ONE timer for the Stations page (home/stations.js, loaded by index.html) and the lesson player (slides, sheet / PDF,
   the paper player; loaded by lessons/player/player.js), so the settings and the running round are the same everywhere.
   - Settings (Tim, 11 Dec): groups 1, 2 or 3 with names; minutes 1 / 3 / 5 / 10 / 15 / 18 / 20 / 30 / 45 (15 by default;
     2 groups also about 22); Sound (a bell at time up, a soft ding at each new section); Repeat (the next round starts
     by itself); section timers (minutes for Warm-up, I Do, We Do, You Do, Exit) for one or more groups. All kept on this
     device in localStorage "awsaj_stations" (with the Stations page's independent work choice).
   - The round: localStorage "awsaj_stations_timer" {round, run, endAt, left, up, done, vis, upd}. A running round is kept
     as its absolute end time (endAt, ms), so every tab and every reload shows the same time and nothing drifts. At 0 the
     round is over: "Time is up: rotate" (red) and the rotation moves to the next round; after the last one, "Rotation
     done". Any tab that sees the end first writes it; the result is the same whichever tab does it.
   - In the player: hidden until the teacher starts it (the "Stations timer" button in the top bar, or More >
     Stations timer), or a round is already running (started on the Stations page). Then a compact chip in the top bar
     (never over the slide); a tap opens a small panel. Close (X) hides it; a running round keeps going and the chip comes back at time up.
   - The full-screen link (fullscreen-link.js) carries the timer in the URL (?stimer=...), so the new tab shows the
     same running timer.
   - The panel has two faces: the run face (the time, a big Start / Pause, where each group goes, Reset) and Set up
     (behind the gear): minutes, groups, names, Sound, Repeat, section timers.
   API: window.AwsajStationTimer = { state, start, pause, reset, setOpt, opts, subscribe, encode, adopt, ROT, NAME, COL } */
(function () {
  'use strict';
  if (window.AwsajStationTimer) return;
  const OKEY = 'awsaj_stations', TKEY = 'awsaj_stations_timer', STALE = 3 * 3600e3;
  const ROT = { 1: [['L']], 3: [['L', 'S', 'I'], ['I', 'L', 'S'], ['S', 'I', 'L']], 2: [['L', 'I'], ['I', 'L']] };
  const NAME = { L: 'Lesson', S: 'Small group instruction', I: 'Independent practice' };
  const WHO = { L: 'teacher', S: 'instructional assistant', I: 'on their own' };
  const COL = { L: '#1A1614', S: '#0F7C7A', I: '#6B4FBB' };
  const now = () => Date.now();
  const rd = k => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
  const wr = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } };

  // ---------- settings (shared with the Stations page)
  // Tim, 11 Dec: minutes 1-45, 1 / 2 / 3 groups with names (kept on this device), Repeat, a sound, section timers
  const MIN = [1, 3, 5, 10, 15, 18, 20, 30, 45];
  const GCOL = ['#C8641E', '#1F5FA8', '#1E7A3C'];                     // the group dots: orange, blue, green
  const SECDEF = [['Warm-up', 3], ['I Do', 4], ['We Do', 4], ['You Do', 3], ['Exit', 1]];
  const SECCOL = { 'Warm-up': '#B4531A', 'I Do': '#1F5FA8', 'We Do': '#1E7A3C', 'You Do': '#B3261E', 'Exit': '#454A55' };
  const minsFor = g => MIN.concat(g === 3 ? 13 : []).sort((a, b) => a - b);   // 3 groups have 13 (the Group lesson, short.js)
  const std = g => g === 3 ? 13 : 20;                                // one group plan everywhere: 3 groups x 13, 2 groups x 20
  const cleanName = (v, i) => { v = String(v == null ? '' : v).replace(/\s+/g, ' ').trim().slice(0, 18); return v || 'Group ' + (i + 1); };
  function opts() {
    const o = rd(OKEY) || {};
    const groups = [1, 2, 3].indexOf(o.groups) >= 0 ? o.groups : 3;
    const sc = o.secs && typeof o.secs === 'object' ? o.secs : {};
    const list = Array.isArray(sc.list) && sc.list.length === SECDEF.length ? SECDEF.map((d, i) => [d[0], Math.max(0, Math.min(45, Math.round(+sc.list[i][1]) || 0))]) : SECDEF.map(d => d.slice());
    return {
      groups, min: minsFor(groups).indexOf(o.min) >= 0 ? o.min : std(groups),
      work: ['warmup', 'sheet', 'homework', 'ixl'].indexOf(o.work) >= 0 ? o.work : 'warmup',
      names: [0, 1, 2].map(i => cleanName((o.names || [])[i], i)),
      sound: o.sound !== false, repeat: !!o.repeat,
      secs: { on: !!sc.on, who: Array.isArray(sc.who) ? sc.who.filter(g => g >= 0 && g < 3) : [0], list }
    };
  }
  // a new number of groups or minutes starts the rotation again (as on the Stations page): 3 groups x 13, 2 x 20
  function setOpt(k, v) {
    const o = Object.assign({}, rd(OKEY) || {}, opts());
    o[k] = v;
    if (k === 'groups' && v !== 1) o.min = std(v);
    if (minsFor(o.groups).indexOf(o.min) < 0) o.min = std(o.groups);
    wr(OKEY, o);
    if (k === 'groups' || k === 'min') reset(); else emit();
  }
  const setName = (i, v) => { const n = opts().names; n[i] = cleanName(v, i); setOpt('names', n); };
  function setSecs(ch) { const s = opts().secs; setOpt('secs', Object.assign({}, s, ch)); }

  // ---------- the round
  const fresh = (o, vis) => ({ round: 0, run: false, up: false, done: false, endAt: 0, left: o.min * 60, vis: vis || 'auto', upd: now() });
  function raw() {
    const o = opts(), n = now(); let t = rd(TKEY);
    if (!t || typeof t !== 'object' || typeof t.round !== 'number') return fresh(o);
    if (n - (t.run ? t.endAt : t.upd) > STALE) return fresh(o);       // yesterday's rotation: start again
    if (t.round >= o.groups) t.round = o.groups - 1;
    // the end of a round: the same result in every tab (written with the end time, not this tab's time)
    if (t.run && n >= t.endAt) {
      if (o.repeat) {
        // Repeat: the next round starts by itself (after the last one, round 1 again); "bell" = when the last round ended
        const len = o.min * 60e3, k = Math.floor((n - t.endAt) / len) + 1, bell = t.endAt + (k - 1) * len;
        t = Object.assign({}, t, { round: (t.round + k) % o.groups, run: true, up: false, done: false, endAt: t.endAt + k * len, left: o.min * 60, upd: bell, bell });
      } else {
        const last = t.round >= o.groups - 1;
        t = { round: last ? t.round : t.round + 1, run: false, up: true, done: last, endAt: 0, left: o.min * 60, vis: t.vis === 'closed' ? 'auto' : t.vis, upd: t.endAt, bell: t.endAt };
      }
      wr(TKEY, t);
    }
    return t;
  }
  // the section now: [index, seconds left in it] from the time used this round; index = list length once past the plan
  function section(o, left) {
    const used = o.min * 60 - left; let at = 0;
    const L = o.secs.list.map((x, i) => [i, x[1]]).filter(x => x[1] > 0);
    for (const [i, m] of L) { at += m * 60; if (used < at - 0.001) return { i, left: at - used, name: o.secs.list[i][0] }; }
    return { i: o.secs.list.length, left: 0, name: '' };
  }
  function state() {
    const o = opts(), t = raw(), n = now();
    const left = t.run ? Math.max(0, (t.endAt - n) / 1000) : Math.min(o.min * 60, Math.max(0, +t.left || o.min * 60));
    const active = !!(t.run || t.up || t.done || t.round > 0 || left < o.min * 60 - 0.5);
    const secs = o.secs.on ? o.secs : null;
    return { groups: o.groups, min: o.min, round: t.round, run: !!t.run, up: !!t.up, done: !!t.done, endAt: t.endAt || 0, left, upd: t.upd || 0, vis: t.vis || 'auto', active,
      shown: t.vis === 'open' || (t.vis !== 'closed' && active), paused: !t.run && !t.up && !t.done && left < o.min * 60 - 0.5,
      names: o.names, sound: o.sound, repeat: o.repeat, secs, sec: secs && (t.run || left < o.min * 60 - 0.5) ? section(o, left) : null,
      bell: t.bell || 0, flash: !!(t.bell && t.run && n - t.bell < 10000) };
  }
  const save = (s, ch) => { const t = { round: s.round, run: s.run, up: s.up, done: s.done, endAt: s.endAt, left: s.left, vis: s.vis, upd: now(), bell: s.bell }; Object.assign(t, ch); wr(TKEY, t); emit(); };
  function start(vis) {
    const s = state(); if (s.run) return;
    if (s.done) { if (!s.repeat) return; s.round = 0; }                 // Repeat: after "Rotation done", Start goes round 1 again
    const left = s.up || s.done || s.left <= 0 ? s.min * 60 : s.left;
    save(s, { round: s.round, run: true, up: false, done: false, left, endAt: now() + left * 1000, vis: vis || (s.vis === 'closed' ? 'auto' : s.vis) });
  }
  function pause(vis) { const s = state(); if (!s.run) return; save(s, { run: false, left: s.left, endAt: 0, vis: vis || s.vis }); }
  function reset(vis) { const s = state(); wr(TKEY, fresh(opts(), vis || s.vis)); emit(); }
  function setVis(v) { const s = state(); if (s.vis !== v) save(s, { vis: v, upd: s.upd }); }

  // ---------- the sound (Tim, 11 Dec): a bell at time up, a soft ding at each new section. Made here (Web Audio), no
  // files. Only the tab in view rings, and only once for every tab (a mark in localStorage); never for an old end.
  let AC = null;
  function ac() {
    try { if (!AC) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; AC = new C(); } if (AC.state === 'suspended') AC.resume(); } catch (e) { return null; }
    return AC;
  }
  // browsers let a page play sound only after a tap: make it ready on the first one
  ['pointerdown', 'keydown'].forEach(ev => addEventListener(ev, () => { if (!AC) ac(); }, { capture: true, passive: true }));
  function tone(c, f, t0, dur, vol) {
    const o = c.createOscillator(), g = c.createGain();
    o.type = 'sine'; o.frequency.value = f; o.connect(g); g.connect(c.destination);
    g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(vol, t0 + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    o.start(t0); o.stop(t0 + dur + 0.05);
  }
  // a school bell: three strikes of a bright bell (a few partials)
  function bell() { const c = ac(); if (!c) return; const t = c.currentTime + 0.02; [0, 0.55, 1.1].forEach(d => [[880, .32], [1320, .16], [2215, .08]].forEach(([f, v]) => tone(c, f, t + d, 1.4, v))); }
  function ding() { const c = ac(); if (!c) return; const t = c.currentTime + 0.02; tone(c, 1046.5, t, 0.9, 0.25); tone(c, 1568, t + 0.18, 1.0, 0.18); }
  const BKEY = 'awsaj_stations_bell';
  let heard = null;
  function listen(s) {
    const key = s.bell + ':' + (s.sec ? s.round + '.' + s.sec.i : '');
    if (heard === null) { heard = key; return; }                       // the page has just opened: nothing rings for the past
    if (key === heard) return;
    const was = heard; heard = key;
    if (!s.sound || document.visibilityState !== 'visible') return;
    const fresh = s.bell && now() - s.bell < 4000 && was.split(':')[0] !== String(s.bell);
    const step = !fresh && s.run && s.sec && s.sec.i > 0 && s.sec.i < s.secs.list.length && was.split(':')[0] === String(s.bell);
    if (!fresh && !step) return;
    if ((rd(BKEY) || '') === key) return; wr(BKEY, key);               // another tab rang it already
    if (fresh) bell(); else ding();
  }

  // ---------- one tick for every view on this page (4 a second) and other tabs' changes
  const subs = [];
  let iv = 0;
  function emit() { const s = state(); try { listen(s); } catch (e) { } subs.slice().forEach(f => { try { f(s); } catch (e) { } }); }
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
    const m = /^([123])-(\d{1,2})-(\d)-([rpud])-(\d+)-(\d+)-([aoc])$/.exec(String(str || '')); if (!m) return false;
    const g = +m[1], mi = +m[2], r = +m[3], f = m[4], num = +m[5], upd = +m[6], vis = { a: 'auto', o: 'open', c: 'closed' }[m[7]];
    if (minsFor(g).indexOf(mi) < 0 || r >= g) return false;
    const cur = rd(TKEY);
    if (cur && typeof cur.upd === 'number' && cur.upd >= upd) return false;     // this device has a newer change
    const o = Object.assign({}, rd(OKEY) || {}, { groups: g, min: mi }); wr(OKEY, o);
    wr(TKEY, { round: r, run: f === 'r', up: f === 'u' || f === 'd', done: f === 'd', endAt: f === 'r' ? num : 0, left: f === 'r' ? mi * 60 : num / 10, vis, upd });
    emit(); return true;
  }

  const T = window.AwsajStationTimer = { state, start, pause, reset, setOpt, setName, setSecs, setVis, opts, subscribe, encode, adopt, bell, ding, ROT, NAME, WHO, COL, GCOL, SECCOL, MIN, minsFor };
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

  const BELL = '<path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/><path d="M3.26 15.33A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.67C19.41 13.96 18 12.5 18 8A6 6 0 0 0 6 8c0 4.5-1.41 5.96-2.74 7.33"/>';   // Lucide bell
  const REP = '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14"/><path d="m7 22-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>';   // Lucide repeat
  const GEAR = '<path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/>';   // Lucide settings

  const CSS = `
#stChip{display:inline-flex;align-items:center;gap:7px;height:44px;min-width:44px;padding:0 12px;margin-left:auto;margin-right:8px;border-radius:12px;border:2px solid #9AA0AC;background:#fff;color:#1A1614;font:700 17px Lexend,'Segoe UI',sans-serif;white-space:nowrap;cursor:pointer;flex:none;box-sizing:border-box;touch-action:manipulation}
#stChip:focus-visible,#stPanel button:focus-visible,#stPanel a:focus-visible,#stPanel input:focus-visible{outline:3px solid #1F5FA8;outline-offset:2px}
#stChip.off{padding:0;justify-content:center;width:44px;border-color:#C9CCD3}
#stChip .st-c-t{font-variant-numeric:tabular-nums}
#stChip small{font:600 13px Lexend,'Segoe UI',sans-serif;color:#454A55}
@media (max-width:1500px){#coachRow #stChip{padding:0 8px;margin-right:4px;font-size:15px;gap:5px}#coachRow #stChip.off{padding:0}#coachRow #stChip small{display:none}#coachRow #stChip [data-s]{font-size:0}#coachRow #stChip [data-s]::after{content:attr(data-s);font-size:15px}}   /* a laptop: the lesson parts need the room */
#stChip.run{border-color:#1F5FA8}
#stChip.pause{border-style:dashed}
#stChip.up,#stChip.flash{background:#B3261E;border-color:#B3261E;color:#fff}
#stChip.up small,#stChip.flash small{color:#fff}
#stChip.done{background:#E7F3E8;border-color:#2E7D32;color:#1B5E20}
#stChip ~ #coachChip,#stChip ~ #apHdrPrint,#stChip ~ #navPrint{margin-left:0!important}
#stPanel{position:fixed;z-index:85;box-sizing:border-box;background:#fff;color:#1A1614;border-radius:16px;box-shadow:0 12px 40px rgba(0,0,0,.3);border:1px solid #C9CCD3;padding:14px 16px;font:16px Lexend,'Segoe UI',sans-serif;overflow:auto;display:grid;gap:12px;align-content:start}
#stPanel[hidden]{display:none}
#stPanel .st-h{display:flex;align-items:center;gap:8px}
#stPanel .st-h b{flex:1;font-size:19px}
#stPanel .st-ib{min-width:44px;height:44px;border-radius:10px;border:1.5px solid #C9CCD3;background:#fff;color:#1A1614;display:inline-flex;align-items:center;justify-content:center;gap:6px;cursor:pointer;flex:none;font:700 16px Lexend,'Segoe UI',sans-serif;padding:0 8px}
#stPanel .st-clock{border:2.5px solid #1A1614;border-radius:14px;padding:8px 10px 8px 14px;display:flex;align-items:center;gap:10px}
#stPanel .st-clock > div{flex:1;display:grid;gap:2px;min-width:0}
#stPanel .st-clock.up{background:#B3261E;border-color:#B3261E;color:#fff}
#stPanel .st-clock.done{background:#E7F3E8;border-color:#2E7D32;color:#1B5E20}
#stPanel .st-time{font-size:52px;font-weight:800;line-height:1.02;font-variant-numeric:tabular-nums}
#stPanel .st-clock.up .st-time,#stPanel .st-clock.done .st-time{font-size:28px}
#stPanel .st-round{font-size:15px;font-weight:700}
#stPanel .st-go{width:76px;height:76px;border-radius:50%;border:0;background:#1F5FA8;color:#fff;font:700 17px Lexend,'Segoe UI',sans-serif;cursor:pointer;flex:none;line-height:1.1;padding:4px}
#stPanel .st-clock.up .st-go{background:#fff;color:#B3261E}
#stPanel .st-go:disabled{opacity:.45;cursor:default}
#stPanel .st-k{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#454A55;margin:0}
#stPanel .st-rot{list-style:none;margin:0;padding:0;display:grid;gap:6px}
#stPanel .st-rot li{display:flex;align-items:center;gap:8px;font-size:16px}
#stPanel .st-rot li b{width:104px;display:flex;align-items:center;gap:6px;overflow:hidden;line-height:1.15;font-size:15px;overflow-wrap:anywhere}
#stPanel .st-dot{width:13px;height:13px;border-radius:50%;flex:none;display:inline-block}
#stPanel .st-rot li > span{flex:1;color:#fff;border-radius:9px;padding:7px 11px;font-weight:700}
#stPanel .st-rot li small{display:block;font-weight:500;font-size:12.5px}
#stPanel .st-sec{background:#fff;color:#1A1614;border-radius:7px;padding:4px 8px;margin-top:6px;font-size:16px;font-weight:700}
#stPanel .st-sec em{font-style:normal;color:#1F5FA8;font-variant-numeric:tabular-nums}
#stPanel .st-bar{display:flex;height:26px;border-radius:7px;overflow:hidden;margin-top:5px;font-size:12px;font-weight:700;color:#fff;border:1.5px solid #fff}
#stPanel .st-bar i{font-style:normal;display:grid;place-items:center;border-right:1.5px solid #fff;overflow:hidden;white-space:nowrap}
#stPanel .st-bar i:last-child{border-right:0}
#stPanel .st-bar i.past{opacity:.35}
#stPanel .st-bar i.now{box-shadow:inset 0 0 0 3px #FFD54F}
#stPanel .st-one .st-sec{border:2px solid #C9CCD3}
#stPanel .st-foot{display:flex;align-items:center;gap:12px;flex-wrap:wrap;font-size:15px;font-weight:700}
#stPanel .st-foot span{display:inline-flex;align-items:center;gap:5px}
#stPanel .st-foot span.off{color:#6B6F78;font-weight:500;text-decoration:line-through}
#stPanel .st-btn{min-height:44px;padding:0 16px;border-radius:10px;border:2px solid #1A1614;background:#fff;color:#1A1614;font:700 16px Lexend,'Segoe UI',sans-serif;cursor:pointer;margin-left:auto}
#stPanel .st-btn.pri{background:#1F5FA8;border-color:#1F5FA8;color:#fff}
#stPanel .st-chips{display:flex;flex-wrap:wrap;gap:5px}
#stPanel .st-chips button{min-width:40px;min-height:46px;padding:0 6px;border-radius:10px;border:2px solid #C9CCD3;background:#fff;color:#1A1614;font:700 18px Lexend,'Segoe UI',sans-serif;cursor:pointer;display:inline-flex;align-items:center;gap:6px;justify-content:center}
#stPanel .st-chips button[aria-pressed=true]{background:#1A1614;border-color:#1A1614;color:#fff}
#stPanel .st-name{display:flex;align-items:center;gap:8px;border:2px solid #C9CCD3;border-radius:10px;padding:0 10px;min-height:46px}
#stPanel .st-name input{flex:1;min-width:0;border:0;font:700 18px Lexend,'Segoe UI',sans-serif;color:#1A1614;background:transparent;padding:8px 0}
#stPanel .st-name input:focus{outline:none}
#stPanel .st-name:focus-within{border-color:#1F5FA8}
#stPanel .st-sw{display:flex;align-items:center;gap:8px;min-height:48px;border:2px solid #E3E3E6;border-radius:12px;padding:4px 10px;font:700 17px Lexend,'Segoe UI',sans-serif;background:#fff;color:#1A1614;cursor:pointer;width:100%;text-align:left}
#stPanel .st-sw .st-tg{margin-left:auto;width:50px;height:28px;border-radius:14px;background:#9AA0AC;position:relative;flex:none}
#stPanel .st-sw .st-tg::after{content:'';position:absolute;top:3px;left:3px;width:22px;height:22px;border-radius:50%;background:#fff;transition:left .15s}
#stPanel .st-sw[aria-checked=true] .st-tg{background:#1E7A3C}
#stPanel .st-sw[aria-checked=true] .st-tg::after{left:25px}
#stPanel .st-two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
#stPanel .st-test{font:600 14px Lexend,'Segoe UI',sans-serif;color:#1F5FA8;text-decoration:underline;background:none;border:0;min-height:44px;padding:0 6px;cursor:pointer}
#stPanel .st-srow{display:flex;align-items:center;gap:8px}
#stPanel .st-srow > span{width:112px;white-space:nowrap;color:#fff;border-radius:8px;padding:8px 10px;font-weight:700;font-size:16px}
#stPanel .st-pm{width:46px;height:46px;border-radius:10px;border:2px solid #C9CCD3;background:#fff;color:#1A1614;font:700 24px Lexend,'Segoe UI',sans-serif;cursor:pointer;line-height:1}
#stPanel .st-srow output{width:46px;text-align:center;font-size:20px;font-weight:800}
#stPanel .st-sum{font-size:15px;font-weight:700;margin:0}
#stPanel .st-sum.ok{color:#1E7A3C}
#stPanel .st-sum.no{color:#8A4B00}
#stPanel .st-note{font-size:14px;color:#454A55;margin:0}
#stPanel .st-link{font-size:14px;color:#1F5FA8;font-weight:600}
@media print{#stChip,#stPanel{display:none!important}}`;

  let chip = null, panel = null, open = false, face = 'run', S = state(), linked = false, barAdded = false;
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
      // typing a group name: keep the keys away from the player (arrows, shortcuts); Enter or leaving the box saves it
      panel.addEventListener('keydown', e => { if (e.target.matches('input')) { e.stopPropagation(); if (e.key === 'Enter') e.target.blur(); } });
      panel.addEventListener('change', e => { const i = e.target.dataset && e.target.dataset.stName; if (i != null) setName(+i, e.target.value); });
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
    if (!open) face = 'run';
    panel.hidden = !open || !S.shown; chip.setAttribute('aria-expanded', String(!panel.hidden));
    draw(); if (!panel.hidden) place();
  }
  function act(fn) { fn('open'); }
  function onPanel(e) {
    e.stopPropagation();
    const b = e.target.closest('button'); if (!b || b.disabled) return;
    const d = b.dataset, o = opts();
    if (d.stAct === 'start') act(start);
    else if (d.stAct === 'pause') act(pause);
    else if (d.stAct === 'reset') act(reset);
    else if (d.stAct === 'hide') expand(false);
    else if (d.stAct === 'close') { setVis('closed'); expand(false); if (chip) chip.focus(); }
    else if (d.stAct === 'setup') { face = 'setup'; lastPanel = ''; draw(); }
    else if (d.stAct === 'done') { face = 'run'; lastPanel = ''; draw(); }
    else if (d.stAct === 'test') bell();
    else if (d.stSw === 'sound') setOpt('sound', !o.sound);
    else if (d.stSw === 'repeat') setOpt('repeat', !o.repeat);
    else if (d.stSw === 'secs') setSecs({ on: !o.secs.on });
    else if (d.stWho != null) { const g = +d.stWho, w = o.secs.who.slice(), i = w.indexOf(g); if (i >= 0) w.splice(i, 1); else w.push(g); setSecs({ who: w.sort() }); }
    else if (d.stSec != null) { const L = o.secs.list.map(x => x.slice()), i = +d.stSec; L[i][1] = Math.max(0, Math.min(45, L[i][1] + +d.stD)); setSecs({ list: L }); }
    else if (d.stGroups) { setOpt('groups', +d.stGroups); setVis('open'); }
    else if (d.stMin) { setOpt('min', +d.stMin); setVis('open'); }
    if (d.stAct !== 'hide' && d.stAct !== 'close') draw();
  }
  const phase = s => !s.shown ? 'off' : s.done ? 'done' : s.up ? 'up' : s.run ? 'run' : s.paused ? 'pause' : 'ready';
  const dot = g => `<i class="st-dot" style="background:${GCOL[g]}"></i>`;
  const sw = (k, on, label, ic) => `<button type="button" class="st-sw" role="switch" aria-checked="${on}" data-st-sw="${k}">${ic ? svg(ic, 20) : ''}<span>${label}</span><i class="st-tg"></i></button>`;
  // a group's section now: "I Do 2:46 left" and the strip of sections (done ones pale, this one ringed)
  function secHtml(s) {
    const sc = s.secs, cur = s.sec, L = sc.list.map((x, i) => [x[0], x[1], i]).filter(x => x[1] > 0); if (!L.length) return '';
    const line = !cur ? `${esc(L[0][0])} first` : cur.i >= sc.list.length ? 'Sections done' : `${esc(cur.name)} <em>${fmt(cur.left)}</em> left`;
    return `<div class="st-sec" data-st-sec-now="${cur ? cur.i : -1}">${line}</div><div class="st-bar" aria-hidden="true">` +
      L.map(([n, m, i]) => `<i class="${cur && i < cur.i ? 'past' : cur && i === cur.i ? 'now' : ''}" style="flex:${m};background:${SECCOL[n]}" title="${esc(n)}: ${m} min">${m >= 2 ? esc(n) : ''}</i>`).join('') + '</div>';
  }
  function runFace(s) {
    const one = s.groups === 1, rot = one ? [] : ROT[s.groups][s.round] ? ROT[s.groups].map(row => row[s.round]) : [];
    const timeTxt = s.done ? (one ? 'Time is up' : 'Rotation done') : s.up ? 'Time is up: rotate' : fmt(s.left);
    const head = `Round ${s.round + 1}: go to`;
    const goBtn = s.run ? `<button type="button" class="st-go" data-st-act="pause">Pause</button>` :
      `<button type="button" class="st-go" data-st-act="start"${s.done && !s.repeat ? ' disabled' : ''}>${s.up && !s.done ? 'Start round ' + (s.round + 1) : 'Start'}</button>`;
    const useSec = g => s.secs && (one || s.secs.who.indexOf(g) >= 0);
    return `<div class="st-h"><b>${one ? 'Timer' : 'Stations timer'}</b>` +
      `<button type="button" class="st-ib" data-st-act="setup" aria-label="Set up the timer">${svg(GEAR, 20)}Set up</button>` +
      `<button type="button" class="st-ib" data-st-act="hide" title="Make it small" aria-label="Make it small">${svg(UPI)}</button>` +
      `<button type="button" class="st-ib" data-st-act="close" title="Close the timer" aria-label="Close the timer">${svg(XI)}</button></div>` +
      `<div class="st-clock ${s.done ? 'done' : s.up ? 'up' : ''}" data-st-clock="${s.done ? 'done' : s.up ? 'up' : s.run ? 'run' : 'stop'}"><div aria-live="polite"><span class="st-time">${timeTxt}</span>` +
      `<span class="st-round">${one ? esc(s.names[0] === 'Group 1' ? 'Whole class' : s.names[0]) + ' · ' + s.min + ' min' : `Round ${s.round + 1} of ${s.groups} · ${s.min} min each`}</span></div>${goBtn}</div>` +
      (one ? (useSec(0) ? `<div class="st-one">${secHtml(s)}</div>` : '') :
        `<p class="st-k">${head}</p><ul class="st-rot" data-st-round="${s.round}">` +
        rot.map((k, g) => `<li data-st-g="${g + 1}"><b>${dot(g)}${esc(s.names[g])}</b><span style="background:${COL[k]}">${NAME[k]}<small>${WHO[k]}</small>${useSec(g) ? secHtml(s) : ''}</span></li>`).join('') + '</ul>' +
        (s.groups === 2 ? '<p class="st-note">2 groups: the instructional assistant helps at independent practice.</p>' : '')) +
      `<div class="st-foot"><span class="${s.sound ? '' : 'off'}">${svg(BELL, 18)}Sound ${s.sound ? 'on' : 'off'}</span><span class="${s.repeat ? '' : 'off'}">${svg(REP, 18)}Repeat ${s.repeat ? 'on' : 'off'}</span>` +
      `<button type="button" class="st-btn" data-st-act="reset">Reset</button></div>` +
      (slug && !one ? `<a class="st-link" href="${esc(siteRoot + 'index.html#stations=lessons/' + slug + '/')}" target="_blank" rel="noreferrer">Open the Stations page</a>` : '');
  }
  function setupFace(s) {
    const o = opts(), sc = o.secs, sum = sc.list.reduce((a, x) => a + x[1], 0);
    return `<div class="st-h"><b>Set up</b><button type="button" class="st-btn pri" data-st-act="done">Done</button></div>` +
      `<p class="st-k">Minutes</p><div class="st-chips" role="group" aria-label="Minutes">${minsFor(s.groups).map(n => `<button type="button" data-st-min="${n}" aria-pressed="${s.min === n}">${n}</button>`).join('')}</div>` +
      `<p class="st-k">Groups</p><div class="st-chips" role="group" aria-label="Groups">${[1, 2, 3].map(n => `<button type="button" data-st-groups="${n}" aria-pressed="${s.groups === n}">${n}</button>`).join('')}</div>` +
      (s.groups > 1 ? `<p class="st-k">Names <span style="text-transform:none;letter-spacing:0;font-weight:500">(tap to change; kept on this device)</span></p>` +
        [...Array(s.groups).keys()].map(g => `<label class="st-name">${dot(g)}<input type="text" maxlength="18" data-st-name="${g}" value="${esc(o.names[g])}" aria-label="Name of group ${g + 1}" autocomplete="off" spellcheck="false"></label>`).join('') : '') +
      `<div class="st-two">${sw('sound', o.sound, 'Sound', BELL)}${sw('repeat', o.repeat, 'Repeat', REP)}</div>` +
      `<p class="st-note">${o.sound ? 'A bell at time up. ' : ''}Repeat: the next round starts by itself.${o.sound ? ` <button type="button" class="st-test" data-st-act="test">Hear the bell</button>` : ''}</p>` +
      sw('secs', sc.on, 'Section timers', TIMER) +
      (sc.on ? (s.groups > 1 ? `<p class="st-k">For</p><div class="st-chips" role="group" aria-label="Section timers for">${[...Array(s.groups).keys()].map(g => `<button type="button" data-st-who="${g}" aria-pressed="${sc.who.indexOf(g) >= 0}">${dot(g)}${esc(o.names[g])}</button>`).join('')}</div>` : '') +
        `<p class="st-k">Minutes for each section</p>` +
        sc.list.map(([n, m], i) => `<div class="st-srow"><span style="background:${SECCOL[n]}">${n}</span><button type="button" class="st-pm" data-st-sec="${i}" data-st-d="-1" aria-label="${n}: one minute less">−</button><output>${m}</output><button type="button" class="st-pm" data-st-sec="${i}" data-st-d="1" aria-label="${n}: one minute more">+</button></div>`).join('') +
        `<p class="st-sum ${sum === s.min ? 'ok' : 'no'}">${sum === s.min ? '✓ ' : ''}${sum} of ${s.min} minutes${sum > s.min ? ': ' + (sum - s.min) + ' over' : sum < s.min ? ': ' + (s.min - sum) + ' left over' : ''}</p>` +
        `<p class="st-note">${o.sound ? 'A soft ding at each new section. ' : ''}0 minutes skips a section.</p>` : '');
  }
  let lastChip = '', lastPanel = '', chipLen = -1;
  function draw() {
    if (!chip) return;
    const s = S, ph = phase(s), fl = s.flash && ph === 'run';
    let c;
    if (ph === 'off') c = svg(TIMER, 22);
    else if (ph === 'up') c = svg(TIMER) + (s.groups === 1 ? '<span>Time is up</span>' : '<span data-s="Rotate">Time is up: rotate</span>');
    else if (ph === 'done') c = svg(TIMER) + `<span>${s.groups === 1 ? 'Time is up' : 'Rotation done'}</span>`;
    else if (fl && s.groups > 1) c = svg(TIMER) + `<span>Rotate!</span><small>Round ${s.round + 1}</small>`;
    else c = svg(TIMER) + `<span class="st-c-t">${fmt(s.left)}</span><small>${ph === 'pause' ? 'Paused · ' : ''}${s.sec && s.sec.name ? esc(s.sec.name) : s.groups === 1 ? '' : 'Round ' + (s.round + 1)}</small>`;
    const label = ph === 'off' ? 'Stations timer' : ph === 'up' ? 'Stations timer: time is up, rotate' : ph === 'done' ? 'Stations timer: rotation done' : `Stations timer: round ${s.round + 1} of ${s.groups}, ${fmt(s.left)} left${ph === 'pause' ? ', paused' : ''}`;
    const key = ph + fl + c;
    if (key !== lastChip) { lastChip = key; chip.innerHTML = c; chip.className = ph + (fl ? ' flash' : ''); chip.dataset.st = ph; chip.title = ph === 'off' ? 'Stations timer: the same one as the Stations page' : label; chip.setAttribute('aria-label', label); if (chip.textContent.length !== chipLen) { chipLen = chip.textContent.length; if (window.AwsajFitParts) window.AwsajFitParts(); } }
    if (!panel || panel.hidden) return;
    // never redraw under a name being typed
    if (document.activeElement && document.activeElement.matches && document.activeElement.matches('#stPanel input')) return;
    const p = face === 'setup' ? setupFace(s) : runFace(s);
    if (p !== lastPanel) {
      const ae = document.activeElement, f = ae && panel.contains(ae) ? ae.outerHTML.match(/data-st-[a-z-]+="[^"]*"(?: data-st-d="[^"]*")?/) : null;
      lastPanel = p; panel.dataset.face = face; panel.setAttribute('aria-label', face === 'setup' ? 'Set up the timer' : 'Stations timer'); panel.innerHTML = p;
      if (f) { const el = panel.querySelector(`[${f[0].replace(/ /, '][')}]`) || panel.querySelector('[data-st-act=start],[data-st-act=pause]'); if (el) el.focus(); }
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
    if (rightRoom >= 300) { w = Math.min(440, rightRoom); left = vw - 8 - w; }
    else if (leftRoom >= 300) { w = Math.min(440, leftRoom); left = 8; }
    else { w = Math.min(440, vw - 16); left = vw - 8 - w; }              // no room beside it: over the page, until it is closed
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
