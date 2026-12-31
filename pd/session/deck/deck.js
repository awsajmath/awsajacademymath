/* The PD deck, Session 1 and Session 2: one slide at a time, scaled to fit. Taps on a slide never move it (the slides have buttons);
   arrows, Page Up / Page Down, Home / End or the bar move. T timer, N presenter notes. Stamps stay on this computer. */
(function () {
  'use strict';
  var $ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); }, D = window.PD_DATA;
  var deck = document.getElementById('deck'), S = $('.slide'), N = S.length, cur = 0, KEY = 'awsaj_pd_stamps';
  var TEAMS = D.grades.map(function (g) { return g.k; }).concat('Int'), nm = function (k) { return k === 'Int' ? 'Intervention' : k; };
  var esc = function (t) { var d = document.createElement('i'); d.textContent = t; return d.innerHTML; };
  function fit() { var k = Math.min(innerWidth / 1600, innerHeight / 900); deck.style.transform = 'translate(' + Math.round((innerWidth - 1600 * k) / 2) + 'px,' + Math.round((innerHeight - 900 * k) / 2) + 'px) scale(' + k + ')'; }
  function pd() { try { return window.top !== window && window.top.AwsajPD || null; } catch (e) { return null; } }
  function go(i) {
    i = Math.max(0, Math.min(N - 1, i)); S[cur].classList.remove('on'); cur = i; S[i].classList.add('on');
    var dd = $('#dots .dot'), at = dd.findIndex(function (b) { return b.dataset.go === S[i].dataset.p; }); dd.forEach(function (b, k) { b.className = 'dot' + (k === at ? ' on' : k < at ? ' past' : ''); });
    $('#dots .sl').forEach(function (b) { b.classList.toggle('on', b.dataset.ses === S[i].dataset.s); });
    document.getElementById('num').textContent = (i + 1) + ' / ' + N; draw();
    try { history.replaceState(null, '', '#' + (i + 1)); } catch (e) { } var P = pd(); if (P && P.deckAt) P.deckAt(i + 1);
  }
  // timer: counts down, two soft notes at the end
  var ac; function ding() { try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); [660, 880].forEach(function (f, i) { var o = ac.createOscillator(), g = ac.createGain(), t = ac.currentTime + i * .22; o.frequency.value = f; g.gain.setValueAtTime(.18, t); g.gain.exponentialRampToValueAtTime(.001, t + .5); o.connect(g); g.connect(ac.destination); o.start(t); o.stop(t + .5); }); } catch (e) { } }
  function fmt(t) { return Math.floor(t / 60) + ':' + ('0' + t % 60).slice(-2); }
  function chip(b) {
    var s = +b.dataset.secs; if (b._t) { clearInterval(b._t); b._t = 0; b.className = 'chip'; b.textContent = 'Timer'; return; }
    var end = Date.now() + s * 1000; b.className = 'chip run';
    b._t = setInterval(function () { var l = Math.max(0, Math.round((end - Date.now()) / 1000)); b.textContent = fmt(l); if (!l) { clearInterval(b._t); b._t = -1; b.className = 'chip done'; ding(); } }, 250);
  }
  // stamps: {"4": ["K", "3"]}
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function flip(a, k) { var o = load(), l = o[a] || []; o[a] = l.indexOf(k) < 0 ? l.concat(k) : l.filter(function (x) { return x !== k; }); try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { } draw(); }
  // what the live view counted (pd/session/live.js): {"4": ["K"], all: ["4"]}. A team that is done there lights here too, beside the taps of the presenter, and the dot of an activity turns green when the whole group is there
  function done() { var o = load(), l = {}; try { if (localStorage.getItem('awsaj_pd_live')) l = JSON.parse(localStorage.getItem('awsaj_pd_live_done')) || {}; } catch (e) { } for (var a in l) o[a] = (o[a] || []).concat(l[a]); return o; }
  function draw() {
    var o = done(); $('#dots .dot').forEach(function (b) { b.classList.toggle('ok', (o.all || []).indexOf(b.dataset.go) >= 0); });
    $('.team').forEach(function (t) { $('button', t).forEach(function (b) { var on = (o[t.dataset.act] || []).indexOf(b.dataset.k) >= 0; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); b.style.background = on ? D.col[b.dataset.k] : ''; }); });
    $('.board').forEach(function (B) {
      var A = B.dataset.acts.split(',');
      B.innerHTML = '<table><tr><th></th>' + A.map(function (a) { return '<th>' + a + '. ' + esc(D.acts[a]) + '</th>'; }).join('') + '</tr>' + TEAMS.map(function (k) {
        return '<tr><th style="background:' + D.col[k] + '">' + nm(k) + '</th>' + A.map(function (a) { var on = (o[a] || []).indexOf(k) >= 0; return '<td data-a="' + a + '" data-k="' + k + '" class="' + (on ? 'on' : '') + '">' + (on ? '✓' : '') + '</td>'; }).join('') + '</tr>'; }).join('') + '</table>';
    });
  }
  $('.team').forEach(function (t) { TEAMS.forEach(function (k) { var b = document.createElement('button'); b.type = 'button'; b.dataset.k = k; b.textContent = nm(k); t.appendChild(b); }); });
  // the grade pickers
  function link(u, l, c) { return '<a class="' + (c || '') + '" href="../../../' + u + '" data-site="' + u + '" target="_blank" rel="noopener">' + l + '</a>'; }
  $('.pick').forEach(function (p) {
    p.innerHTML = '<div class="tiles">' + D.grades.map(function (g, i) { return '<button type="button" data-g="' + i + '" style="background:' + D.col[g.k] + '" aria-pressed="false">' + g.k + '</button>'; }).join('') + '</div><div class="res"><p class="em">Tap a grade.</p></div>';
    p.addEventListener('click', function (e) {
      var b = e.target.closest('[data-g]'); if (!b) return; var g = D.grades[b.dataset.g]; $('[data-g]', p).forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      p.querySelector('.res').innerHTML = p.dataset.pick === 'tests' ? g.tests.map(function (t) { return '<div class="row"><small>' + esc(g.name) + '</small><span>' + esc(t.t) + ', Form A</span>' + link(t.paper, 'Paper') + link(t.key, 'Key', 'key') + '</div>'; }).join('') + '<p class="gv">' + esc(g.gv) + '</p>'
        : g.less.map(function (l) { return '<div class="row"><small>' + l.p + '</small><span>' + esc(l.t) + '</span><em>' + l.d + '</em>' + link(l.u, 'Open') + '</div>'; }).join('');
    });
  });
  document.addEventListener('click', function (e) {
    var t = e.target, q = function (s) { return t.closest(s); }, b, a;
    if ((a = q('a[data-site]'))) { var P = pd(); if (P && P.site && !/\.pdf$/.test(a.dataset.site)) { e.preventDefault(); P.site(a.dataset.site); } return; }
    if ((b = q('.chip'))) return chip(b);
    if ((b = q('.ch button'))) { var c = b.closest('[data-a]'), ok = b.dataset.i === c.dataset.a; b.className = ok ? 'yes' : 'no'; if (ok) c.classList.add('won'); return; }
    if ((b = q('.ord button'))) {   // tap the steps in order: a right one gets its number; when all are in, they stand in order
      var O = b.parentNode, at = $('.yes', O).length + 1; if (b.classList.contains('yes')) return; $('.no', O).forEach(function (x) { x.classList.remove('no'); });
      if (+b.dataset.n !== at) return b.classList.add('no'); b.classList.add('yes'); $('i', b)[0].textContent = at;
      if (at === $('button', O).length) $('button', O).sort(function (x, y) { return x.dataset.n - y.dataset.n; }).forEach(function (x) { O.appendChild(x); }); return;
    }
    if ((b = q('.team button'))) return flip(b.closest('.team').dataset.act, b.dataset.k);
    if ((b = q('.board td'))) return flip(b.dataset.a, b.dataset.k);
    if ((b = q('.ht'))) { var m = b.closest('.map'), i = +b.dataset.h - 1; b.classList.toggle('on'); [$('.ring', m)[i], $('.mk', m)[i]].forEach(function (x) { x.classList.toggle('show', b.classList.contains('on')); }); return; }
    if (q('#next')) return go(cur + 1); if (q('#back')) return go(cur - 1); if (q('#nb')) return deck.classList.toggle('shownotes');
    if ((b = q('[data-ses]'))) return go(S.findIndex(function (s) { return s.dataset.s === b.dataset.ses; }));
    if ((b = q('[data-go]'))) go(S.findIndex(function (s) { return s.dataset.p === b.dataset.go; }));
  });
  document.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return; var k = e.key, c;
    if (k === 'ArrowRight' || k === 'PageDown') go(cur + 1); else if (k === 'ArrowLeft' || k === 'PageUp') go(cur - 1); else if (k === 'Home') go(0); else if (k === 'End') go(N - 1);
    else if (k === 't' || k === 'T') { if ((c = S[cur].querySelector('.chip'))) chip(c); } else if (k === 'n' || k === 'N') deck.classList.toggle('shownotes'); else return;
    e.preventDefault();
  });
  addEventListener('resize', fit); addEventListener('hashchange', function () { var n = parseInt(location.hash.slice(1), 10); if (n && n - 1 !== cur) go(n - 1); });
  // the live code (pd/session/live.html), on the slide where people open their books, once the presenter has started it on this computer
  function live() { var r = ''; try { r = (JSON.parse(localStorage.getItem('awsaj_pd_live')) || {}).room || ''; } catch (e) { } [].forEach.call(document.querySelectorAll('[data-live]'), function (e) { e.hidden = !r; e.textContent = 'Type the live code: ' + r; }); }
  live(); addEventListener('storage', function () { live(); draw(); }); addEventListener('focus', live);
  window.AwsajDeck = { go: go, count: N }; fit(); go((parseInt(location.hash.slice(1), 10) || 1) - 1);
})();
