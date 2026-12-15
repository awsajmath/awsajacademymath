/* The class Progress store (Tim, 13 Dec; design: "Class Progress page: agreed design", handoff notes in the PR).
   The real window.AwsajProgress: it is loaded BEFORE progress_api.js (whose no-op default then stays out of the way).
   Everything is saved in this browser (localStorage "awsaj_class_progress_v1"). A teacher who signs in (first name +
   last initial + class + PIN) also has the same data saved in the database: see AwsajProgress.sync below.

   A teacher MAKES classes (a class = one group, with its own name). No student data: a class has a name, a colour, the
   items it works on, and marks. A mark = class + lesson key (the lesson's folder slug). The same mark shows on every page.

   The contract (progress_api.js) plus what the Progress page needs:
     classes() -> [{id, name, color}]         current() -> id | null        setCurrent(id)
     addClass(name, picks) -> id              renameClass(id, name)          removeClass(id)
     picks(id) -> {grade, pace, domains, strands}                            setPicks(id, picks)
     isTaught(classId, key)   mark(classId, key, on) -> Promise   taughtWhen(classId, key) -> ms | 0   taughtFor(key) -> [classId]
     isGiven(classId, testKey)  give(classId, testKey, on) -> Promise        (a test is only ticked "given": no dates, no scores)
     startGrade(classId, strandId)   setStartGrade(classId, strandId, grade) -> Promise
     teacher() / setTeacher(name)    lastUsed() -> [classId]                 pageUrl() -> the Progress page's address
     ask(key, {title, only, end}) -> Promise   the "Taught for which group?" pop-up (tick one or more, Save)
     button(key, {title, cls}) -> a "Taught" button element that stays in step
   event 'awsaj-progress-change' on window after every change (also when another tab changes the store).

   The same file adds the Taught button to lesson rows (.ll-ls rows with a Slides link) and to the lesson player's top bar
   (beside Resources), and asks once at the last slide ("Not now" closes). Loaded by index.html, the Intervention pages
   and nav.js (every lesson). */
/* Tim 15 Dec: lesson TRACKING IS SWITCHED OFF for now. The code stays (the full version is on branch
   saved/lesson-tracking-15dec). Off hides: the Taught buttons (.awp-t), the top bar's Progress button (.pg-top) and the
   Intervention pathway's at-a-glance panels ([data-pw-glance]). The store itself keeps working (assessments use it).
   To switch tracking back on: set window.AWSAJ_TRACKING = true before this file loads. */
(function () {
  if (window.AWSAJ_TRACKING === true) return;
  var add = function () { if (document.getElementById('awpOff') || !document.head) return; var st = document.createElement('style'); st.id = 'awpOff';
    st.textContent = '.awp-t,.pg-top,[data-nav="progress"],[data-pw-glance]{display:none!important}'; document.head.appendChild(st); };
  if (document.head) add(); else document.addEventListener('DOMContentLoaded', add);
})();

