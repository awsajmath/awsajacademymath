/* The Group button's pop-up (Tim, 25 Dec: "you can add a 2 or 3 groups pop-up when pressing the button from the lesson row").
   Every Group button on the site (lesson rows, My Teaching, This week, Home, Stations, the intervention pathway) is a link to
   lessons/<slug>/#slides&group. A tap opens this small pop-up under it: 2 groups or 3 groups. The lesson then opens as that
   Group lesson (lessons/player/short.js), where the same two buttons can switch it. The last pick is marked. Opening the link
   another way (middle click, Ctrl or Command, a long press) still works: the lesson opens with the last pick. */
(function () {
  'use strict';
  if (window.AwsajGroupPop) return;
  const SEL = 'a[href*="#slides&group"], a[href*="#group"]';
  const KEY = 'awsajShort';      // short.js keeps the last number of groups here
  const last = () => { try { return (JSON.parse(localStorage.getItem(KEY) || 'null') || {}).groups || 0; } catch (e) { return 0; } };
  const PICK = { 2: ['2 groups', '20 minutes with each group'], 3: ['3 groups', '13 minutes with each group'] };
  const CSS = `
#gpPop{position:fixed;z-index:100000;box-sizing:border-box;width:300px;max-width:calc(100vw - 16px);background:#fff;color:#1A1614;border:2.5px solid #1A1614;border-radius:12px;box-shadow:4px 4px 0 #1A1614;padding:12px;font-family:Lexend,'Segoe UI',system-ui,sans-serif}
#gpPop .gp-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 8px}
#gpPop .gp-h b{font-size:16px;line-height:1.2}
#gpPop .gp-x{width:32px;height:32px;flex:none;border:0;border-radius:8px;background:none;color:inherit;font-size:20px;line-height:1;cursor:pointer}
#gpPop .gp-x:hover{background:#F1EBDD}
#gpPop .gp-b{display:block;width:100%;box-sizing:border-box;text-align:left;margin:8px 0 0;padding:10px 12px;border:2px solid #1A1614;border-radius:9px;background:#fff;color:#1A1614;font-family:inherit;cursor:pointer}
#gpPop .gp-b b{display:block;font-size:18px;line-height:1.2}
#gpPop .gp-b small{display:block;margin-top:2px;font-size:13px;line-height:1.3}
#gpPop .gp-b:hover,#gpPop .gp-b.on{background:#FFD76B}
#gpPop button:focus-visible{outline:3px solid #1F5FA8;outline-offset:2px}`;
  let pop = null, from = null, pass = false;
  function close(focus) { if (!pop) return; pop.remove(); pop = null; if (from) { from.removeAttribute('aria-expanded'); if (focus) from.focus(); } from = null; }
  function place() {
    if (!pop || !from) return;
    const z = pop.offsetWidth ? pop.getBoundingClientRect().width / pop.offsetWidth : 1;      // A+ zooms the page: fixed places are in zoomed px
    const r = from.getBoundingClientRect(), w = pop.offsetWidth * z, h = pop.offsetHeight * z;
    if (!r.width || r.bottom < 0 || r.top > innerHeight) return close();
    const x = Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2));
    const y = r.bottom + 8 + h <= innerHeight - 8 ? r.bottom + 8 : Math.max(8, r.top - h - 8);
    pop.style.left = x / z + 'px'; pop.style.top = y / z + 'px';
  }
  function open(a) {
    close();
    if (!document.getElementById('gpCss')) { const st = document.createElement('style'); st.id = 'gpCss'; st.textContent = CSS; document.head.appendChild(st); }
    from = a; const l = last();
    pop = document.createElement('div'); pop.id = 'gpPop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'How many groups?');
    pop.innerHTML = '<div class="gp-h"><b>How many groups?</b><button type="button" class="gp-x" aria-label="Close">×</button></div>' +
      [2, 3].map(n => `<button type="button" class="gp-b${n === l ? ' on' : ''}" data-gp="${n}"><b>${PICK[n][0]}</b><small>${PICK[n][1]}</small></button>`).join('');
    document.body.appendChild(pop); a.setAttribute('aria-expanded', 'true'); place();
    (pop.querySelector('.gp-b.on') || pop.querySelector('.gp-b')).focus({ preventScroll: true });
  }
  // the button's own link opens, with the number in it, so its target and everything that listens to it stay the same
  function go(n) {
    const a = from; close(); if (!a) return;
    const was = a.getAttribute('href');
    a.setAttribute('href', was.replace(/([#&]group)(=\d)?/, '$1=' + n));
    pass = true; try { a.click(); } finally { pass = false; setTimeout(() => a.setAttribute('href', was), 0); }
  }
  addEventListener('click', e => {
    if (pass || !e.target.closest) return;
    if (pop && pop.contains(e.target)) { const b = e.target.closest('[data-gp]'); e.stopPropagation(); if (b) go(+b.dataset.gp); else if (e.target.closest('.gp-x')) close(true); return; }
    const a = e.target.closest(SEL);
    if (a && !e.button && !e.ctrlKey && !e.metaKey && !e.shiftKey) { e.preventDefault(); e.stopPropagation(); if (from === a) close(); else open(a); return; }
    close();
  }, true);
  addEventListener('keydown', e => {
    if (!pop) return;
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); return close(true); }
    if (/^Arrow(Up|Down)$/.test(e.key)) { const b = [...pop.querySelectorAll('.gp-b')], i = b.indexOf(document.activeElement); e.preventDefault(); b[(i + (e.key === 'ArrowDown' ? 1 : b.length - 1)) % b.length].focus(); }
  }, true);
  addEventListener('scroll', place, true); addEventListener('resize', place);
  window.AwsajGroupPop = { open, close };
})();
