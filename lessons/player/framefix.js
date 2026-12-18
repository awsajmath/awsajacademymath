/* The site inside a Google Site (Tim, 17 Dec): "when you come back to the home page / unit pacing page after exiting a
   resource, the top of the page is clipped and you cannot navigate".
   Cause: a Google Site shows the site in a frame. In a frame, the browser's scrollIntoView (and focus) scroll the Google
   Site page too, not only this page, so the frame's top (the site's menu bar) is pushed up off the screen. Going to a
   lesson and back loads a new page in the frame, but the Google Site page stays scrolled down, so the menu bar of the page
   that comes back is still cut off, and scrolling inside the frame cannot bring it back (it sticks to the frame's top).
   The fix, only when the site is in a frame:
   1. scrollIntoView and focus move this page only: the Google Site page around it never moves;
   2. when a page of the site opens from another page of the site (a lesson's Back, a link), the frame is brought back into
      view on the Google Site page with its top at the top of the screen, if the top was cut off (nothing moves when it is already in view).
   Not in a frame (the site on its own, the full-screen tab): nothing here runs. */
(function () {
  'use strict';
  if (window.AwsajFrameFix) return;
  var framed = false; try { framed = window.top !== window; } catch (e) { framed = true; }
  window.AwsajFrameFix = { framed: framed };
  if (!framed) return;

  var EP = Element.prototype, HP = HTMLElement.prototype;
  var nativeInto = EP.scrollIntoView, nativeFocus = HP.focus;
  window.AwsajFrameFix.nativeScrollIntoView = nativeInto;

  function scroller(el) {
    var cs = getComputedStyle(el);
    return (/(auto|scroll|overlay|hidden)/.test(cs.overflowY) && el.scrollHeight > el.clientHeight + 1) ||
      (/(auto|scroll|overlay|hidden)/.test(cs.overflowX) && el.scrollWidth > el.clientWidth + 1);
  }
  // how far a box must move to show [a, b] in [lo, hi] (the same rules as the browser's own scrollIntoView)
  function delta(a, b, lo, hi, how) {
    if (how === 'start') return a - lo;
    if (how === 'end') return b - hi;
    if (how === 'center') return (a + b) / 2 - (lo + hi) / 2;
    if (a < lo && b > hi) return 0;                                       // nearest: already fills the box
    if (a < lo || b - a > hi - lo) return a - lo;
    if (b > hi) return b - hi;
    return 0;
  }
  // scrollIntoView, but only inside this page: every box that scrolls between the element and this page, then the page
  function intoView(el, o) {
    if (!el || !el.getBoundingClientRect || !el.isConnected) return;
    if (o === undefined || o === true) o = { block: 'start', inline: 'nearest' };
    else if (o === false) o = { block: 'end', inline: 'nearest' };
    var block = o.block || 'start', inline = o.inline || 'nearest', behavior = o.behavior === 'smooth' ? 'smooth' : 'auto';
    var r = el.getBoundingClientRect(), moves = [];
    for (var p = el.parentElement; p && p !== document.body && p !== document.documentElement; p = p.parentElement) {
      if (getComputedStyle(p).position === 'fixed') { if (scroller(p)) moves.push([p, p.getBoundingClientRect(), p.clientTop, p.clientLeft]); break; }
      if (scroller(p)) moves.push([p, p.getBoundingClientRect(), p.clientTop, p.clientLeft]);
    }
    var steps = [];
    moves.forEach(function (m) {
      var p = m[0], pr = m[1], top = pr.top + m[2], left = pr.left + m[3];
      steps.push([p, delta(r.top, r.bottom, top, top + p.clientHeight, block), delta(r.left, r.right, left, left + p.clientWidth, inline)]);
    });
    // the page itself, unless the element sits in a box that does not move with the page
    var fixedUp = false; for (var q = el; q && q !== document.documentElement; q = q.parentElement) { if (getComputedStyle(q).position === 'fixed') { fixedUp = true; break; } }
    if (!fixedUp) {
      steps.push([null, delta(r.top, r.bottom, 0, innerHeight, block), delta(r.left, r.right, 0, innerWidth, inline)]);
    }
    // inner boxes take their own part; the next box out only moves what is left
    var dy = 0, dx = 0;
    steps.forEach(function (s) {
      var y = s[1] - dy, x = s[2] - dx;
      if (s[0]) {
        var p = s[0], y0 = p.scrollTop, x0 = p.scrollLeft;
        var ny = Math.max(0, Math.min(p.scrollHeight - p.clientHeight, y0 + y)), nx = Math.max(0, Math.min(p.scrollWidth - p.clientWidth, x0 + x));
        if (ny !== y0 || nx !== x0) { try { p.scrollTo({ top: ny, left: nx, behavior: behavior }); } catch (e) { p.scrollTop = ny; p.scrollLeft = nx; } }
        dy += ny - y0; dx += nx - x0;
      } else if (y || x) {
        try { window.scrollBy({ top: y, left: x, behavior: behavior }); } catch (e) { window.scrollBy(x, y); }
      }
    });
  }
  EP.scrollIntoView = function (o) { intoView(this, o); };
  // focus: no browser scroll (it would move the Google Site page); this page shows the element if it is out of view
  HP.focus = function (o) {
    var keep = o && o.preventScroll;
    nativeFocus.call(this, Object.assign({}, o || {}, { preventScroll: true }));
    if (keep || document.activeElement !== this) return;
    var r = this.getBoundingClientRect();
    if (r.bottom < 0 || r.top > innerHeight || r.right < 0 || r.left > innerWidth) intoView(this, { block: 'nearest', inline: 'nearest' });
  };
  window.AwsajFrameFix.scrollIntoView = intoView;

  // 2. a page of the site opened from another page of the site: its top back in view on the Google Site page
  var fromSite = false;
  try { fromSite = !!document.referrer && new URL(document.referrer).origin === location.origin; } catch (e) { }
  function showTop() {
    if (!document.body) return;
    var m = document.createElement('div');
    m.setAttribute('aria-hidden', 'true');
    m.style.cssText = 'position:absolute;left:0;top:0;width:1px;height:1px;pointer-events:none;visibility:hidden';   // the frame's top corner: 'nearest' moves only when it is off the screen
    document.body.appendChild(m);
    try { if ((window.scrollY || 0) < 2) nativeInto.call(m, { block: 'nearest', inline: 'nearest' }); } catch (e) { }
    m.remove();
  }
  if (fromSite) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', showTop); else showTop();
  }
  // back to a page the browser kept (back button): the same
  window.addEventListener('pageshow', function (e) { if (e.persisted) showTop(); });
})();
