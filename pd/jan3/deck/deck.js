/* January 3 PD deck: one slide at a time, scaled to fit the window (16:9, 1600 x 900).
   Next: Right, Down, Space, Page Down, Enter, or a click. Back: Left, Up, Page Up, Backspace. Home / End: first / last.
   T starts (or resets) the timer chip on an activity slide; a tap on the chip does the same.
   The address keeps the slide (#12), so a reload stays on it. Links marked data-site open in PD mode's site frame
   when the deck is inside PD mode (pd-mode.html?deck=jan3), else in a new tab. */
(function () {
  'use strict';
  var deck = document.getElementById('deck');
  var S = [].slice.call(document.querySelectorAll('.slide'));
  var cur = 0, N = S.length;
  S.forEach(function (s, i) { var n = s.querySelector('.num'); if (n) n.textContent = (i + 1) + ' / ' + N; });

  function fit() {
    var w = window.innerWidth, h = window.innerHeight, k = Math.min(w / 1600, h / 900);
    deck.style.transform = 'translate(' + Math.round((w - 1600 * k) / 2) + 'px,' + Math.round((h - 900 * k) / 2) + 'px) scale(' + k + ')';
  }
  function go(i) {
    i = Math.max(0, Math.min(N - 1, i));
    if (S[cur]) S[cur].classList.remove('on');
    cur = i; S[cur].classList.add('on');
    try { history.replaceState(null, '', '#' + (cur + 1)); } catch (e) { }
    try { if (window.top !== window && window.top.AwsajPD && window.top.AwsajPD.deckAt) window.top.AwsajPD.deckAt(cur + 1); } catch (e) { }
  }
  function fromHash() { var n = parseInt((location.hash || '').replace(/\D/g, ''), 10); return n > 0 ? n - 1 : 0; }

  // ---- the timer chip: VOTE · 30 SEC -> 0:30 counting down -> 0:00 (red), tap again to reset
  function fmt(t) { return Math.floor(t / 60) + ':' + ('0' + (t % 60)).slice(-2); }
  function chip(b) {
    var secs = +b.getAttribute('data-secs') || 0; if (!secs) return;
    if (b._t) { clearInterval(b._t); b._t = null; b.textContent = b._label; b.classList.remove('run', 'done'); return; }
    b._label = b._label || b.textContent;
    var end = Date.now() + secs * 1000;
    b.classList.add('run'); b.classList.remove('done'); b.textContent = fmt(secs);
    b._t = setInterval(function () {
      var left = Math.max(0, Math.round((end - Date.now()) / 1000));
      b.textContent = fmt(left);
      if (!left) { clearInterval(b._t); b._t = -1; b.classList.remove('run'); b.classList.add('done'); }
    }, 250);
  }

  // a site link: inside PD mode, open it in the site frame (PD mode keeps both places)
  function siteLink(a) {
    var p = a.getAttribute('data-site');
    try { if (window.top !== window && window.top.AwsajPD && window.top.AwsajPD.site) { window.top.AwsajPD.site(p); return true; } } catch (e) { }
    return false;
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a');
    if (a) { if (a.hasAttribute('data-site') && siteLink(a)) e.preventDefault(); return; }
    var b = e.target.closest && e.target.closest('.chip');
    if (b) { chip(b); return; }
    if (e.button !== 0) return;
    if (e.clientX < window.innerWidth * 0.2) go(cur - 1); else go(cur + 1);       // the left edge goes back
  });
  document.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    var k = e.key;
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ' || k === 'Enter') { e.preventDefault(); go(cur + 1); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { e.preventDefault(); go(cur - 1); }
    else if (k === 'Home') { e.preventDefault(); go(0); }
    else if (k === 'End') { e.preventDefault(); go(N - 1); }
    else if (k === 't' || k === 'T') { var b = S[cur].querySelector('.chip'); if (b) chip(b); }
  });
  window.addEventListener('resize', fit);
  window.addEventListener('hashchange', function () { var i = fromHash(); if (i !== cur) go(i); });
  window.AwsajDeck = { go: go, cur: function () { return cur; }, count: N };
  fit(); go(fromHash());
})();
