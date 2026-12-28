// Keep the page steady (Tim, 17 Dec: "clicking something or closing a window or a menu moves the screen down").
// 1) What you tap stays under your finger: after a tap on a button in the page (open or close a domain, a pacing tab,
//    Close the lessons, Open all units ...) the page re-draws; when that moves the tapped button, the page scrolls the
//    same amount back, so the button does not jump. A scroll the site makes on purpose (open a grade, jump to a unit)
//    or a scroll by the teacher stops this at once.
// 2) Escape closes only the pop-up that is open (More resources, Feedback, a menu ...), not the whole grade page.
//    MaSteady.popOpen() says if a pop-up was open when Escape was pressed.
(function () {
  if (window.MaSteady) return;
  // The home page lost this file's script tag for a while, so only part 2 (Escape) is on again. Part 1 (keep the tapped
  // button still) starts only with <script src="home/steady.js" data-hold>: look at it on a real screen first.
  var HOLD = !!(document.currentScript && document.currentScript.hasAttribute('data-hold')) || !!window.__maSteadyTest;
  var SKIP = '#maTop,#pvbar,[role=dialog],[role=menu],[aria-modal],#sfbM,#sfbBtn,.pwl-pop,.gl-pop';
  var TAP = 'button,[role=button],summary,[aria-expanded],a[href^="#"],label';
  var sIV = Element.prototype.scrollIntoView, sTo = window.scrollTo, sBy = window.scrollBy;
  var job = null;
  function cancel() { if (job) { cancelAnimationFrame(job.raf); job = null; } }
  // a scroll the page's own code asks for wins
  if (HOLD) {
  Element.prototype.scrollIntoView = function () { cancel(); return sIV.apply(this, arguments); };
  window.scrollTo = function () { cancel(); return sTo.apply(window, arguments); };
  window.scrollBy = function () { cancel(); return sBy.apply(window, arguments); };
  ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(function (t) { addEventListener(t, cancel, { capture: true, passive: true }); });
  }
  function pinned(el) {   // in a fixed or sticky box: it does not move with the page
    for (var a = el; a && a !== document.body; a = a.parentElement) { var p = getComputedStyle(a).position; if (p === 'fixed' || p === 'sticky') return true; }
    return false;
  }
  function sig(el) {
    var s = { tag: el.tagName, text: (el.textContent || '').trim().slice(0, 60), attrs: [] };
    for (var i = 0; i < el.attributes.length; i++) { var n = el.attributes[i].name; if (/^(data-|aria-label|class$)/.test(n) && n !== 'aria-expanded') s.attrs.push([n, el.attributes[i].value]); }
    return s;
  }
  function refind(s, top) {   // the button was drawn again: find the new one (same words, same marks), nearest to where it was
    var best = null, bd = 1e9, list = document.getElementsByTagName(s.tag);
    for (var i = 0; i < list.length; i++) {
      var e = list[i]; if ((e.textContent || '').trim().slice(0, 60) !== s.text) continue;
      var ok = s.attrs.every(function (a) { return a[0] === 'class' || e.getAttribute(a[0]) === a[1]; }); if (!ok) continue;
      var r = e.getBoundingClientRect(); if (!r.width) continue; var d = Math.abs(r.top - top); if (d < bd) { bd = d; best = e; }
    }
    return best;
  }
  function hold(el) {
    cancel();
    var r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
    var j = job = { el: el, top: r.top, s: sig(el), t0: performance.now(), raf: 0 };
    var step = function () {
      if (job !== j) return;
      if (!j.el.isConnected) j.el = refind(j.s, j.top) || j.el;
      if (j.el.isConnected) {
        var rr = j.el.getBoundingClientRect();
        if (rr.width) { var d = rr.top - j.top; if (Math.abs(d) > 1) sBy.call(window, 0, d); }
      }
      if (performance.now() - j.t0 < 900) j.raf = requestAnimationFrame(step); else job = null;
    };
    j.raf = requestAnimationFrame(step);
  }
  if (HOLD) document.addEventListener('click', function (e) {
    if (!e.isTrusted && !window.__maSteadyTest) return;
    var el = e.target && e.target.closest && e.target.closest(TAP);
    if (!el || el.closest(SKIP) || pinned(el)) return;
    hold(el);
  }, true);

  // Escape: was a pop-up open when it was pressed? (looked at before any pop-up closes itself)
  var popAtEsc = false;
  function popOpen() {
    // pop-ups, panels and menus only (an open domain or unit is not a pop-up: Escape still takes you back from the grade page)
    var q = document.querySelectorAll('[role=dialog],[role=menu],[aria-modal=true],[data-glance-popup],[data-respanel],[data-ccmodal],[data-more-res][aria-expanded=true],[aria-haspopup][aria-expanded=true],.sp-pop,#sfbM.open');
    for (var i = 0; i < q.length; i++) if (q[i].getClientRects().length) return true;
    return false;
  }
  addEventListener('keydown', function (e) { if (e.key === 'Escape') popAtEsc = popOpen(); }, true);
  window.MaSteady = { cancel: cancel, popOpen: popOpen, escClosedPop: function () { return popAtEsc; } };
})();
