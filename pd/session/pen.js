/* The PD pen (Ana, 31 Dec: write on the slides, the PD book and the site). Used by pd-mode.html, which owns the bar and the frames.
   A mark belongs to what it was drawn on: a slide, a page of the PD book, or a page of the site. Marks on slides and book pages are
   kept in this browser (localStorage awsaj_pd_ink); marks on the site stay until the page is loaded again. Nothing is sent anywhere.
   A lesson has pens of its own, so there the PD pen steps aside. A page from another site (Google) cannot be written on.
   AwsajPen(opts) -> { tool(name), color(hex), undo(), clear(all), refresh(), can() }; opts.where() -> { view, win, id, n }. */
window.AwsajPen = function (opts) {
  'use strict';
  var KEY = 'awsaj_pd_ink', NS = 'http://www.w3.org/2000/svg', tool = 'point', color = '#D92D20', site = {}, kept = {};
  try { kept = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(kept)); } catch (e) { } }
  // the places that can be written on now: [{ host, key, store, w, h }]
  function spots() {
    var a = opts.where(), d; try { d = a.win.document; if (!d.body) return []; } catch (e) { return []; }
    if (a.view === 'deck') { var D = d.getElementById('deck'); return D ? [{ host: D, key: a.id + ':' + a.n, store: kept, w: 1600, h: 828 }] : []; }
    if (a.view === 'book') return [].map.call(d.querySelectorAll('.pg'), function (p) { return { host: p, key: 'book:' + p.dataset.n, store: kept, w: 1000, h: 1414 }; });
    if (a.view !== 'site' || a.win.AwsajPlayer) return [];
    var r = ''; try { r = localStorage.getItem('awsaj_route') || ''; } catch (e) { }
    var h = d.querySelector('h1'), L = a.win.location;
    return [{ host: d.body, key: L.pathname + L.search + L.hash + '|' + r + '|' + (h ? h.textContent : ''), store: site, page: true }];
  }
  function dOf(s) { var p = s.p, o = 'M' + p[0] + ' ' + p[1], i; if (p.length < 4) return o + 'l.1 0'; for (i = 2; i < p.length; i += 2) o += 'L' + p[i] + ' ' + p[i + 1]; return o; }
  function line(svg, s) {
    var e = svg.ownerDocument.createElementNS(NS, 'path'); e.setAttribute('d', dOf(s)); e.setAttribute('fill', 'none'); e.setAttribute('stroke', s.c);
    e.setAttribute('stroke-width', s.w); e.setAttribute('stroke-linecap', 'round'); e.setAttribute('stroke-linejoin', 'round'); if (s.h) e.setAttribute('opacity', '.4');
    svg.appendChild(e); return e;
  }
  function layer(q) {
    var d = q.host.ownerDocument, s = q.host.querySelector(':scope > svg.pdink');
    if (!s) {
      s = d.createElementNS(NS, 'svg'); s.setAttribute('class', 'pdink'); s.setAttribute('aria-hidden', 'true'); s.setAttribute('preserveAspectRatio', 'none');
      s.style.cssText = 'position:absolute;left:0;top:0;overflow:visible;touch-action:none;' + (q.page ? 'z-index:2147482000;' : 'width:100%;z-index:5;');
      if (!d.getElementById('pdinkCss')) { var c = d.createElement('style'); c.id = 'pdinkCss'; c.textContent = '@media print{.pdink{display:none!important}}'; d.head.appendChild(c); }
      q.host.appendChild(s); bind(s);
    }
    if (q.page) {                                    // the whole page, so a mark scrolls with it
      // sizes are what is seen on the screen: the home page is zoomed to 90%, so its own px are smaller than the screen's
      var v = d.defaultView, E = d.documentElement, w = E.clientWidth, h = Math.ceil(Math.max(E.clientHeight, d.body.getBoundingClientRect().bottom + v.scrollY)), r;
      if (s._w !== w || s._h !== h) { s.style.width = '1000px'; s.style.left = s.style.top = '0'; r = s.getBoundingClientRect(); var z = r.width / 1000 || 1;
        s.style.width = w / z + 'px'; s.style.height = h / z + 'px'; s.style.left = -(r.left + v.scrollX) / z + 'px'; s.style.top = -(r.top + v.scrollY) / z + 'px'; s._w = w; s._h = h; }
      q.w = w; q.h = h;
    } else s.style.height = q.host.id === 'deck' ? q.h + 'px' : '100%';
    s.setAttribute('viewBox', '0 0 ' + q.w + ' ' + q.h); s.style.pointerEvents = tool === 'point' ? 'none' : 'auto'; s.style.cursor = tool === 'point' ? '' : 'crosshair';
    if (s._k !== q.key || s._n !== (q.store[q.key] || []).length) { s.textContent = ''; (q.store[q.key] || []).forEach(function (x) { line(s, x); }); s._k = q.key; s._n = (q.store[q.key] || []).length; }
    s._q = q; return s;
  }
  var last = null;                                   // the last place written on: Undo and Clear work there
  function bind(s) {
    var on = null, el, p, id;
    function at(e) { var r = s.getBoundingClientRect(), q = s._q; return [Math.round((e.clientX - r.left) / r.width * q.w), Math.round((e.clientY - r.top) / r.height * q.h)]; }
    // without this a tap right after a quick stroke is taken as the end of a swipe and does nothing (touch boards)
    s.addEventListener('touchstart', function (e) { if (tool !== 'point') e.preventDefault(); }, { passive: false });
    s.addEventListener('pointerdown', function (e) {
      if (tool === 'point' || e.button || on) return; e.preventDefault(); id = e.pointerId;   // one finger writes: a second finger or a palm is left out
      try { s.setPointerCapture(e.pointerId); } catch (x) { }
      var hi = tool === 'high', base = s._q.w === 1000 ? 4 : s._q.page ? 4 : 7; p = at(e);
      on = { c: hi ? '#FFD400' : color, w: hi ? base * 5 : base, p: p.slice() }; if (hi) on.h = 1; el = line(s, on);
    });
    s.addEventListener('pointermove', function (e) {
      if (!on || e.pointerId !== id) return; (e.getCoalescedEvents && e.getCoalescedEvents().length ? e.getCoalescedEvents() : [e]).forEach(function (v) { var n = at(v); if (Math.abs(n[0] - p[0]) + Math.abs(n[1] - p[1]) > 2) { on.p.push(n[0], n[1]); p = n; } });
      el.setAttribute('d', dOf(on));
    });
    function end(e) { if (!on || e.pointerId !== id) return; var q = s._q; (q.store[q.key] = q.store[q.key] || []).push(on); s._n = q.store[q.key].length; on = null; last = q; if (q.store === kept) save(); }
    s.addEventListener('pointerup', end); s.addEventListener('pointercancel', end);
  }
  function refresh() { spots().forEach(layer); }
  // the place to undo or clear: the one written on last when it is still showing, else the page of the book in view
  function here() {
    var S = spots(); if (!S.length) return null; var m = last && S.filter(function (q) { return q.key === last.key; })[0]; if (S.length === 1) return S[0];
    var v = S.filter(function (q) { var r = q.host.getBoundingClientRect(), mid = q.host.ownerDocument.defaultView.innerHeight / 2; return r.top <= mid && r.bottom >= mid; })[0]; 
    var seen = m && m.host.getBoundingClientRect(); return seen && seen.bottom > 0 && seen.top < m.host.ownerDocument.defaultView.innerHeight ? m : v || S[0];
  }
  return {
    tool: function (t) { if (t) { tool = t; refresh(); } return tool; }, color: function (c) { color = c; }, refresh: refresh,
    can: function () { return spots().length > 0; },
    undo: function () { var q = here(); if (!q || !(q.store[q.key] || []).length) return; q.store[q.key].pop(); if (q.store === kept) save(); refresh(); },
    clear: function (all) { if (all) { kept = {}; site = {}; save(); } else { var q = here(); if (!q) return; delete q.store[q.key]; if (q.store === kept) save(); } refresh(); }
  };
};
