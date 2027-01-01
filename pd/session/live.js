/* The presenter's Live page: see live.html. The questions and their words are read from book/book.html, so they are always those of the book. */
(function () {
  'use strict';
  var $ = function (i) { return document.getElementById(i); }, L = window.AwsajPdLive, KEY = 'awsaj_pd_live', q = new URLSearchParams(location.search), sample = q.has('sample'), S = null, acts = [], books = [], view = 'T', act = 0, ok = null, miss = 0, TAPS = [];
  var TEAMS = ['PK4', 'K', '1', '2', '3', '4', '5'], COL = ['#F2C49B', '#F6C96A', '#E8685A', '#9BB88A', '#7A9BC4', '#C291B8', '#8E7FBF'];
  // the pages of the book, their number and a short name; the last one is the team activity of the slides that it lights
  var IDS = [['today', 'Open'], ['a1', 'Pathways'], ['a1b', 'Paces'], ['a2', 'Groups'], ['a4', 'Player'], ['a3', 'Assess'], ['a3b', 'Check'], ['s2', 'Recall'], ['a4b', 'Tool hunt'], ['a4t', 'Show me'], ['a4s', 'Support'], ['a4c', 'Teach'], ['a5', 'Options'], ['a6', 'Fluency'], ['a7', 'Help'], ['a8', 'Ready'], ['exit', 'Exit']];
  var DECK = { 0: ['today'], 1: ['a1', 'a1b'], 2: ['a2'], 3: ['a3', 'a3b'], 4: ['a4c'], 5: ['a5'], 6: ['a6'], 7: ['a7'] };
  var esc = function (t) { var d = document.createElement('i'); d.textContent = t == null ? '' : t; return d.innerHTML.replace(/"/g, '&quot;'); }, txt = function (e) { return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; };
  var get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, put = function (k, v) { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch (e) { } };
  try { S = JSON.parse(get(KEY)); } catch (e) { } var at = +get(KEY + '_green') || 80;
  var h = /^#(\d{6})\.([a-f0-9]{48})$/.exec(location.hash); if (h) { S = { room: h[1], key: h[2] }; keep(); history.replaceState(null, '', location.pathname); }
  function keep() { put(KEY, S ? JSON.stringify(S) : null); }

  // ---------- the questions and the steps, from the book
  function step(e) {
    var r = e.closest('tr'), x = r ? r.querySelector('td:not(:has(.m)):not([data-w])') : e.closest('li,.done') || e.parentNode, c = x.cloneNode(true); [].forEach.call(c.querySelectorAll('.m,i'), function (y) { y.remove(); }); return txt(c).replace(/ (Example a|A)nswers: page.*$/, '');
  }
  function read(html) {
    var d = new DOMParser().parseFromString(html, 'text/html');
    IDS.forEach(function (a) {
      var s = d.getElementById(a[0]); if (!s) return; var A = { id: a[0], no: L.no[a[0]], s: a[1], t: txt(s.querySelector('h1,h2')).replace(/^\d\w?\s?(?=[A-Z])/, ''), qs: [], ticks: [], all: [], ready: '' };
      [].forEach.call(s.querySelectorAll('[data-w],[data-pick],[data-tick]'), function (e) {
        var k = e.dataset.w || e.dataset.pick || e.dataset.tick; if (L.secret(k)) return; A.all.push(k); if (k === a[0] + '-ready') A.ready = k; if (e.dataset.tick) { A.ticks.push([k, step(e)]); return; } if (/order-/.test(k) || /^a6-answer/.test(k)) return;
        A.qs.push({ id: k, l: AwsajBookWords(e, s), o: e.dataset.pick ? [].map.call(e.querySelectorAll('[data-o]'), function (o) { return [o.dataset.o, [].map.call(o.childNodes, txt).join(' ').trim()]; }) : null });
      }); acts.push(A);
    });
  }
  // a person is done with a page: the "We are ready when" box; on the exit ticket, which has none, most of its places
  function done(b, A) { if (A.ready) return !!b.v[A.ready]; return A.all.filter(function (k) { return b.v[k]; }).length >= Math.max(3, A.all.length * .6); }
  function count(T, A) { return T.filter(function (b) { return done(b, A); }).length; }
  function green(n, of) { return of > 0 && 100 * n / of >= at; }
  function team(t) { return books.filter(function (b) { return b.team === t; }); }
  function people(n) { return n + (n === 1 ? ' person' : ' people'); }

  // ---------- the two views: the teams, and what the whole group answered. Never one person
  function cell(n, of, all) { if (!of) return '<td></td>'; return green(n, of) ? '<td class="d">✓' + (all ? '<small>' + Math.round(100 * n / of) + '%</small>' : '') + '</td>' : '<td>' + (n ? '<i style="height:' + 100 * n / of + '%"></i>' : '') + '<span>' + (!n ? '' : all ? Math.round(100 * n / of) + '%' : n + ' of ' + of) + '</span></td>'; }
  function teams() {
    var two = acts.findIndex(function (A) { return A.id === 's2'; });
    return '<table><colgroup><col style="width:150px"></colgroup><thead><tr><td style="border:0;background:none;height:0"></td><th class="s" colspan="' + two + '">Session 1</th><th class="s" colspan="' + (acts.length - two) + '">Session 2</th></tr><tr><th></th>' + acts.map(function (A, i) { return '<th><button type="button" data-a="' + i + '" title="' + esc(A.t) + ': see the answers"><b>' + A.no + '</b>' + A.s + '</button></th>'; }).join('') + '</tr></thead><tbody><tr class="all"><th>Everyone<small>' + books.length + '</small></th>' + acts.map(function (A) { return cell(count(books, A), books.length, true); }).join('') + '</tr>' +
      TEAMS.map(function (t, i) { var T = team(t); return '<tr' + (T.length ? '' : ' class="none"') + '><th style="background:' + COL[i] + '">' + t + '<small>' + (T.length || '') + '</small></th>' + acts.map(function (A) { return cell(count(T, A), T.length); }).join('') + '</tr>'; }).join('') + '</tbody></table><p class="key"><span><i class="g"></i>' + at + '% or more are done</span><span><i></i>Still working</span><span>Tap an activity to see the answers.</span></p>';
  }
  // fewer than 5 answers could show who wrote them. Comments stay closed until the presenter opens them, and a tap takes one away
  var FEW = 5, shown = {}, hid = []; try { hid = JSON.parse(get(KEY + '_hide')) || []; } catch (e) { }
  function known(id, x) { return TAPS.some(function (t) { return t[1].test(id) && t[0].indexOf(x) >= 0; }); }
  function tally(Q) {   // tapped answers are counted; typed ones are comments, once each, from A to Z, so that nobody can tell who wrote them
    var c = {}, say = [], n = 0; books.forEach(function (b) { var v = b.v[Q.id]; if (!v) return; n++; if (!Q.o && !String(v).split(/;\s*/).every(function (x) { return known(Q.id, x); })) { if (say.indexOf(String(v)) < 0) say.push(String(v)); return; } String(v).split(Q.o ? ',' : /;\s*/).filter(Boolean).forEach(function (x) { c['=' + x] = (c['=' + x] || 0) + 1; }); });
    var O = Q.o || Object.keys(c).map(function (k) { return [k.slice(1), k.slice(1)]; }).sort(function (x, y) { return c['=' + y[0]] - c['=' + x[0]]; }); return { n: n, bars: O.map(function (o) { return [o[1], c['=' + o[0]] || 0]; }), say: say.sort(function (a, b) { return a.localeCompare(b); }).filter(function (x) { return hid.indexOf(Q.id + '=' + x) < 0; }) };
  }
  function bar(l, n) { return '<div class="bar"><span>' + esc(l) + '</span><u><i style="width:' + (books.length ? 100 * n / books.length : 0) + '%"></i></u><b>' + n + '</b></div>'; }
  function answers() {
    var A = acts[act], n = count(books, A), g = green(n, books.length), H = '<div class="acts">' + acts.map(function (a, i) { return '<button type="button" data-a="' + i + '" title="' + esc(a.s) + '" class="' + (green(count(books, a), books.length) ? 'g' : '') + '" aria-pressed="' + (i === act) + '">' + a.no + '</button>'; }).join('') + '</div><h2>' + esc(A.t) + '<span class="' + (g ? 'g' : '') + '">' + (g ? '✓ ' : '') + n + ' of ' + books.length + ' done</span></h2><div class="qs">';
    A.qs.forEach(function (Q) { var R = tally(Q); if (!R.n) return; if (R.n < FEW) { H += '<section class="q few"><h3>' + esc(Q.l) + '</h3>' + R.n + (R.n === 1 ? ' answer' : ' answers') + ' so far. They show from ' + FEW + '.</section>'; return; } H += '<section class="q"><h3><small>' + people(R.n) + '</small>' + esc(Q.l) + '</h3>' + R.bars.slice(0, 12).map(function (b) { return bar(b[0], b[1]); }).join('') + (!R.say.length ? '' : shown[Q.id] ? '<div class="say">' + R.say.map(function (x) { return '<button type="button" data-h="' + esc(Q.id + '=' + x) + '" title="Tap to take it away">' + esc(x) + '</button>'; }).join('') + '</div><button type="button" class="cm" data-s="' + Q.id + '">Close comments</button>' : '<button type="button" class="cm" data-s="' + Q.id + '">Show comments (' + R.say.length + ')</button>') + '</section>'; });
    if (A.ticks.length > 1) H += '<section class="q st"><h3>Ticked</h3>' + A.ticks.map(function (t) { return bar(t[1], books.filter(function (b) { return b.v[t[0]]; }).length); }).join('') + '</section>';
    return H + '</div>';
  }
  function lights() {   // the slides light the teams that are done (deck/deck.js reads this)
    if (sample) return; var o = {}; for (var a in DECK) o[a] = TEAMS.filter(function (t) { var T = team(t); return T.length && DECK[a].every(function (id) { var A = acts.filter(function (x) { return x.id === id; })[0]; return A && green(count(T, A), T.length); }); }); o.all = Object.keys(DECK).filter(function (a) { return DECK[a].every(function (id) { var A = acts.filter(function (x) { return x.id === id; })[0]; return A && green(count(books, A), books.length); }); }); o = S ? JSON.stringify(o) : null; if (get(KEY + '_done') !== o) put(KEY + '_done', o);
  }
  function draw() {
    var on = S || sample; $('tT').setAttribute('aria-pressed', view === 'T'); $('tA').setAttribute('aria-pressed', view === 'A'); $('at').textContent = 'Green at ' + at + '%'; $('at').hidden = $('more').hidden = document.querySelector('.seg').hidden = !on;
    $('code').innerHTML = !on ? '' : sample ? 'Made-up answers, to practice' : ok === false ? '<span class="bad">Not connected. Go on with the slides: the books still save.</span>' : 'Live code <b>' + esc(S.room) + '</b>';
    if (!on) $('m').innerHTML = '<div class="big"><h1>See how the group is doing, live</h1><p>Tap Start. Teachers type the 6-number code in their PD book. You see each team and the whole group, and what they answered. No names.</p>' + (L.here ? '<button type="button" id="go">Start live</button>' : '<p><b>Open this from awsajmath.cultivatingthedigital.org. The live part works only there.</b></p>') + '<button type="button" id="sm" style="background:#fff">Practice with made-up answers</button><p style="font-size:17px">Everything is deleted after 7 days. The slides and the books also work without it.</p><p id="er" role="alert"></p></div>';
    else { var y = scrollY; $('m').innerHTML = !books.length ? '<div class="big"><h1>' + (S ? S.room : '') + '</h1><p>No books yet. Teachers open <b>Ma3loomat</b>, Elementary, Elementary Math, tap <b>My PD book</b> and type this code.</p></div>' : view === 'T' ? teams() : answers(); scrollTo(0, y); }
    lights();
  }
  function poll() { if (!S || sample || document.hidden) return; L.all(S.room, S.key).then(function (r) { ok = true; miss = 0; var n = JSON.stringify(r.books); if (n !== poll.last) { poll.last = n; books = r.books; draw(); } else if (poll.bad) draw(); poll.bad = false; }, function (e) { if (e === 403) { S = null; keep(); books = []; draw(); return; } if (++miss > 1 && ok !== false) { ok = false; poll.bad = true; draw(); } }); }
  // the activity that the presenter started on the slides is the one that Answers opens
  addEventListener('storage', function (e) { if (e.key !== 'awsaj_pd_live_at') return; var p = String(e.newValue || '').split(' ')[1], i = acts.findIndex(function (A) { return A.id === p; }); if (i >= 0) { act = i; draw(); } });
  function csv() {
    var R = [['Activity', 'Question', 'Answer', 'People']], c = function (x) { x = String(x); if (/^[=+\-@]/.test(x)) x = "'" + x; return '"' + x.replace(/"/g, '""') + '"'; };
    acts.forEach(function (A) { var N = A.no + ' ' + A.t; R.push([N, 'Done', 'Everyone', count(books, A) + ' of ' + books.length]); TEAMS.forEach(function (t) { var T = team(t); if (T.length) R.push([N, 'Done', 'Team ' + t, count(T, A) + ' of ' + T.length]); }); A.ticks.forEach(function (t) { R.push([N, 'Ticked', t[1], books.filter(function (b) { return b.v[t[0]]; }).length]); }); A.qs.forEach(function (Q) { var r = tally(Q); if (r.n && r.n < FEW) { R.push([N, Q.l, 'Too few answers to show', r.n]); return; } r.bars.forEach(function (b) { if (b[1]) R.push([N, Q.l, b[0], b[1]]); }); r.say.forEach(function (x) { R.push([N, Q.l, x, '']); }); }); });
    var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + R.map(function (r) { return r.map(c).join(','); }).join('\r\n')], { type: 'text/csv' })); a.download = 'PD summary.csv'; a.click(); $('ms').textContent = 'Saved.';
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) { if (!e.target.closest('#menu')) $('menu').hidden = true; return; }
    if (b.id === 'tT' || b.id === 'tA') { view = b.id[1]; draw(); } else if (b.dataset.a) { act = +b.dataset.a; view = 'A'; draw(); } else if (b.dataset.s) { shown[b.dataset.s] = !shown[b.dataset.s]; draw(); } else if (b.dataset.h) { hid.push(b.dataset.h); put(KEY + '_hide', JSON.stringify(hid)); draw(); } else if (b.id === 'at') { at = at >= 100 ? 50 : at + 10; put(KEY + '_green', at); draw(); } else if (b.id === 'more') { $('menu').hidden = !$('menu').hidden; $('ms').textContent = ''; $('en').textContent = 'End and delete everything'; }
    else if (b.id === 'go') { b.disabled = true; L.open().then(function (r) { S = r; keep(); draw(); poll(); }, function () { b.disabled = false; $('er').textContent = 'The live part does not answer now. Go on without it: the slides and the books work.'; }); }
    else if (b.id === 'sm') { location.search = '?sample'; }
    else if (b.id === 'cp') { var u = location.origin + location.pathname + '#' + (S ? S.room + '.' + S.key : ''); navigator.clipboard.writeText(u).then(function () { $('ms').textContent = 'Copied. Keep this link to yourself: it can end the live part.'; }, function () { $('ms').textContent = u; }); }
    else if (b.id === 'sv') csv();
    else if (b.id === 'en') { if (sample) { location.search = ''; return; } if (b.textContent.indexOf('Sure') < 0) { b.textContent = 'Sure? Tap again to delete'; return; } L.end(S.room, S.key).then(function () { S = null; keep(); put(KEY + '_hide', null); hid = []; books = []; $('menu').hidden = true; draw(); }, function () { $('ms').textContent = 'That did not work. Try again.'; }); }
  });
  // ---------- made-up answers: 18 people in 7 teams
  function pretend() {
    var T = 'PK4 PK4 K K 1 1 1 2 2 3 3 3 4 4 4 5 5 5'.split(' '), W = { 'a1-because': ['Finishes fast, needs more challenge', 'Finishes fast, needs more challenge', 'Ready for harder problems'], 'a1-because-2': ['English is the need, not the math', 'English is the need, not the math', 'Pictures help a lot'], 'a1-because-3': ['Cannot access the lessons, even with help', 'More than 2 years behind'], 'a1-because-4': ['Can access the lessons, with help', 'Keeps up when I read the problem out loud', 'Can access the lessons, with help'] }, P = { 'a1-a-amal-grade-4': [0], 'a1-b-yousef-grade-3': [0, 0, 0, 1], 'a1-c-noor-grade-5': [1], 'a1-d-hamad-grade-5': [0, 0, 1] };
    books = T.map(function (t, i) { var v = {}, far = [4, 5, 5, 6, 4, 5, 3, 5, 5, 3, 4, 4, 6, 6, 5, 4, 3, 5][i]; acts.forEach(function (A, j) { if (j > far) return; A.all.forEach(function (k, m) { if (j === far && m > 2) return; var Q = A.qs.filter(function (x) { return x.id === k; })[0]; if (!Q) v[k] = 1; else if (Q.o) { var z = P[k] || [0, 1, 0, 2]; v[k] = Q.o[Math.min(z[i % z.length], Q.o.length - 1)][0]; } else if (W[k]) v[k] = W[k][i % W[k].length]; }); if (j === far) delete v[A.ready]; }); return { team: t, v: v }; });
  }
  Promise.all([fetch('book/book.html').then(function (r) { return r.text(); }), fetch('my-book-taps.json').then(function (r) { return r.json(); }).catch(function () { return { taps: [] }; })]).then(function (r) {
    TAPS = r[1].taps.map(function (x) { return [x[1], new RegExp(x[0])]; }); read(r[0]); if (sample) pretend(); if (q.get('view') === 'A') view = 'A'; act = Math.max(0, acts.findIndex(function (A) { return A.id === (q.get('act') || 'a1'); })); draw(); poll(); setInterval(poll, 3000);
  });
  window.LivePage = { acts: acts };
})();
