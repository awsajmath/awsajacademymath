/* My PD book: see my-book.html. */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, KEY = 'awsaj_pd_mybook_', who = 'A', B = {}, F = {}, order = [], pages = [], cur = 1, got = {}, doc, win, Z = 1, TAPS = [], MANY = [];
  var get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, put = function (k, v) { try { localStorage.setItem(k, v); return true; } catch (e) { return false; } };
  function load(w) { try { return JSON.parse(get(KEY + w)) || {}; } catch (e) { return {}; } }
  function save() {
    B[who].at = Date.now(); var ok = put(KEY + who, JSON.stringify(B[who])); $('saved').textContent = ok ? '✓ Saved on this computer' : 'This browser cannot save. Download before you close.';
  }
  // the store is the book: every change reads it again first, so that a second tab with the same book never puts an old copy back
  function pull() { ['A', 'B'].forEach(function (w) { if (!B[w] || get(KEY + w)) B[w] = load(w); B[w].v = B[w].v || {}; }); }
  pull(); if (get(KEY + 'who') === 'B') who = 'B';

  // ---------- the pages: every place to fill in becomes a field. F[id] = {t: text|pick|tick|num, el, sec, set(v)}
  var CSS = 'html{background:#6B6158}body{margin:0}.page{margin:14px auto!important}[data-w]{position:relative}.mbf{position:absolute;inset:0;width:100%;height:100%;margin:0;border:0;padding:0 5px;resize:none;overflow:hidden;background:#FFF6D6;border-radius:5px;font:600 13px Archivo,sans-serif;color:#123F8C;outline:0;display:block}' +
    '.ln .mbf{inset:-4px 0 0;height:calc(100% + 4px)}.mbf:focus{background:#fff;box-shadow:0 0 0 2.5px #1F4E8C;z-index:5}.mbf.has{background:#EEF4FF}td .mbf{border-radius:3px}td[data-w]{padding:0!important}[data-o],[data-tick]{cursor:pointer}[data-o]:hover,[data-tick]:hover{background:#FFF0C9}' +
    '[data-o].on{background:#1F4E8C!important;color:#fff!important}[data-tick]{position:relative}[data-tick].on::after{content:"✓";position:absolute;inset:-7px -4px -4px;font:900 21px/22px Archivo,sans-serif;text-align:center;color:#1B6130}[data-kind=number] .mbf{text-align:center;padding:0;font-weight:900;font-size:15px}' +
    '[data-o]:focus-visible,[data-tick]:focus-visible{outline:3px solid #1F4E8C;outline-offset:2px}';
  // until the book marks its places itself, find them by their classes
  function mark(sec) {
    var id = sec.id, n = 0, q = function (s) { return [].slice.call(sec.querySelectorAll(s)); }, nm = function (e, t) { return id + '-' + t + (++n); };
    q('.ln > i').forEach(function (e) { e.dataset.w = nm(e, 'l'); });
    q('.wl,.nl').forEach(function (e) { if (e.closest('[data-w]')) return; var g = [e], x = e; while ((x = x.nextElementSibling) && x.className === e.className) g.push(x); var d = doc.createElement('div'); e.parentNode.insertBefore(d, e); g.forEach(function (y) { d.appendChild(y); }); d.dataset.w = nm(e, 'n'); d.dataset.lines = g.length; });
    q('.fill td').forEach(function (e) { if (!e.children.length && !e.textContent.trim()) e.dataset.w = nm(e, 'c'); else if (/^Grade level<br>Intervention$/.test(e.innerHTML)) { e.innerHTML = '<span data-o="g" class="pk">Grade level</span><br><span data-o="i" class="pk">Intervention</span>'; e.dataset.pick = nm(e, 'p'); } });
    q('.sort .opts,span.opts').forEach(function (e) { e.dataset.pick = nm(e, 'p'); [].forEach.call(e.children, function (c, i) { c.dataset.o = i; }); });
    q('.bxk,.done > i,.tried > i,.check i').forEach(function (e) { e.dataset.tick = nm(e, 't'); });
    q('.fields > div').forEach(function (e) { var i = doc.createElement('i'); i.style.cssText = 'display:block;height:26px;margin-top:4px'; e.appendChild(i); i.dataset.w = nm(e, 'f'); });
    if (id === 'a2') q('i').forEach(function (e) { if (/width:\s*24px/.test(e.getAttribute('style') || '')) { e.dataset.w = nm(e, 'o'); e.dataset.kind = 'number'; } });
  }
  function fit(t) { var s = t._max || 13; t.style.fontSize = s + 'px'; while (s > 7 && (t.scrollHeight > t.clientHeight + 2 || t.scrollWidth > t.clientWidth + 1)) t.style.fontSize = (s -= .5) + 'px'; t._fs = s; }
  function setUp() {
    doc = $('fBook').contentDocument; win = $('fBook').contentWindow; var st = doc.createElement('style'); st.textContent = CSS; doc.head.appendChild(st);
    pages = [].slice.call(doc.querySelectorAll('section.page')); if (!doc.querySelector('[data-w]')) pages.forEach(mark);
    pages.forEach(function (sec, pi) {
      [].forEach.call(sec.querySelectorAll('[data-w]'), function (e) {
        var id = e.dataset.w, L = +e.dataset.lines || 1, num = e.dataset.kind === 'number', t = doc.createElement('textarea'), words = AwsajBookWords(e, sec); t.className = 'mbf'; t.rows = 1; t.spellcheck = false; t.maxLength = num ? 1 : e.dataset.kind === 'answer' ? 6 : 400; t.setAttribute('aria-label', words); if (num) t.inputMode = 'numeric';
        if (getComputedStyle(e).position === 'static') e.style.position = 'relative'; e.appendChild(t); var cell = e.tagName === 'TD'; var own = e.textContent.trim(); if (own) { t.style.top = '22px'; t.style.height = 'calc(100% - 22px)'; cell = true; } if (L > 1) { t.style.lineHeight = (e.offsetHeight / L) + 'px'; t._max = 14; } else if (!cell) t.style.lineHeight = (t.offsetHeight) + 'px'; else { t.style.lineHeight = 1.25; t.style.paddingTop = '4px'; }
        t.addEventListener('input', function () { if (num) t.value = t.value.replace(/[^1-6]/g, ''); else if (L === 1 && !cell) t.value = t.value.replace(/\n/g, ' '); keep(id, t.value); fit(t); t.classList.toggle('has', !!t.value); });
        t.addEventListener('focus', function () { taps(id, t); }); t.addEventListener('click', function () { if ($('taps').hidden) taps(id, t); }); t.addEventListener('blur', function () { setTimeout(function () { if (doc.activeElement === doc.body) $('taps').hidden = true; }, 180); });
        F[id] = { t: num ? 'num' : 'text', el: t, box: e, sec: pi, lines: L, cell: cell, set: function (v) { t.value = v || ''; t.classList.toggle('has', !!v); fit(t); } };
      });
      [].forEach.call(sec.querySelectorAll('[data-pick]'), function (e) {
        var id = e.dataset.pick, os = [].slice.call(e.querySelectorAll('[data-o]')); F[id] = { t: 'pick', el: e, os: os, sec: pi, set: function (v) { os.forEach(function (o) { var on = (v || '').split(',').indexOf(o.dataset.o) >= 0; o.classList.toggle('on', on); o.setAttribute('aria-pressed', on); }); } };
        os.forEach(function (o) { btn(o, function () { pull(); var k = o.dataset.o, a = (B[who].v[id] || '').split(',').filter(Boolean), i = a.indexOf(k), v; if (i >= 0) a.splice(i, 1); else if (MANY.indexOf(id) >= 0) a.push(k); else a = [k]; v = a.join(','); F[id].set(v); keep(id, v); }); });
      });
      [].forEach.call(sec.querySelectorAll('[data-tick]'), function (e) { var id = e.dataset.tick; F[id] = { t: 'tick', el: e, sec: pi, set: function (v) { e.classList.toggle('on', !!v); e.setAttribute('aria-pressed', !!v); } }; btn(e, function () { var v = e.classList.contains('on') ? '' : 1; F[id].set(v); keep(id, v); }); });
    });
    doc.addEventListener('input', function () { typed = Date.now(); }); doc.addEventListener('click', function (e) { var a = e.target.closest('a[href]'); if (!a) return; e.preventDefault(); var s = pages[cur - 1].id; if (a.getAttribute('href')[0] === '#') { a = doc.querySelector(a.getAttribute('href')); if (a) go(pages.indexOf(a) + 1); } else if (/^https?:\/\/[^\/]+\/$/.test(a.href)) { if (OUT[s] === 'Site' && !been[s]) next = SITE[s] || ''; view(where(s) || 'Site'); } else site(a.href); });
    win.addEventListener('scroll', see, { passive: true }); size(); show(); go(+get(KEY + 'pg') || 1); lamp(false); tell('A', 50); tell('B', 50); if (!get(KEY + 'met')) start();
  }
  function btn(e, f) { e.tabIndex = 0; e.setAttribute('role', 'button'); e.addEventListener('click', f); e.addEventListener('keydown', function (k) { if (k.key === 'Enter' || k.key === ' ') { k.preventDefault(); f(); } }); }
  // a page about the pair (practice groups, the first assessment and lesson, the plan) is saved in both books, so nobody types it twice
  var OURS = /^(a2-(partner|step|ready)|a3-|a4b-|a5-|a6-(?!answer)|a7-|a8-(?!the-first|i-)|plan-|pk-|k-|g\d-|iv-|[a-z0-9]+-step-|(today|s2|a4|a4t|a4c)-ready$)/, MINE = /notes$/;
  function two() { return get(KEY + 'met') && !get(KEY + 'solo'); }
  function set1(w, id, v) { if (v) B[w].v[id] = v; else delete B[w].v[id]; }
  function keep(id, v) {
    var o = who === 'A' ? 'B' : 'A', both = two() && OURS.test(id) && !MINE.test(id); pull(); set1(who, id, v); if (/^exit-/.test(id)) (B[who].auto = B[who].auto || {})[id] = '~';   // ~ = the person changed or emptied it: leave it alone
    if (both) { set1(o, id, v); exits(o); put(KEY + o, JSON.stringify(B[o])); } exits(who); if (/^cover-/.test(id)) names(); save(); tell(who); step(); if (both) { tell(o); $('saved').textContent = '✓ Saved in both books'; }
  }
  // the exit ticket starts with what the book knows already: the grades, the day of the assessment and the first lesson. The person can change it
  function exits(w) {
    var V = B[w].v, A = B[w].auto = B[w].auto || {}, S = { 'exit-grades-i-teach': V['cover-grades-i-teach'] || V['cover-my-grade-team'] };
    ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5', 'iv'].forEach(function (g) { S['exit-day'] = S['exit-day'] || V[g + '-day']; S['exit-my-first-lesson'] = S['exit-my-first-lesson'] || V[g + '-our-first-lesson']; ['standard', 'priority', 'essential'].forEach(function (p) { var k = g + '-' + p + '-ours'; if (V[k] && F[k] && !S['exit-my-first-lesson']) S['exit-my-first-lesson'] = F[k].el.closest('tr').children[1].textContent.trim(); }); });
    for (var k in S) if (A[k] !== '~' && (!V[k] || A[k] === V[k])) { if (S[k]) { V[k] = A[k] = S[k]; } else if (A[k]) { delete V[k]; delete A[k]; } if (w === who && F[k]) F[k].set(V[k]); }
  }
  function names() { $('wB').firstChild.textContent = get(KEY + 'solo') ? '+' : 'B'; ['A', 'B'].forEach(function (w) { var n = B[w].v[nameId()]; $('n' + w).textContent = n ? n.trim().slice(0, 24) : w === 'B' && get(KEY + 'solo') ? 'Add a partner' : 'Partner ' + w; }); }
  function nameId() { return 'cover-my-name'; }
  function show() { for (var k in F) F[k].set(B[who].v[k]); $('wA').setAttribute('aria-pressed', who === 'A'); $('wB').setAttribute('aria-pressed', who === 'B'); names(); put(KEY + 'who', who); step(); }
  // ---------- answers to tap instead of typing
  function taps(id, t) {
    var T = TAPS.filter(function (x) { return x[3].test(id); })[0], X = $('taps'); if (!T) { X.hidden = true; return; } var L = T[1], many = T[2]; X.innerHTML = many ? '<small>Tap one or more, or type your own.</small>' : '<small>Tap one, or type your own.</small>'; L.forEach(function (s) { var b = document.createElement('button'); b.type = 'button'; b.textContent = s; b.onpointerdown = function (e) { e.preventDefault(); }; var part = function () { return t.value.split(/;\s*/).filter(Boolean); }, lit = function () { b.setAttribute('aria-pressed', part().indexOf(s) >= 0); }; lit(); b.onclick = function () { var v = part(), i = v.indexOf(s); if (i >= 0) v.splice(i, 1); else if (many) v.push(s); else v = [s]; t.value = v.join('; '); t.dispatchEvent(new win.Event('input')); if (many) lit(); else X.hidden = true; }; X.appendChild(b); });
    X.hidden = false; place(t);
  }
  function place(t) {
    var X = $('taps'), r = t.getBoundingClientRect(), top = 58 + r.bottom * Z + 8; X.style.left = Math.max(8, Math.min(innerWidth - X.offsetWidth - 8, r.left * Z - 20)) + 'px'; X.style.top = (top + X.offsetHeight > innerHeight ? 58 + r.top * Z - X.offsetHeight - 8 : top) + 'px';
  }
  // ---------- the live part (live-link.js): what each book sends when the person typed the live code. No names: the team, the ticks, the answers
  var L = window.AwsajPdLive, room = get(KEY + 'room') || '', tm = {}, waits = {};
  function lid(w) { var i = get(KEY + 'id' + w); if (!i) { i = [].map.call(crypto.getRandomValues(new Uint8Array(16)), function (b) { return ('0' + b.toString(16)).slice(-2); }).join(''); put(KEY + 'id' + w, i); } return i; }
  function lamp(ok) { $('lv').hidden = !room; $('lv').className = ok ? 'on' : ''; $('lv').title = ok ? 'Live code ' + room + '. Your answers go to the group without your name.' : 'Not connected now. Your book still works, and sends when it can.'; }
  function clean(t) { ['A', 'B'].forEach(function (w) { (B[w].v['cover-my-name'] || '').split(/\s+/).forEach(function (n) { if (n.length > 2) t = t.replace(new RegExp('(^|[^\\p{L}])' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(?![\\p{L}])', 'giu'), '$1\u2026'); }); }); return t; }
  function tell(w, wait) {
    if (!room || !L.here || !get(KEY + 'met')) return; if (w === 'B' && get(KEY + 'solo')) return; clearTimeout(tm[w]);
    tm[w] = setTimeout(function () {
      var V = B[w].v, v = {}; for (var k in V) if (F[k] && !L.secret(k)) v[k] = F[k].t === 'text' ? clean(String(V[k])) : V[k];
      L.put(room, { id: lid(w), team: get(KEY + 'team') || '', v: v }).then(function () { waits[w] = 0; lamp(true); }, function (e) { lamp(false); waits[w] = Math.min(60000, (waits[w] || 4000) * 2); if (e !== 404) tell(w, waits[w]); });
    }, wait || 1200);
  }
  // ---------- follow the presenter: Start activity on a slide opens that page here. A person who is typing gets a button instead
  var seen = +get(KEY + 'atn') || 0, typed = 0, next = '', gone = 0, asked = 0, been = {};
  var SITE = { today: 'home', a1b: 'grade', a2: 'home', a3: 'assess', s2: 'home', a6: 'number-fluency.html', a8: 'track' };   // what Site shows first in that activity
  function look() {
    if (!room || !L.here || !doc || document.hidden || !get(KEY + 'met') || !$('hello').hidden) return;
    L.look(room).then(function (x) { var o = x.at, m = (x.to || {})[get(KEY + 'team') || '']; if (m && (!o || m.n > o.n)) o = m; if (!x.live || !o || o.n === seen) return; seen = o.n; put(KEY + 'atn', seen); if (o.w) return watch(o.p); put(KEY + 'atp', o.p); come(o.p, o.ask); acts(); }, function () { });
  }
  function title(i) { return pages[i].querySelector('h1,h2').textContent.replace(/\s+/g, ' ').replace(/^\d\w?\s?(?=[A-Z])/, '').trim(); }
  // the presenter shows it on the site first (Go live): nobody is moved
  function watch(p) { var i = pages.findIndex(function (s) { return s.id === p; }); if (i < 0) { if ($('go').className === 'eyes') $('go').hidden = true; return; } say('Look at the board. Your presenter is showing: ' + title(i), '', null, 0, 'OK'); $('go').className = 'eyes'; }
  function come(p, ask) {
    var i = pages.findIndex(function (s) { return s.id === p; }), v = document.body.className || 'vBook', a = doc.activeElement; if (i < 0) return; var lead1 = function () { next = SITE[p] || ''; };
    var t = (L.no[p] || '').replace('↺', '').replace('✓', ''); t = (t ? t + '. ' : '') + title(i); if (cur === i + 1) { lead1(); if (!ask) return say((v === 'vBook' ? 'Now: ' : 'Your turn: ') + t, '', null, 6000); }
    var was = [v.slice(1), cur], to = function () { lead1(); view('Book'); go(i + 1); }; asked = 0; if (ask) { asked = i + 1; return say('Your presenter sends your team to ' + t, 'Go there', to, 0, 'Stay here'); }
    if (v === 'vBook' && a && /mbf/.test(a.className) && Date.now() - typed < 20000) { asked = i + 1; return say('Your presenter started ' + t, 'Go there', to, 0, 'Stay here'); }
    to(); say('Now: ' + t, 'Go back', function () { go(was[1]); view(was[0]); }, 12000);
  }
  function say(t, b, f, ms, s) { $('go').className = ''; var z = $('go').querySelector('.st'); z.hidden = !s; z.textContent = s || ''; z.onclick = function () { $('go').hidden = true; }; clearTimeout(gone); $('go').querySelector('b').textContent = t; var x = $('go').querySelector('button'); x.hidden = !b; x.textContent = b; x.onclick = function () { $('go').hidden = true; f(); }; $('go').hidden = false; if (ms) gone = setTimeout(function () { $('go').hidden = true; }, ms); }
  // the activity numbers at the bottom, as on the slides: gold = this page, green = its "ready" box is ticked, blue ring = the presenter is here
  function acts() {
    var A = $('acts'); if (!A.firstChild) pages.forEach(function (s, i) {
      var n = L.no[s.id]; if (!n || s.id === 'a5b') return; if (s.id === 'today' || s.id === 's2') { var h = document.createElement('small'); h.textContent = 'Session ' + (s.id === 's2' ? 2 : 1); A.appendChild(h); }
      var b = document.createElement('button'); b.type = 'button'; b.dataset.p = s.id; b.textContent = n; b.title = title(i); b.setAttribute('aria-label', (/\d/.test(n) ? 'Activity ' + n + ', ' : '') + title(i)); b.onclick = function () { next = SITE[s.id] || ''; go(i + 1); }; A.appendChild(b);
    });
    var c = (pages[cur - 1] || {}).id, at = room && get(KEY + 'atp'); if (c === 'a5b') c = 'a5'; if (at === 'a5b') at = 'a5'; [].forEach.call(A.querySelectorAll('button'), function (b) { var p = b.dataset.p, on = p === c; b.className = (on ? 'now ' : '') + (B[who].v[p + '-ready'] ? 'ok ' : '') + (p === at ? 'here' : ''); if (on) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current'); });
  }
  // when to go to the site, and when to come back: the site part of this page first, then its answers and its "ready" box
  var OUT = { today: 'Site', a1b: 'Site', a2: 'Site', a4: 'Pair', a3: 'Site', s2: 'Site', a4b: 'Pair', a4t: 'Pair', a4s: 'Pair', a4c: 'Pair', a5: 'Pair', a6: 'Site', a7: 'Site', a8: 'Site' };
  function where(p) { var v = OUT[p], u = ''; try { u = $('fSite').contentWindow.location.pathname; } catch (e) { } return v === 'Pair' && /\/lessons\//.test(u) ? 'Site' : v; }   // the lesson is open already: back to it
  function cue() {
    acts(); var c = $('cue'), s = pages[cur - 1], p = s && s.id, v = p && where(p), a = p ? steps() : [], r = p + '-ready'; if (!p || $('nav').hidden || !F[r]) { c.hidden = true; return; } c.hidden = false;
    var left = a.length ? a.some(function (k) { return !B[who].v[k]; }) : v && !been[p]; c.dataset.v = '';
    if (B[who].v[r]) { c.className = 'ok'; c.textContent = '\u2713 This page is done'; }
    else if (v && left) { c.className = ''; c.dataset.v = v; c.textContent = v === 'Pair' ? '1. Tap Pair page and open your lesson. Then come back here' : '1. Tap Site and do the steps there. Then come back here'; }
    else { c.className = 'b'; c.textContent = (v ? '2. ' : '') + 'Answer here, then tick \u201cWe are ready\u201d'; }
  }
  $('cue').onclick = function () { var v = this.dataset.v, f = F[pages[cur - 1].id + '-ready']; if (v) { been[pages[cur - 1].id] = 1; view(v); } else f.el.scrollIntoView({ block: 'center' }); };
  // Site opens the page that the activity needs, once
  function lead() {
    var n = next, f = $('fSite'); next = ''; if (!n) return; f.src = '../../' + (/html$/.test(n) ? n : 'index.html'); if (/html$/.test(n)) return;
    var g = get(KEY + 'team') || '', s = n === 'grade' ? '[data-grade="' + (/^\d$/.test(g) ? 'G' + g : g === 'PK4' ? 'PK' : g) + '"]' : '[data-nav="' + n + '"]', k = 0; f.addEventListener('load', function () { var w = setInterval(function () { var b; try { b = f.contentDocument.querySelector(s); } catch (e) { } if (b) b.click(); if (b || ++k > 40) clearInterval(w); }, 150); }, { once: true });
  }
  setInterval(look, 6000); document.addEventListener('visibilitychange', look);
  function leave() { ['A', 'B'].forEach(function (w) { clearTimeout(tm[w]); if (room) L.put(room, { id: lid(w), off: 1 }).catch(function () { }); }); room = ''; put(KEY + 'room', ''); lamp(false); }
  $('lv').onclick = function () { start(); $('inC').focus(); };
  // ---------- on the site: the next step of the page they are on, to tick without going back to the book
  function steps() { return Object.keys(F).filter(function (k) { return F[k].t === 'tick' && F[k].sec === cur - 1 && /^[a-z0-9]+-step-|^a4b-(guide|show-me|class-echo|the-on-a-problem)-$/.test(k); }); }
  function words(e) { var x = e.closest('li,.done,tr') || e.parentNode, c = x.cloneNode(true); if (x.tagName === 'TR') { var d = x.children; return d[1].textContent.trim() + ': ' + d[2].textContent.trim(); } [].forEach.call(c.querySelectorAll('.m,textarea,i'), function (y) { y.remove(); }); return c.textContent.replace(/\s+/g, ' ').replace(/ (Example a|A)nswers: page.*$/, '').trim(); }
  function step() {
    var a = steps(), n = a.filter(function (k) { return !B[who].v[k]; })[0], s = $('stp'), t = n ? (L.no[pages[cur - 1].id] || '') + ' · ' + 'Step ' + (a.indexOf(n) + 1) + ': ' + words(F[n].el) : (a.length ? 'All steps done. ' : 'Done here? ') + 'Back to my book: answer, then tick \u201cWe are ready\u201d'; s.hidden = $('nav').hidden === false || !F[(pages[cur - 1] || {}).id + '-ready']; cue(); s.className = n ? '' : 'ok all'; s.dataset.k = n || ''; s.title = n ? 'Done? Tap the box' : '';
    s.querySelector('span').textContent = t; s.setAttribute('aria-label', n ? 'Done? Tick ' + t : t);
  }
  // a long step shows 2 lines: a tap on the words opens it, a tap on the box ticks it
  $('stp').onclick = function (e) { var k = this.dataset.k, s = this, w = s.querySelector('span'); if (!k) return view('Book'); if (s.className === 'ok') return; if (e.target === w && !s.className && w.scrollHeight > w.clientHeight + 2) { s.className = 'open'; return; } F[k].set(1); keep(k, 1); s.className = 'ok'; setTimeout(step, 700); };
  // ---------- where we are
  function size() { if (!doc) return; var z = Math.max(.9, Math.min(1.5, (innerWidth - 60) / 800)); doc.documentElement.style.zoom = z; Z = 1; }
  function go(n) { cur = Math.max(1, Math.min(pages.length, n)); pages[cur - 1].scrollIntoView(); mk(); }
  function mk() { $('no').textContent = cur + ' / ' + pages.length; put(KEY + 'pg', cur); if (asked === cur) { asked = 0; $('go').hidden = true; } step(); }
  function see() { var a = doc.activeElement; if (!$('taps').hidden && a && a.className.indexOf('mbf') === 0) place(a); var y = win.innerHeight * .4; pages.some(function (p, i) { if (p.getBoundingClientRect().bottom > y) { if (cur !== i + 1) { cur = i + 1; mk(); } return true; } }); }
  function view(v) { if (v !== 'Book' && pages[cur - 1]) been[pages[cur - 1].id] = 1; ['Book', 'Pair', 'Site'].forEach(function (k) { $('f' + k).hidden = k !== v; $('v' + k).setAttribute('aria-pressed', k === v); }); $('nav').hidden = v !== 'Book'; step(); document.body.className = 'v' + v; $('taps').hidden = true; if (v === 'Pair' && !$('fPair').src) $('fPair').src = './'; if (v === 'Site' && next) lead(); else if (v === 'Site' && !$('fSite').src) $('fSite').src = '../../index.html'; }
  function site(u) { next = ''; $('fSite').src = u; view('Site'); }
  // a link that would open a new tab opens in the Site view (PDFs still open in a tab)
  ['fPair', 'fSite'].forEach(function (f) { $(f).addEventListener('load', function () { var d; try { d = $(f).contentDocument; } catch (e) { return; } if (!d) return; d.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[href]'); if (!a || !a.target || /\.pdf($|\?)/.test(a.href) || a.origin !== location.origin) return; e.preventDefault(); e.stopPropagation(); if (/\/pd\/book\/$/.test(a.href)) view('Book'); else site(a.href); }, true); }); });
  $('vBook').onclick = function () { view('Book'); }; $('vPair').onclick = function () { view('Pair'); }; $('vSite').onclick = function () { view('Site'); };
  $('wA').onclick = function () { who = 'A'; show(); }; $('wB').onclick = function () { if (get(KEY + 'solo')) return start(); who = 'B'; show(); }; $('bk').onclick = function () { go(cur - 1); }; $('nx').onclick = function () { go(cur + 1); }; addEventListener('resize', function () { size(); if (doc) go(cur); });

  // ---------- the first card (whose books) and Clear
  function start() { team = get(KEY + 'team') || ''; mark1(); ['A', 'B'].forEach(function (w) { $('in' + w).value = B[w].v['cover-my-name'] || ''; }); $('hello').hidden = false; $('inC').value = (/[?&]live=(\d{6})/.exec(location.search) || [])[1] || room; $('lC').hidden = $('lSee').hidden = !L.here; $('lNo').hidden = true; $(B.A.v['cover-my-name'] ? 'inB' : 'inA').focus(); }
  // the team: on both covers, and the pair page opens on that grade
  var team = '', NM = { PK4: 'PK4', K: 'Kindergarten' }; function mark1() { [].forEach.call(document.querySelectorAll('[data-team]'), function (b) { b.setAttribute('aria-pressed', b.dataset.team === team); }); }
  [].forEach.call(document.querySelectorAll('[data-team]'), function (b) { b.onclick = function () { team = b.dataset.team; mark1(); }; });
  function teamOn() { if (!team) return; put(KEY + 'team', team); ['A', 'B'].forEach(function (w) { B[w].v['cover-my-grade-team'] = NM[team] || 'Grade ' + team; }); var p = {}; try { p = JSON.parse(get('awsaj_pd_pair')) || {}; } catch (e) { } p.g = team; put('awsaj_pd_pair', JSON.stringify(p)); if ($('fPair').getAttribute('src')) $('fPair').src = './'; }
  $('hello').onsubmit = function (e) {
    e.preventDefault(); var c = $('inC').value.replace(/\D/g, ''); if (c && !team) return no('Tap your team first.');
    if (c && c !== room && L.here) { L.check(c).then(function (ok) { if (ok) { if (room) leave(); room = c; seen = 0; put(KEY + 'room', c); done(); setTimeout(look, 300); } else no('This code is not live. Look at the board again, or leave it empty.'); }, function () { no('The live part does not answer. Leave the code empty: your book works without it.'); }); return; }
    if (!c && room) leave(); done();
  };
  function no(t) { $('lNo').textContent = t; $('lNo').hidden = false; }
  function done() {
    pull(); teamOn(); var n = { A: $('inA').value.trim(), B: $('inB').value.trim() };
    ['A', 'B'].forEach(function (w) { var o = w === 'A' ? 'B' : 'A'; if (n[w]) B[w].v['cover-my-name'] = n[w]; if (n[o]) B[w].v['cover-my-partner'] = n[o]; put(KEY + w, JSON.stringify(B[w])); });
    if (n.B && get(KEY + 'solo')) for (var k in B.A.v) if (OURS.test(k) && !MINE.test(k) && !B.B.v[k]) B.B.v[k] = B.A.v[k];   // a partner who comes later gets the shared pages
    ['A', 'B'].forEach(function (w) { exits(w); put(KEY + w, JSON.stringify(B[w])); }); put(KEY + 'met', 1); put(KEY + 'solo', n.B ? '' : 1); if (!n.B) who = 'A'; $('hello').hidden = true; show(); save(); lamp(false); tell('A', 50); tell('B', 50);
  }
  $('clr').onclick = function () { $('sureN').textContent = $('n' + who).textContent; $('yes2').hidden = $('sureP').hidden = !two(); $('sure').hidden = false; $('no1').focus(); }; $('no1').onclick = function () { $('sure').hidden = true; };
  $('yes1').onclick = function () {   // the pages about the pair come back from the partner's book, or the next answer there would replace the partner's
    pull(); var o = B[who === 'A' ? 'B' : 'A'].v; var c = B[who].v; B[who] = { v: {} }; ['name', 'partner', 'grade-team'].forEach(function (k) { if (c['cover-my-' + k]) B[who].v['cover-my-' + k] = c['cover-my-' + k]; }); if (two()) { for (var k in o) if (OURS.test(k) && !MINE.test(k)) B[who].v[k] = o[k]; exits(who); } $('sure').hidden = true; show(); save(); tell(who); $('saved').textContent = 'This book is empty now.';
  };
  $('yes2').onclick = function () { if (room) leave(); ['idA', 'idB', 'met', 'solo', 'team', 'pg', 'who'].forEach(function (k) { try { localStorage.removeItem(KEY + k); } catch (e) { } }); B = { A: { v: {} }, B: { v: {} } }; ['A', 'B'].forEach(function (w) { put(KEY + w, '{"v":{}}'); }); who = 'A'; got = {}; $('sure').hidden = true; show(); go(1); start(); };
  // the same book in another tab: show here what was saved there (not in the place where this person types)
  addEventListener('storage', function (e) {
    if (!e.key || e.key.indexOf(KEY) || !doc) return; if (/(pg|who)$/.test(e.key)) return; pull(); room = get(KEY + 'room') || ''; lamp($('lv').className === 'on'); var a = doc.hasFocus() && doc.activeElement; for (var k in F) if (F[k].el !== a) F[k].set(B[who].v[k]); names(); if (get(KEY + 'met')) $('hello').hidden = true; else if (e.key === KEY + 'met') { who = 'A'; show(); start(); }
  });

  // ---------- the PDF: the answers of the open book, written on the book's own PDF
  function script(u) { return new Promise(function (y, n) { if (window.PDFLib) return y(); var s = document.createElement('script'); s.src = u; s.onload = y; s.onerror = n; document.head.appendChild(s); }); }
  function pic(f, w, h) {   // the text of one field as a picture (any language), 3 times the size of the page
    var c = document.createElement('canvas'), k = 3, t = f.el, fs = t._fs || 13, lh = parseFloat(t.style.lineHeight) || 1.25; if (lh < 3) lh *= fs; c.width = Math.ceil(w * k); c.height = Math.ceil(h * k); var g = c.getContext('2d'); g.scale(k, k); g.fillStyle = '#123F8C'; g.font = (f.t === 'num' ? 900 : 600) + ' ' + fs + 'px Archivo, sans-serif'; g.textBaseline = 'middle';
    var out = [], pad = 5; t.value.split('\n').forEach(function (p) { var l = ''; p.split(' ').forEach(function (x) { var y = l ? l + ' ' + x : x; if (l && g.measureText(y).width > w - pad * 2) { out.push(l); l = x; } else l = y; }); out.push(l); });
    var rtl = /[\u0590-\u08FF]/.test(t.value); g.direction = rtl ? 'rtl' : 'ltr'; g.textAlign = f.t === 'num' ? 'center' : rtl ? 'right' : 'left'; out.forEach(function (l, i) { g.fillText(l, f.t === 'num' ? w / 2 : rtl ? w - pad : pad, (f.cell ? 4 : 0) + lh * (i + .5)); }); return c.toDataURL('image/png');
  }
  function make() {
    return Promise.all([script('vendor/pdf-lib.min.js'), fetch('book/book-small.pdf').then(function (r) { if (!r.ok) throw r.status; return r.arrayBuffer(); }), document.fonts.load('600 13px Archivo')]).then(function (a) { return PDFLib.PDFDocument.load(a[1]); }).then(function (pdf) {
      var L = PDFLib, P = pdf.getPages(), V = B[who].v, blue = L.rgb(.12, .31, .55), green = L.rgb(.11, .38, .19), job = Promise.resolve();
      Object.keys(V).forEach(function (id) {
        var f = F[id]; if (!f) return; var pg = P[f.sec], S = pages[f.sec].getBoundingClientRect(), W = pg.getWidth(), H = pg.getHeight(), k = W / S.width, at = function (e) { var r = e.getBoundingClientRect(); return { x: (r.left - S.left) * k, y: H - (r.bottom - S.top) * k, w: r.width * k, h: r.height * k }; };
        if (f.t === 'pick') { f.os.filter(function (x) { return V[id].split(',').indexOf(x.dataset.o) >= 0; }).forEach(function (o) { var r = at(o); pg.drawEllipse({ x: r.x + r.w / 2, y: r.y + r.h / 2, xScale: r.w / 2 + 3, yScale: r.h / 2 + 2.5, borderColor: blue, borderWidth: 2 }); }); }
        else if (f.t === 'tick') { var q = at(f.el), m = Math.min(q.w, q.h, 13); q = { x: q.x + (q.w - m) / 2, y: q.y + (q.h - m) / 2, w: m, h: m }; pg.drawLine({ start: { x: q.x + q.w * .15, y: q.y + q.h * .5 }, end: { x: q.x + q.w * .42, y: q.y + q.h * .15 }, thickness: 2.4, color: green }); pg.drawLine({ start: { x: q.x + q.w * .42, y: q.y + q.h * .15 }, end: { x: q.x + q.w * 1.05, y: q.y + q.h * 1.05 }, thickness: 2.4, color: green }); }
        else { var b = at(f.el), im = pic(f, f.el.offsetWidth, f.el.offsetHeight); job = job.then(function () { return pdf.embedPng(im); }).then(function (g) { pg.drawImage(g, { x: b.x, y: b.y, width: b.w, height: b.h }); }); }
      });
      // an answer too long for its place is written in full on a page at the end
      var long = Object.keys(V).filter(function (id) { var f = F[id]; return f && f.t === 'text' && (f.el.scrollWidth > f.el.clientWidth + 1 || f.el.scrollHeight > f.el.clientHeight + 3); }).map(function (id) { return ['Page ' + (F[id].sec + 1) + ' · ' + F[id].el.getAttribute('aria-label'), V[id]]; });
      while (long.length) (function (im) { job = job.then(function () { return pdf.embedPng(im); }).then(function (g) { var q = pdf.addPage([595, 842]); q.drawImage(g, { x: 0, y: 0, width: 595, height: 842 }); }); })(more(long));
      return job.then(function () { return pdf.save(); });
    });
  }
  function more(L) {   // one page of long answers; takes from L what fits
    var c = document.createElement('canvas'), g; c.width = 1190; c.height = 1684; g = c.getContext('2d'); g.scale(2, 2); g.fillStyle = '#fff'; g.fillRect(0, 0, 595, 842); g.fillStyle = '#1A1614'; g.font = '800 24px Archivo'; g.fillText('My longer answers', 44, 70); var y = 104, first = true;
    while (L.length) {
      g.font = '500 13px Archivo'; var out = [], l = ''; L[0][1].split(/\s+/).forEach(function (x) { var z = l ? l + ' ' + x : x; if (l && g.measureText(z).width > 505) { out.push(l); l = x; } else l = z; }); out.push(l); if (!first && y + 24 + out.length * 18 > 800) break; first = false;
      var rtl = /[\u0590-\u08FF]/.test(L[0][1]); g.fillStyle = '#1A1614'; g.font = '800 13px Archivo'; g.fillText(L[0][0], 44, y); g.fillStyle = '#123F8C'; g.font = '500 13px Archivo'; g.direction = rtl ? 'rtl' : 'ltr'; g.textAlign = rtl ? 'right' : 'left'; out.forEach(function (o, i) { g.fillText(o, rtl ? 551 : 44, y + 19 + i * 18); }); g.direction = 'ltr'; g.textAlign = 'left'; y += 38 + out.length * 18; L.shift();
    }
    return c.toDataURL('image/png');
  }
  function after() {   // two people: the other book is still to do
    if (!two()) return; var o = who === 'A' ? 'B' : 'A'; got[who] = 1; if (got[o]) return; $('thenT').textContent = 'Now it is the turn of ' + $('n' + o).textContent + '. Each of you has a book of your own.'; $('then2').textContent = 'Open the book of ' + $('n' + o).textContent; $('then').hidden = false; $('then2').focus();
  }
  $('then1').onclick = function () { $('then').hidden = true; }; $('then2').onclick = function () { $('then').hidden = true; $(who === 'A' ? 'wB' : 'wA').click(); };
  function file() { var n = (B[who].v[nameId()] || 'Partner ' + who).replace(/[\\/:*?"<>|]/g, ' ').trim(); return 'My PD book - ' + n + '.pdf'; }
  $('dl').onclick = function () {
    var b = $('dl'), s = b.querySelector('span'), o = s.textContent; b.disabled = true; s.textContent = 'Making the PDF…';
    make().then(function (u) { var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([u], { type: 'application/pdf' })); a.download = file(); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 60000); $('saved').textContent = '✓ Downloaded'; after(); }, function (e) { $('saved').textContent = 'The PDF did not work. Check the internet and tap again.'; }).then(function () { b.disabled = false; s.textContent = o; });
  };
  fetch('my-book-taps.json').then(function (r) { return r.json(); }).then(function (j) { MANY = j.many; j.taps.forEach(function (x) { x[3] = new RegExp(x[0]); }); TAPS = j.taps; if (doc) show(); }).catch(function () { });
  var fb = $('fBook'); if (fb.contentDocument && fb.contentDocument.readyState === 'complete' && fb.contentDocument.querySelector('section.page')) setUp(); else fb.addEventListener('load', setUp, { once: true });
  // Help and Feedback in the bar are those of the book. A page of the site, in Site or Pair page, shows its own: it looks for an outer page with these names
  var hf = setInterval(function () { if (!$('sfbBtn') || !$('awHelpBtn')) return; clearInterval(hf); setTimeout(function () { delete window.AwsajHelp; delete window.AwsajSiteFb; }, 300); }, 200);
  window.MyBook = { make: make, fields: F, go: go, view: view };
})();