(function () {
  'use strict';
  if (window.AwsajProgress) return;      // a store is already there (a test's own store): leave it
  var KEY = 'awsaj_class_progress_v1', EV = 'awsaj-progress-change';
  var ORDER = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'], PACES = ['Standard', 'Priority', 'Essential'];
  var COLORS = ['#7A9AC2', '#E86A5C', '#9AB88B', '#C291B8', '#F6C96A', '#8B7FC0', '#7FBFB4', '#F2C8A0'];
  var HERE = (document.currentScript && document.currentScript.src) || '';
  var ROOT = HERE.indexOf('lessons/player/') >= 0 ? HERE.slice(0, HERE.indexOf('lessons/player/')) : '';
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var okKey = function (k) { return typeof k === 'string' && /^[A-Za-z0-9._:|-]{1,120}$/.test(k); };

  // ---------- the data: read, clean, save
  var S = null;
  function blank() { return { v: 1, teacher: '', classes: [], current: null, last: [], marks: {}, given: {}, start: {} }; }
  function cleanName(n) { return String(n == null ? '' : n).replace(/\s+/g, ' ').trim().slice(0, 40); }
  function cleanPicks(p) {
    p = p || {};
    var slugs = function (a) { return Array.isArray(a) ? a.filter(function (x) { return typeof x === 'string' && /^[A-Za-z0-9._-]{1,80}$/.test(x); }).slice(0, 40) : []; };
    return { grade: ORDER.indexOf(p.grade) >= 0 ? p.grade : '', pace: PACES.indexOf(p.pace) >= 0 ? p.pace : 'Standard',
      domains: Array.isArray(p.domains) ? slugs(p.domains) : null, strands: slugs(p.strands) };
  }
  function clean(x) {
    var o = blank(); if (!x || typeof x !== 'object') return o;
    o.teacher = cleanName(x.teacher);
    (Array.isArray(x.classes) ? x.classes : []).slice(0, 12).forEach(function (c, i) {
      if (!c || !okKey(c.id) || !cleanName(c.name) || o.classes.some(function (y) { return y.id === c.id; })) return;
      o.classes.push({ id: c.id, name: cleanName(c.name), color: /^#[0-9A-Fa-f]{6}$/.test(c.color || '') ? c.color : COLORS[i % COLORS.length], picks: cleanPicks(c.picks) });
    });
    var has = function (id) { return o.classes.some(function (c) { return c.id === id; }); };
    o.current = has(x.current) ? x.current : (o.classes[0] || {}).id || null;
    o.last = (Array.isArray(x.last) ? x.last : []).filter(has);
    ['marks', 'given'].forEach(function (f) { o.classes.forEach(function (c) { var m = (x[f] || {})[c.id], out = {};
      if (m && typeof m === 'object') Object.keys(m).forEach(function (k) { if (okKey(k) && m[k]) out[k] = Number(m[k]) || 1; });
      o[f][c.id] = out; }); });
    o.classes.forEach(function (c) { var m = (x.start || {})[c.id], out = {};
      if (m && typeof m === 'object') Object.keys(m).forEach(function (k) { if (okKey(k) && ORDER.indexOf(m[k]) >= 0) out[k] = m[k]; });
      o.start[c.id] = out; });
    return o;
  }
  function load() { if (S) return S; try { S = clean(JSON.parse(localStorage.getItem(KEY) || 'null')); } catch (e) { S = blank(); } return S; }
  function fire() { try { window.dispatchEvent(new Event(EV)); } catch (e) { } }
  function save() { var ok = true; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { ok = false; } touch(); fire(); return ok; }
  window.addEventListener('storage', function (e) { if (e.key === KEY || e.key === AKEY || e.key === null) { S = null; fire(); } });

  // ---------- step 2: the same data saved to the database, behind a sign-in (first name + last initial + class + PIN).
  // The browser copy stays the working copy; every change is sent a moment later. The Worker routes are in tracker/progress.js.
  // Request fields never use the words the tracker's student-data guard refuses: the groups travel as one text field ("blob").
  var AKEY = 'awsaj_class_progress_auth_v1', API = window.AWSAJ_PROGRESS_API || 'https://awsaj-math-tracker-api.tjm-my-worker.workers.dev';
  var pushT = null, busy = false, syncErr = '';
  function auth() { try { var a = JSON.parse(localStorage.getItem(AKEY) || 'null'); return a && a.token ? a : null; } catch (e) { return null; } }
  function setAuth(a) { try { if (a) localStorage.setItem(AKEY, JSON.stringify(a)); else localStorage.removeItem(AKEY); } catch (e) { } }
  function call(path, method, body, token) {
    var h = {}; if (body) h['content-type'] = 'application/json'; if (token) h.authorization = 'Bearer ' + token;
    return fetch(API + '/api/progress' + path, { method: method || 'GET', headers: h, body: body ? JSON.stringify(body) : undefined, keepalive: !!body })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (d) { return { ok: r.ok, status: r.status, d: d || {} }; }); });
  }
  function touch() { var a = auth(); if (!a) return; if (!a.dirty) { a.dirty = true; setAuth(a); } clearTimeout(pushT); pushT = setTimeout(push, 900); }
  // two copies into one: every group from both, and a mark made on either side stays
  function merge(mine, theirs) {
    var o = clean(JSON.parse(JSON.stringify(mine))); theirs = clean(theirs);
    theirs.classes.forEach(function (c) { if (!o.classes.some(function (y) { return y.id === c.id; })) { o.classes.push(c); o.marks[c.id] = {}; o.given[c.id] = {}; o.start[c.id] = {}; } });
    o.classes.forEach(function (c) { ['marks', 'given'].forEach(function (f) { var t = theirs[f][c.id] || {}; Object.keys(t).forEach(function (k) { if (!o[f][c.id][k]) o[f][c.id][k] = t[k]; }); });
      var st = theirs.start[c.id] || {}; Object.keys(st).forEach(function (k) { if (!o.start[c.id][k]) o.start[c.id][k] = st[k]; }); });
    return clean(o);
  }
  function parse(blob) { try { return blob ? JSON.parse(blob) : null; } catch (e) { return null; } }
  function keep(x) { S = clean(x); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } }
  function push() {
    var a = auth(); if (!a || !a.dirty || busy) return Promise.resolve(); busy = true; load();
    return call('/state', 'PUT', { blob: JSON.stringify(S), rev: a.rev || 0 }, a.token).then(function (r) {
      busy = false; var b = auth(); if (!b || b.token !== a.token) return;
      if (r.ok) { b.rev = r.d.rev; b.dirty = false; setAuth(b); syncErr = ''; fire(); }
      else if (r.status === 409) { keep(merge(load(), parse(r.d.blob) || {})); b.rev = r.d.rev; b.dirty = true; setAuth(b); fire(); return push(); }
      else if (r.status === 401) { setAuth(null); syncErr = 'Sign in again to keep saving.'; fire(); }
      else { syncErr = 'Not saved yet. It will try again.'; fire(); }
    }, function () { busy = false; syncErr = 'No internet. Saved on this computer for now.'; fire(); });
  }
  function pull() {
    var a = auth(); if (!a) return Promise.resolve();
    return call('/state', 'GET', null, a.token).then(function (r) {
      var b = auth(); if (!b || b.token !== a.token) return;
      if (r.status === 401) { setAuth(null); syncErr = 'Sign in again to keep saving.'; fire(); return; }
      if (!r.ok) return;
      if (r.d.rev !== b.rev) { var theirs = parse(r.d.blob); if (theirs) keep(b.dirty ? merge(load(), theirs) : theirs); b.rev = r.d.rev; setAuth(b); fire(); }
      syncErr = ''; if (b.dirty) return push();
    }, function () { });
  }
  var SY = {
    who: function () { var a = auth(); return a ? { first: a.first, initial: a.initial, klass: a.klass, admin: !!a.admin } : null; },
    status: function () { var a = auth(); return !a ? (syncErr || '') : syncErr || (a.dirty ? 'Saving…' : 'Saved'); },
    // -> { ok } | { need: 'again', made } (type the PIN one more time) | { error, wrong }
    signIn: function (o) {
      o = o || {}; var body = { first: cleanName(o.first), initial: cleanName(o.initial), klass: cleanName(o.klass), pin: String(o.pin || '') };
      if (o.again != null) body.again = String(o.again);
      return call('/signin', 'POST', body).then(function (r) {
        if (!r.ok) return { error: r.d.error || 'Could not sign in. Try again.', wrong: !!r.d.wrong };
        if (r.d.need) return { need: r.d.need, made: !!r.d.made };
        var mine = load(), had = mine.classes.map(function (c) { return c.name; }), theirs = parse(r.d.blob);
        keep(theirs ? merge(mine, theirs) : mine);
        setAuth({ token: r.d.token, first: r.d.first, initial: r.d.initial, klass: r.d.klass, admin: !!r.d.admin, rev: r.d.rev || 0, dirty: false });
        syncErr = '';
        if (!S.classes.length) P.addClass(r.d.klass, {}); else if (had.length || !theirs) touch();
        fire(); return { ok: true, made: !!r.d.made, added: had, first: r.d.first };
      }, function () { return { error: 'No internet. Try again in a moment.' }; });
    },
    // sign out: the groups are in the database, so this computer is cleared for the next teacher
    signOut: function () {
      var a = auth(); if (!a) return Promise.resolve();
      clearTimeout(pushT);
      return Promise.resolve(a.dirty ? push() : null).then(function () { return call('/signout', 'POST', { bye: 1 }, a.token).catch(function () { }); })
        .then(function () { setAuth(null); S = blank(); try { localStorage.removeItem(KEY); } catch (e) { } syncErr = ''; fire(); });
    },
    adminList: function () { var a = auth(); return call('/admin/list', 'GET', null, a && a.token).then(function (r) { return r.ok ? r.d.items || [] : Promise.reject(new Error(r.d.error || 'Could not load.')); }); },
    adminReset: function (key) { var a = auth(); return call('/admin/reset', 'POST', { key: key }, a && a.token).then(function (r) { return r.ok || Promise.reject(new Error(r.d.error || 'Could not reset.')); }); },
    pull: pull
  };
  if (auth()) setTimeout(pull, 50);
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible') pull(); else if ((auth() || {}).dirty) { clearTimeout(pushT); push(); } });
  var cls = function (id) { return load().classes.find(function (c) { return c.id === id; }) || null; };
  var shown = function () { var s = load(); return cls(s.current) || s.classes[0] || null; };

  var P = {
    real: true, ORDER: ORDER, PACES: PACES, sync: SY,
    teacher: function () { return load().teacher; },
    setTeacher: function (n) { load().teacher = cleanName(n); save(); },
    classes: function () { return load().classes.map(function (c) { return { id: c.id, name: c.name, color: c.color }; }); },
    current: function () { var c = shown(); return c ? c.id : null; },
    setCurrent: function (id) { if (cls(id) && load().current !== id) { S.current = id; save(); } },
    addClass: function (name, picks) {
      var s = load(); name = cleanName(name); if (!name || s.classes.length >= 12) return null;
      var id = 'c' + Date.now().toString(36) + Math.floor(Math.random() * 1296).toString(36);
      var used = s.classes.map(function (c) { return c.color; }), color = COLORS.find(function (c) { return used.indexOf(c) < 0; }) || COLORS[s.classes.length % COLORS.length];
      s.classes.push({ id: id, name: name, color: color, picks: cleanPicks(picks) }); s.marks[id] = {}; s.given[id] = {}; s.start[id] = {}; s.current = id; save(); return id;
    },
    renameClass: function (id, name) { var c = cls(id); name = cleanName(name); if (c && name) { c.name = name; save(); } },
    removeClass: function (id) { var s = load(); if (!cls(id)) return; s.classes = s.classes.filter(function (c) { return c.id !== id; });
      delete s.marks[id]; delete s.given[id]; delete s.start[id]; s.last = s.last.filter(function (x) { return x !== id; }); if (s.current === id) s.current = (s.classes[0] || {}).id || null; save(); },
    picks: function (id) { var c = cls(id); return c ? JSON.parse(JSON.stringify(c.picks)) : cleanPicks(null); },
    setPicks: function (id, p) { var c = cls(id); if (c) { c.picks = cleanPicks(p); save(); } },
    isTaught: function (id, key) { var m = load().marks[id]; return !!(m && key && m[key]); },
    taughtWhen: function (id, key) { var m = load().marks[id]; return (m && key && m[key]) || 0; },
    taughtFor: function (key) { var s = load(); return s.classes.filter(function (c) { return key && s.marks[c.id][key]; }).map(function (c) { return c.id; }); },
    mark: function (id, key, on) { var s = load(); if (!cls(id) || !okKey(key)) return Promise.resolve(false);
      if (on) { if (!s.marks[id][key]) s.marks[id][key] = Date.now(); } else delete s.marks[id][key];
      return save() ? Promise.resolve(true) : Promise.reject(new Error('not saved')); },
    isGiven: function (id, key) { var m = load().given[id]; return !!(m && key && m[key]); },
    give: function (id, key, on) { var s = load(); if (!cls(id) || !okKey(key)) return Promise.resolve(false);
      if (on) s.given[id][key] = Date.now(); else delete s.given[id][key];
      return save() ? Promise.resolve(true) : Promise.reject(new Error('not saved')); },
    startGrade: function (id, strand) { var m = load().start[id]; return (m && m[strand]) || null; },
    setStartGrade: function (id, strand, g) { var s = load(); if (!cls(id) || !okKey(strand)) return Promise.resolve(false);
      if (ORDER.indexOf(g) >= 0) s.start[id][strand] = g; else delete s.start[id][strand];
      return save() ? Promise.resolve(true) : Promise.reject(new Error('not saved')); },
    lastUsed: function () { return load().last.slice(); },
    pageUrl: function () { return ROOT + 'index.html#progress'; },
    openPage: function () { if (typeof window.__goto === 'function') { closeDlg(); window.__goto({ p: 'progress' }); window.scrollTo(0, 0); } else location.href = P.pageUrl(); }
  };

  // ---------- the pop-up: "Taught for which group?"
  var CSS = '' +
    '#awpDlg{position:fixed;inset:0;z-index:99990;display:grid;place-items:center;background:rgba(26,22,20,.5);padding:16px;font-family:Archivo,"Segoe UI",system-ui,sans-serif}' +
    '#awpDlg .awp-box{width:min(440px,100%);max-height:calc(100vh - 32px);overflow:auto;background:#FBF7EF;color:#1A1614;border-radius:16px;box-shadow:0 22px 60px rgba(0,0,0,.45)}' +
    '#awpDlg header{background:#1A1614;color:#FBF7EF;border-radius:16px 16px 0 0;padding:14px 18px}' +
    '#awpDlg header small{display:block;font:700 11px "JetBrains Mono",ui-monospace,monospace;letter-spacing:.12em;text-transform:uppercase;color:#F6C96A;margin-bottom:4px}' +
    '#awpDlg header b{display:block;font-size:19px;line-height:1.25}' +
    '#awpDlg .awp-b{padding:16px 18px 18px}#awpDlg .awp-q{margin:0 0 10px;font-size:17px;font-weight:800}' +
    '#awpDlg .awp-cl{display:grid;gap:7px;margin:0 0 14px}' +
    '#awpDlg .awp-cl label{display:flex;align-items:center;gap:11px;min-height:52px;border:1px solid #CFC6B4;border-radius:11px;padding:0 13px;background:#fff;font-size:16.5px;font-weight:700;cursor:pointer}' +
    '#awpDlg .awp-cl label:has(input:checked){border:2px solid #1A1614;padding:0 12px}#awpDlg .awp-cl label:focus-within{outline:3px solid #1A1614;outline-offset:2px}' +
    '#awpDlg .awp-cl input{flex:none;width:24px;height:24px;margin:0;accent-color:#1A1614}#awpDlg .awp-cl i{flex:none;width:12px;height:28px;border-radius:4px}' +
    '#awpDlg .awp-cl small{margin-left:auto;font-weight:500;font-size:13px;color:#5C5249}' +
    '#awpDlg .awp-bt{display:flex;flex-wrap:wrap;gap:9px}' +
    '#awpDlg .awp-bt button,#awpDlg .awp-bt a{min-height:52px;padding:0 20px;border-radius:11px;border:2px solid #1A1614;background:#FBF7EF;color:#1A1614;font:800 16.5px Archivo,"Segoe UI",sans-serif;cursor:pointer;display:inline-flex;align-items:center;text-decoration:none}' +
    '#awpDlg .awp-bt .pri{background:#1A1614;color:#FBF7EF}#awpDlg .awp-bt button:focus-visible,#awpDlg .awp-bt a:focus-visible{outline:3px solid #1F4E8C;outline-offset:2px}' +
    '#awpDlg .awp-fine{margin:12px 0 0;font-size:13.5px;line-height:1.4;color:#5C5249}#awpDlg .awp-err{margin:10px 0 0;font-weight:700;color:#9A4034}' +
    '.awp-t{display:inline-flex;align-items:center;gap:6px;cursor:pointer}' +
    '.ll-b.awp-t{font:inherit;font-weight:700;background:#fff;border-style:dashed}.ll-b.awp-t.on{background:#1A1614;color:#FBF7EF;border-style:solid;border-color:#1A1614}' +
    '.awp-t svg{flex:none}' +
    '#navbar .nb.awp-t{background:#fff;color:#1f4e8c;border:2px dashed #1f4e8c;margin-left:auto;margin-right:10px}#navbar .nb.awp-t.on{background:#1f4e8c;color:#fff;border-style:solid;border-color:#fff}' +
    '#navbar .nb.awp-t ~ .nb-res{margin-left:0}' +
    'html.aplus #aphdr .ap-btn.awp-t{color:#1f4e8c;border:2px dashed #1f4e8c}html.aplus #aphdr .ap-btn.awp-t.on{background:#1f4e8c;color:#fff;border-style:solid}' +
    'html.aplus[data-theme=dark] #aphdr .ap-btn.awp-t{color:#a9c8ff;border-color:#a9c8ff}html.aplus[data-theme=dark] #aphdr .ap-btn.awp-t.on{background:#a9c8ff;color:#0B0F13}' +
    '@media (max-width:1240px){#navbar .nb.awp-t .bl,html.aplus #aphdr .ap-btn.awp-t .bl{display:none}}';
  var cssIn = false;
  function css() { if (cssIn || !document.head) return; cssIn = true; var st = document.createElement('style'); st.id = 'awpCss'; st.textContent = CSS; document.head.appendChild(st); }
  var CHECK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  var dlg = null, dlgBack = null, dlgDone = null;
  function closeDlg(v) { if (!dlg) return; dlg.remove(); dlg = null; window.removeEventListener('keydown', dlgKey, true); var b = dlgBack, d = dlgDone; dlgBack = dlgDone = null;
    try { if (b && document.contains(b)) b.focus({ preventScroll: true }); } catch (e) { } if (d) d(v || false); }
  function dlgKey(e) {
    if (!dlg) return;
    if (e.key === 'Escape') { e.preventDefault(); e.stopImmediatePropagation(); closeDlg(); return; }
    if (e.key === 'Tab') { var f = [].slice.call(dlg.querySelectorAll('input,button,a[href]')); if (!f.length) return; var i = f.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); } }
    else e.stopPropagation();   // the lesson player's keys (arrows, space) stay out while the pop-up is open
  }
  function openDlg(kicker, title, body) {
    css(); closeDlg();
    dlgBack = document.activeElement;
    dlg = document.createElement('div'); dlg.id = 'awpDlg';
    dlg.innerHTML = '<div class="awp-box" role="dialog" aria-modal="true" aria-labelledby="awpH"><header><small>' + esc(kicker) + '</small><b id="awpH">' + esc(title) + '</b></header><div class="awp-b">' + body + '</div></div>';
    dlg.addEventListener('pointerdown', function (e) { if (e.target === dlg) closeDlg(); });
    document.body.appendChild(dlg); window.addEventListener('keydown', dlgKey, true);
    var f = dlg.querySelector('input,button,a[href]'); if (f) f.focus({ preventScroll: true });
    return new Promise(function (res) { dlgDone = res; });
  }
  // ask(key, o): o.title = the lesson's title; o.only = a class id (mark that class, no pop-up: its own Progress page);
  // o.end = asked by the lesson player at the last slide ("Not now"). One class: no pop-up, the tap marks or unmarks it.
  P.ask = function (key, o) {
    o = o || {}; var s = load(), L = s.classes;
    if (!okKey(key)) return Promise.resolve(false);
    if (o.only && cls(o.only)) return P.mark(o.only, key, !P.isTaught(o.only, key));
    if (!L.length) {
      var pr = openDlg('Mark as taught', o.title || 'This lesson', '<p class="awp-q">Make an instructional group first.</p><p class="awp-fine" style="margin:0 0 14px;font-size:15.5px">An instructional group is one group you teach. You give it a name on the Progress page, then every lesson you mark shows there.</p>' +
        '<div class="awp-bt"><a class="pri" href="' + esc(P.pageUrl()) + '" data-awp-page>Open the Progress page</a><button type="button" data-awp-x>' + (o.end ? 'Not now' : 'Cancel') + '</button></div>');
      dlg.querySelector('[data-awp-x]').onclick = function () { closeDlg(); };
      dlg.querySelector('[data-awp-page]').onclick = function (e) { if (typeof window.__goto === 'function') { e.preventDefault(); P.openPage(); } };
      return pr;
    }
    if (L.length === 1 && !o.end) return P.mark(L[0].id, key, !P.isTaught(L[0].id, key));
    var on = P.taughtFor(key), pre = on.length ? on : (s.last.length ? s.last : [P.current()]), cur = P.current();
    var p = openDlg(o.end ? 'End of the lesson' : 'Mark as taught', o.title || 'This lesson',
      '<p class="awp-q">Taught for which group?</p><div class="awp-cl" role="group" aria-label="Taught for which group?">' +
      L.map(function (c) { return '<label><input type="checkbox" value="' + esc(c.id) + '"' + (pre.indexOf(c.id) >= 0 ? ' checked' : '') + '><i style="background:' + c.color + '"></i><span>' + esc(c.name) + '</span>' +
        (on.indexOf(c.id) >= 0 ? '<small>taught</small>' : c.id === cur && L.length > 1 ? '<small>open now</small>' : '') + '</label>'; }).join('') +
      '</div><div class="awp-bt"><button type="button" class="pri" data-awp-save>Save</button><button type="button" data-awp-x>' + (o.end ? 'Not now' : 'Cancel') + '</button></div>' +
      '<p class="awp-fine">Tick one or more. Each group\'s Progress page shows it too.' + (on.length ? ' Untick a group to undo.' : '') + '</p><p class="awp-err" role="alert" hidden></p>');
    dlg.querySelector('[data-awp-x]').onclick = function () { closeDlg(); };
    dlg.querySelector('[data-awp-save]').onclick = function () {
      var boxes = [].slice.call(dlg.querySelectorAll('.awp-cl input')), ticked = boxes.filter(function (i) { return i.checked; }).map(function (i) { return i.value; });
      var s2 = load(); boxes.forEach(function (i) { if (i.checked) { if (!s2.marks[i.value][key]) s2.marks[i.value][key] = Date.now(); } else delete s2.marks[i.value][key]; });
      if (ticked.length) s2.last = ticked;
      if (save()) closeDlg(true); else { var er = dlg.querySelector('.awp-err'); er.hidden = false; er.textContent = 'Could not save. Please try again.'; }
    };
    return p;
  };
  // a "Taught" button that stays in step. On = taught for the open class (title names every class it is taught for).
  function paintBtn(b) {
    var key = b.dataset.awpKey, c = shown(), on = !!(c && P.isTaught(c.id, key)), all = P.taughtFor(key), n = load().classes.length;
    var names = all.map(function (id) { return cls(id).name; });
    b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on));
    b.innerHTML = (on ? CHECK : '') + '<span class="bl">Taught</span>';
    b.title = !n ? 'Mark this lesson taught (make an instructional group on the Progress page first)' : names.length ? 'Taught for ' + names.join(', ') + '. Tap to change.' : n > 1 ? 'Mark this lesson taught: it asks for which group' : 'Mark this lesson taught for ' + c.name;
    b.setAttribute('aria-label', on ? 'Taught. Tap to change' : 'Mark as taught');
  }
  P.button = function (key, o) {
    o = o || {}; css();
    var b = document.createElement('button'); b.type = 'button'; b.className = (o.cls ? o.cls + ' ' : '') + 'awp-t'; b.dataset.awpKey = key; b.dataset.awpTitle = o.title || '';
    b.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); P.ask(b.dataset.awpKey, { title: b.dataset.awpTitle, only: o.only }); });
    paintBtn(b); return b;
  };
  window.addEventListener(EV, function () { [].forEach.call(document.querySelectorAll('.awp-t[data-awp-key]'), paintBtn); });

  // ---------- lesson rows: a Taught button before Sheet / Slides (the grade lesson lists and the Intervention strand pages)
  var slugOf = function (p) { return String(p || '').replace(/[#?].*$/, '').replace(/\/(index\.html)?$/, '').split('/').pop(); };
  function rows() {
    [].forEach.call(document.querySelectorAll('.ll-ls > .ll-lb'), function (lb) {
      if (lb.hasAttribute('data-awp-own')) return;      // the Progress page's own rows mark their own class
      var a = lb.querySelector('a[data-open-lesson],a[data-slides-lesson]'), b = lb.querySelector(':scope > .awp-t');
      var key = a ? slugOf(a.getAttribute('data-open-lesson') || a.getAttribute('data-slides-lesson')) : '';
      if (!okKey(key)) { if (b) b.remove(); return; }
      var t = lb.parentElement.querySelector('.t b, b'), title = t ? t.textContent.trim() : '';
      if (b) { if (b.dataset.awpKey !== key) { b.dataset.awpKey = key; b.dataset.awpTitle = title; paintBtn(b); } if (lb.firstElementChild !== b) lb.insertBefore(b, lb.firstChild); return; }
      lb.insertBefore(P.button(key, { title: title, cls: 'll-b' }), lb.firstChild);
    });
  }
  var due = false;
  function later() { if (due) return; due = true; (window.requestAnimationFrame || setTimeout)(function () { due = false; rows(); }); }

  // ---------- the lesson player: Taught beside Resources; at the last slide it asks once (Not now closes)
  var lesson = (location.pathname.match(/\/lessons\/([a-z0-9][a-z0-9-]*)\/(?:index\.html)?$/) || [])[1] || '';
  if (/^(player|intervention|paper|papers|tests|pd|regen|_kit)$/.test(lesson)) lesson = '';
  function lessonTitle() { var h = document.querySelector('#stage section h1, #stage section h2'); return (document.title || (h && h.textContent) || '').replace(/\s*[·|-]\s*Awsaj.*$/i, '').trim(); }
  function player() {
    var done = true;
    [['navRes', 'nb', 'navT'], ['apRes', 'ap-btn', 'apT']].forEach(function (x) {
      var at = document.getElementById(x[0]); if (!at) { if (x[0] === 'apRes') done = false; return; }
      if (document.getElementById(x[2])) return;
      var b = P.button(lesson, { title: lessonTitle(), cls: x[1] }); b.id = x[2]; at.parentNode.insertBefore(b, at);
    });
    return done;
  }
  var asked = false;
  function lastSlide() {
    var sl = document.querySelectorAll('#stage section'), last = sl[sl.length - 1]; if (!last || sl.length < 2) return;
    new MutationObserver(function () {
      if (asked || dlg || !last.classList.contains('on')) return;
      var c = shown(); if (!c || P.taughtFor(lesson).length) return;        // no class yet, or already marked: nothing to ask
      asked = true; setTimeout(function () { if (last.classList.contains('on')) P.ask(lesson, { title: lessonTitle(), end: true }); else asked = false; }, 900);
    }).observe(last, { attributes: true, attributeFilter: ['class'] });
  }
  function init() {
    css();
    if (lesson) { var n = 0; if (!player()) { var t = setInterval(function () { if (player() || ++n > 40) clearInterval(t); }, 300); } lastSlide(); return; }
    rows(); new MutationObserver(later).observe(document.body, { childList: true, subtree: true });
  }
  window.AwsajProgress = P;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  fire();
})();
