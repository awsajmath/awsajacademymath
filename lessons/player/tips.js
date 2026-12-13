// One look for every hover explanation (Tim 12 Dec): "have all popup explanations be the black style of the lessons at the
// bottom". Any element with a title shows the black tooltip of the sequence bar (seqbar.css #sqTip) in place of the browser's
// own grey box. The title moves to data-awtip while the tip shows (so the browser's box never shows too) and comes back after,
// so screen readers and other code that reads .title keep working. Hover, keyboard focus, and a long press on touch.
(function () {
  'use strict';
  if (window.AwsajTips) return; window.AwsajTips = true;
  let tip = null, cur = null, timer = 0, press = 0;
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
  // the title in gold, like the sequence bar's tip (Tim 13 Dec): the words before the first ': ' (or the first sentence, or the
  // first line); the rest in white under it. A short hint is all title.
  function split(text) {
    const s = text.trim(); let m;
    if ((m = /^([^\n]+)\n([\s\S]+)$/.exec(s))) return [m[1], m[2]];
    if ((m = /^(.{1,48}?):\s+([\s\S]+)$/.exec(s))) return [m[1], m[2]];
    if ((m = /^(.{1,48}?[.?!])\s+([\s\S]+)$/.exec(s))) return [m[1].replace(/\.$/, ''), m[2]];
    return [s, ''];
  }
  function fill(t, text) {
    const [h, rest] = split(text); t.textContent = '';
    const b = document.createElement('b'); b.textContent = h; t.appendChild(b);
    if (rest) { const r = document.createElement('span'); r.className = 't'; r.textContent = rest.charAt(0).toUpperCase() + rest.slice(1); t.appendChild(r); }
  }
  function show(o) {
    const text = o.dataset.awtip; if (!text) return;
    const t = el(); fill(t, text); t.hidden = false; t.classList.remove('below');
    const r = o.getBoundingClientRect(), w = t.offsetWidth, h = t.offsetHeight, cx = r.left + r.width / 2;
    const left = Math.max(6, Math.min(innerWidth - w - 6, cx - w / 2));
    let top = r.top - 10 - h;
    if (top < 6) { top = r.bottom + 10; t.classList.add('below'); }
    t.style.left = left + 'px'; t.style.top = top + 'px'; t.style.setProperty('--ax', Math.round(Math.max(12, Math.min(w - 12, cx - left))) + 'px');
  }
  function hide() { clearTimeout(timer); if (tip) tip.hidden = true; restore(cur); cur = null; }
  function enter(o, now) {
    if (o === cur) return; hide(); cur = o; stash(o);
    timer = setTimeout(() => { if (cur === o && o.isConnected) show(o); }, now ? 0 : DELAY);
  }
  document.addEventListener('pointerover', e => { if (e.pointerType === 'touch') return; const o = owner(e.target); if (o) enter(o); else if (cur && !cur.contains(e.target)) hide(); }, true);
  document.addEventListener('pointerout', e => { if (cur && (!e.relatedTarget || !cur.contains(e.relatedTarget))) hide(); }, true);
  document.addEventListener('focusin', e => { const o = owner(e.target); if (o && e.target.matches(':focus-visible')) enter(o, true); }, true);
  document.addEventListener('focusout', () => hide(), true);
  document.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'touch') { hide(); return; }
    const o = owner(e.target); clearTimeout(press); if (!o) return;
    press = setTimeout(() => enter(o, true), 550);
  }, true);
  ['pointerup', 'pointercancel', 'scroll', 'wheel'].forEach(n => document.addEventListener(n, () => { clearTimeout(press); if (n !== 'pointerup') hide(); }, true));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') hide(); }, true);
  window.AwsajTipsApi = { show: o => { if (o) enter(o, true); }, hide };
})();
