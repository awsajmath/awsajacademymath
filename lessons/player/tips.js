// One look for every hover explanation (Tim 12 Dec): "have all popup explanations be the black style of the lessons at the
// bottom". Any element with a title shows the black tooltip of the sequence bar (seqbar.css #sqTip) in place of the browser's
// own grey box. The title moves to data-awtip while the tip shows (so the browser's box never shows too) and comes back after,
// so screen readers and other code that reads .title keep working. Hover, keyboard focus, and a long press on touch.
(function () {
  'use strict';
  if (window.AwsajTips) return; window.AwsajTips = true;
  let tip = null, cur = null, timer = 0, press = 0, at = null;      // at: where the mouse was pressed, while it rests there
  // the look comes with the script: tips.css beside this file (so a page needs only one script tag)
  const me = document.currentScript && document.currentScript.src;
  if (me && !document.querySelector('link[href*="tips.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = me.replace(/tips\.js(\?.*)?$/, 'tips.css'); document.head.appendChild(l); }
  const DELAY = 350;
  function el() {
    if (!tip) { tip = document.createElement('div'); tip.id = 'awTip'; tip.setAttribute('role', 'tooltip'); tip.hidden = true; document.body.appendChild(tip); }
    return tip;
  }
  function owner(t) { while (t && t.nodeType === 1) { if (t.hasAttribute('title') && t.getAttribute('title').trim() || t === cur) return t; t = t.parentElement; } return null; }
  function stash(o) { if (o.hasAttribute('title')) { o.dataset.awtip = o.getAttribute('title'); o.removeAttribute('title'); } }
  function restore(o) { if (o && o.dataset.awtip != null) { if (!o.hasAttribute('title')) o.setAttribute('title', o.dataset.awtip); delete o.dataset.awtip; } }
  // Every tip has a gold title and white words under it (Tim 13 Dec: "never make the whole thing gold, just a title; make sure
  // each has a title"). The title comes from, in order: a line break, the words before ': ' or ' · ', the first sentence, a short
  // name before a key in brackets ("Pen (P)" -> Pen / Key: P), the button's own short label ("Go to We Do" on "We Do"), the
  // names below, or the first words. The white words are the rest, or the whole hint when the title is a short name for it.
  const NAMES = {
    'Clear ink on this slide or page': 'Clear ink', 'Move this palette to the other side': 'Move the palette',
    'Drag to make the deck wider or narrower': 'Resize', 'Drag to resize': 'Resize', 'Tap to send it back out': 'Send it back',
    'Where the guide goes': 'Guide place', 'Fold the deck to a thin rail': 'Fold the deck', 'Fold the buttons away': 'Fold the buttons',
    'Fold the top to a thin strip': 'Fold the top', 'Put it on the toolbar': 'Pin it', 'All tools for this problem': 'All tools',
    'Text size of this panel': 'Text size', 'Open full screen in a new tab': 'Full screen', 'More buttons': 'More',
    'Show the answer to the problem on screen (A)': 'Answer', 'Pick a problem, even with the pen on (arrow keys)': 'Pick a problem',
    'Switch between the slides and the student sheet (S)': 'Slides or Sheet', 'The slides': 'Slides',
    'The student sheet (PDF) here in the player, with the same pens (S)': 'Sheet', 'Show the buttons': 'Buttons'
  };
  const COLORS = /^(black|red|orange|yellow|green|blue|pink|purple|white|grey|gray|brown)$/i;
  const STOP = /^(the|a|an|to|on|this|of|or|and|for|with|in|your|its|it|at|by|from|into|here)$/i;
  const cap = t => t.charAt(0).toUpperCase() + t.slice(1);
  function label(o, hint) {
    let l = (o.getAttribute('aria-label') || '').trim();
    if (!l || l === hint || l.length > 24) l = (o.innerText || '').trim().split('\n')[0].replace(/\s+/g, ' ');
    l = l.replace(/^[^A-Za-z0-9]+/, '').trim();
    return l && l !== hint && l.length <= 24 && /[A-Za-z]{2}/.test(l) && !/^A[−-]?\s*A?\+?$/.test(l) ? l : '';
  }
  const isKey = k => /^(shift|ctrl|alt)?\s*\+?\s*\S{1,3}$/i.test(k) || /^\S{1,5} (or|and) \S{1,5}( keys?)?$/.test(k) || /keys?$|[↑↓←→\[\]]/.test(k) && k.length < 24;
  function split(text, o) {
    const [h, b] = split0(text, o), m = /^(.+?)\s+\(([^()]+)\)$/.exec(h);
    return m && isKey(m[2]) ? [m[1], b + ' (Key: ' + m[2] + ')'] : [h, b];
  }
  function split0(text, o) {
    const s = text.trim(); let m;
    if ((m = /^([^\n]+)\n([\s\S]+)$/.exec(s))) return [m[1], m[2]];
    if ((m = /^(.{1,48}?):\s+([\s\S]+)$/.exec(s))) return [m[1], m[2]];
    if ((m = /^(.{1,48}?)\s+·\s+([\s\S]+)$/.exec(s))) return [m[1], m[2].replace(/\s+·\s+/g, ', ')];
    if ((m = /^(.{1,48}?)[.?!]\s+([\s\S]+)$/.exec(s))) return [m[1], m[2]];
    if (NAMES[s]) return [NAMES[s], s];
    if ((m = /^(\S+(?:\s+\S+){0,3})\s+\(([^()]+)\)$/.exec(s))) {
      const k = m[2], key = isKey(k);
      return [m[1], key ? (/(\sor\s|\sand\s|keys)/.test(k) ? 'Keys: ' : 'Key: ') + k.replace(/\s*keys?$/, '') : cap(k)];
    }
    const l = o && label(o, s); if (l) return [l, s];
    const w = s.replace(/\s*\([^()]*\)$/, '').split(/\s+/);
    if (w.length <= 3) return [s, COLORS.test(s) ? 'Pen color' : 'Tap to use it'];
    let t = w.slice(0, 3); while (t.length > 1 && STOP.test(t[t.length - 1])) t.pop();
    return [t.join(' '), s];
  }
  function fill(t, text, o) {
    const [h, rest] = split(text, o); t.textContent = '';
    const b = document.createElement('b'); b.textContent = h; t.appendChild(b);
    const r = document.createElement('span'); r.className = 't'; r.textContent = cap(rest); t.appendChild(r);
  }
  window.AwsajTipsSplit = split;
  function show(o) {
    const text = o.dataset.awtip; if (!text) return;
    const t = el(); fill(t, text, o); t.hidden = false; t.classList.remove('below');
    // the website zooms its page (html 90%, A- / A+ on the body): our px are zoomed, the button's rect is not
    const z = (parseFloat(getComputedStyle(document.documentElement).zoom) || 1) * (parseFloat(getComputedStyle(document.body).zoom) || 1);
    const q = o.getBoundingClientRect(), r = { left: q.left / z, top: q.top / z, bottom: q.bottom / z, width: q.width / z }, w = t.offsetWidth, h = t.offsetHeight, cx = r.left + r.width / 2;
    const left = Math.max(6, Math.min(innerWidth / z - w - 6, cx - w / 2));
    let top = r.top - 10 - h;
    if (top < 6) { top = r.bottom + 10; t.classList.add('below'); }
    t.style.left = left + 'px'; t.style.top = top + 'px'; t.style.setProperty('--ax', Math.round(Math.max(12, Math.min(w - 12, cx - left))) + 'px');
  }
  function hide() { clearTimeout(timer); if (tip) tip.hidden = true; restore(cur); cur = null; }
  function enter(o, now) {
    if (o === cur) return; hide(); cur = o; stash(o);
    timer = setTimeout(() => { if (cur === o && o.isConnected) show(o); }, now ? 0 : DELAY);
  }
  // the listeners, on the page and on any shadow root that asks (watch(root): the Number Fluency panel lives in one, and
  // moves inside a shadow root never reach the page's own listeners)
  function watch(R) {
    if (!R || R.__awTips) return; R.__awTips = 1;
    R.addEventListener('pointerover', e => { if (e.pointerType === 'touch') return;
      // a press draws the button again under a mouse that rests on it ("Next step" at the last step): its tip stays away until the mouse moves off
      if (at && Math.hypot(e.clientX - at.x, e.clientY - at.y) < 24) return; at = null;
      const o = owner(e.target); if (o) enter(o); else if (cur && !cur.contains(e.target)) hide(); }, true);
    R.addEventListener('pointerout', e => { if (cur && (!e.relatedTarget || !cur.contains(e.relatedTarget))) hide(); }, true);
    R.addEventListener('focusin', e => { const o = owner(e.target); if (o && e.target.matches(':focus-visible')) enter(o, true); }, true);
    R.addEventListener('focusout', () => hide(), true);
    R.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'touch') { hide(); at = { x: e.clientX, y: e.clientY }; return; }
      const o = owner(e.target); clearTimeout(press); if (!o) return;
      press = setTimeout(() => enter(o, true), 550);
    }, true);
    ['pointerup', 'pointercancel', 'scroll', 'wheel'].forEach(n => R.addEventListener(n, () => { clearTimeout(press); if (n !== 'pointerup') hide(); }, true));
    R.addEventListener('keydown', e => { if (e.key === 'Escape') hide(); }, true);
  }
  watch(document);
  window.AwsajTipsApi = { show: o => { if (o) enter(o, true); }, hide, watch };
})();
