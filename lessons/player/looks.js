/* Looks (UX wave 3, Tim 20 Dec, mockups ux-audit 46 / 46g): ONE choice of look for the lesson player and Number
   Fluency: Light (as approved), Dark (a dim room) or Soft lavender (a light look with indigo bars). Saved on this device
   in the player's own key (awsajPlayer:aplus:theme: "light" | "dark" | "lavender"; an old "auto" still reads as the
   screen's own light or dark). In Dark the teacher picks "Slides: Keep white / Match the look" (awsajPlayer:aplus:dim,
   false = keep white, the start). The student PDF sheet stays white paper in every look.
   The page gets html[data-look] and html[data-slides]; looks.css does the colours. The choice lives in the player's
   More menu (simplebar.js calls AwsajLooks.menu) and on number-fluency.html beside How this works (AwsajLooks.seg).
   Nothing about students is saved. */
(function () {
  'use strict';
  if (window.AwsajLooks) return;
  let menu = null;
  const root = document.documentElement;
  const K = 'awsajPlayer:aplus:theme', KS = 'awsajPlayer:aplus:dim';
  const LOOKS = [['light', 'Light'], ['dark', 'Dark'], ['lavender', 'Soft lavender']];
  const get = (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } };
  const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } };
  const mq = window.matchMedia ? matchMedia('(prefers-color-scheme: dark)') : { matches: false };
  const look = () => { const v = get(K, 'light'); return v === 'dark' || v === 'lavender' ? v : v === 'auto' && mq.matches ? 'dark' : 'light'; };
  const slides = () => get(KS, false) === true ? 'match' : 'white';

  // the css (same folder as this script), before anything paints where possible
  const me = document.currentScript && document.currentScript.src;
  const DIR = me ? me.slice(0, me.lastIndexOf('/') + 1) : '';
  if (DIR && !document.querySelector('link[href*="player/looks.css"]')) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'looks.css'; document.head.appendChild(l);
  }

  // Number Fluency's panel is in a shadow root: link looks.css there and copy the look onto its host (:host([data-look]))
  const hosts = [];
  function shadow(sr, host) {
    if (!sr || !host || hosts.includes(host)) return;
    if (DIR) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = DIR + 'looks.css'; sr.appendChild(l); }
    hosts.push(host); apply();
  }
  function apply() {
    const lk = look();
    hosts.forEach(h => { h.dataset.look = lk; h.dataset.slides = slides(); });
    root.dataset.look = lk; root.dataset.slides = slides();
    root.dataset.theme = lk === 'dark' ? 'dark' : 'light';          // aplus.css's dark colours, and the kit tools (tk)
    root.dataset.tkTheme = lk === 'dark' ? 'dark' : 'light';
    root.removeAttribute('data-dim');                                 // the old "dim the slides" filter is gone
    document.querySelectorAll('[data-lk]').forEach(b => { const on = b.dataset.lk === lk; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    document.querySelectorAll('[data-lks]').forEach(b => { const on = b.dataset.lks === slides(); b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); });
    document.querySelectorAll('.lk-slides').forEach(x => { x.hidden = lk !== 'dark'; });
  }
  function set(lk) {
    if (!LOOKS.some(l => l[0] === lk)) return;
    root.classList.add('lk-theming'); clearTimeout(set.t); set.t = setTimeout(() => root.classList.remove('lk-theming'), 320);
    put(K, lk); apply(); fire();
  }
  function setSlides(v) { put(KS, v === 'match'); apply(); fire(); }
  function fire() { try { window.dispatchEvent(new CustomEvent('awsaj:look', { detail: { look: look(), slides: slides() } })); } catch (e) { } }

  const ICON = {
    light: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    dark: '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>',
    lavender: '<path d="M12 22a10 10 0 1 1 10-10c0 2.8-2.2 4-4 4h-2a2 2 0 0 0-1.6 3.2A1.7 1.7 0 0 1 12 22Z"/><circle cx="7.5" cy="10.5" r="1.2"/><circle cx="12" cy="7" r="1.2"/><circle cx="16.5" cy="10.5" r="1.2"/>',
    lock: '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'
  };
  const svg = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[n]}</svg>`;
  const segHTML = () => `<div class="lk-seg" role="group" aria-label="Look">${LOOKS.map(([k, n]) => `<button type="button" data-lk="${k}" aria-pressed="false">${svg(k)}<span>${n}</span></button>`).join('')}</div>`;

  // the player's More menu: a Look block at the top (simplebar.js builds the menu, then calls this)
  menu = function (el) {
    if (!el || el.querySelector('.lk-menu')) return;
    const d = document.createElement('div'); d.className = 'lk-menu';
    d.innerHTML = `<div class="lk-h">Look</div>${segHTML()}
      <div class="lk-slides"><div class="lk-h">Slides</div><div class="lk-seg lk-two" role="group" aria-label="Slides in Dark">
        <button type="button" data-lks="white" aria-pressed="false"><span>Keep white</span></button><button type="button" data-lks="match" aria-pressed="false"><span>Match the look</span></button></div></div>
      <p class="lk-note">${svg('lock')}<span>Saved on this device. Number Fluency follows it. The student sheet stays white paper.</span></p>`;
    el.insertBefore(d, el.firstChild);
    apply();
  };
  // a small Look switch anywhere (number-fluency.html)
  function seg(el) { if (!el) return; el.classList.add('lk-inline'); el.innerHTML = `<span class="lk-h">Look</span>${segHTML()}`; apply(); }

  document.addEventListener('click', e => {
    const b = e.target.closest('[data-lk]'); if (b) { set(b.dataset.lk); return; }
    const s = e.target.closest('[data-lks]'); if (s) setSlides(s.dataset.lks);
  });
  // another tab (the lesson and number-fluency.html side by side) changed it
  window.addEventListener('storage', e => { if (e.key === K || e.key === KS) { apply(); fire(); } });
  if (mq.addEventListener) mq.addEventListener('change', () => { if (get(K, 'light') === 'auto') { apply(); fire(); } });

  apply();
  const sb = document.getElementById('sbMore'); if (sb) menu(sb);
  const nfr = document.getElementById('nfRoot'); if (nfr && nfr.shadowRoot) shadow(nfr.shadowRoot, nfr);     // More was built before this file arrived
  window.AwsajLooks = { look, slides, set, setSlides, apply, menu, seg, shadow, LOOKS };
})();
