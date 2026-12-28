/* Show or Print (Ana, 28 Dec 2026: "when pressed have it come up as print/show"), and the Group button's 2 or 3 groups (Tim, 25 Dec).
   A tap on a lesson button (PDF, Slides, Group, HW, Extra Practice, Advanced Practice, a support lesson, an MW4K sheet) opens this small
   pop-up under it. Show does what the button did. Print opens the lesson's Print screen over the page (home/printpop.js) with only
   that part checked. Group has both for 2 and for 3 groups. A button with a Print button of its own beside it opens right away.
   Print settings (lessons/player/printscreen.js, awsajPrintSet): press = ask, show (never asks) or print (never asks).
   Opening a link another way (middle click, Ctrl or Command, a long press) still works as before.
   The lesson player uses the same pop-up for its bar: AwsajShowPrint.open(button, { title, rows: [{ name, note, show, print }] }). */
(function () {
  'use strict';
  if (window.AwsajShowPrint) return;
  const HOME = ((document.currentScript && document.currentScript.src) || '').replace(/[^/]*$/, ''), ROOT = HOME.replace(/home\/$/, '');
  const press = () => { let v = ''; [localStorage, sessionStorage].forEach(s => { try { v = (JSON.parse(s.getItem('awsajPrintSet') || 'null') || {}).press || v; } catch (e) { } }); return v || 'ask'; };
  const svg = d => `<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const SHOW = svg('<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/>'), PRINT = svg('<path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><path d="M6 9V3h12v6"/><rect x="6" y="14" width="12" height="8" rx="1"/>');
  const CSS = `
#gpPop{position:fixed;z-index:100000;box-sizing:border-box;width:330px;max-width:calc(100vw - 16px);background:#fff;color:#1A1614;border:3px solid #1A1614;border-radius:14px;box-shadow:5px 5px 0 #1A1614;padding:12px;font-family:Lexend,Archivo,'Segoe UI',system-ui,sans-serif}
#gpPop .gp-h{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 8px}
#gpPop .gp-h b{font-size:18px;font-weight:800;line-height:1.2}
#gpPop .gp-x{width:36px;height:36px;flex:none;border:0;border-radius:8px;background:none;color:inherit;font-size:22px;line-height:1;cursor:pointer}
#gpPop .gp-x:hover{background:#F1EBDD}
#gpPop .gp-r{margin:0 0 4px}#gpPop .gp-r+.gp-r{margin-top:14px}
#gpPop .gp-nm{display:block;margin:0 0 6px;font-size:16px;font-weight:800;line-height:1.2}#gpPop .gp-nm small{font-weight:500;font-size:13.5px}
#gpPop .gp-2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
#gpPop .gp-b{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:72px;margin:0;padding:6px;border:3px solid #1A1614;border-radius:11px;box-shadow:3px 3px 0 #1A1614;color:#1A1614;font:800 18px/1.1 Lexend,Archivo,'Segoe UI',sans-serif;cursor:pointer}
#gpPop .many .gp-b{min-height:52px;flex-direction:row;gap:8px}#gpPop .many svg{width:22px;height:22px}
#gpPop .gp-s{background:#7A9AC2}#gpPop .gp-s:hover{background:#93AFD2}#gpPop .gp-p{background:#F6C96A}#gpPop .gp-p:hover{background:#FFD88A}
#gpPop .gp-b:active{transform:translate(2px,2px);box-shadow:1px 1px 0 #1A1614}
#gpPop button:focus-visible{outline:3px solid #1F5FA8;outline-offset:2px}
html[data-look=dark] #gpPop{background:#2F2922;color:#F6EEDC;border-color:#F6EEDC;box-shadow:5px 5px 0 #000}html[data-look=dark] #gpPop .gp-x:hover{background:#3B342B}`;
  let pop = null, from = null, pass = false, rows = [];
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
  const esc = s => String(s || '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // o = { title, rows: [{ name, note, gp, show(), print() }] }; the teacher's setting can answer for a pop-up with one row
  function open(a, o) {
    close(); const p = press();
    if (o.rows.length === 1 && p !== 'ask') return void o.rows[0][p]();
    if (!document.getElementById('gpCss')) { const st = document.createElement('style'); st.id = 'gpCss'; st.textContent = CSS; document.head.appendChild(st); }
    from = a; rows = o.rows;
    const btn = (r, i, k) => (p !== 'ask' && p !== k ? '' : `<button type="button" class="gp-b gp-${k[0]}" data-do="${k}" data-i="${i}"${r.gp && k === 'show' ? ` data-gp="${r.gp}"` : ''} aria-label="${esc((k === 'show' ? 'Show' : 'Print') + ' ' + (r.name || o.title))}">${k === 'show' ? SHOW : PRINT}${k === 'show' ? 'Show' : 'Print'}</button>`);
    pop = document.createElement('div'); pop.id = 'gpPop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', o.title + ': show or print');
    pop.innerHTML = `<div class="gp-h"><b>${esc(o.title)}</b><button type="button" class="gp-x" aria-label="Close">\u00d7</button></div>` +
      rows.map((r, i) => `<div class="gp-r${rows.length > 1 ? ' many' : ''}">${r.name ? `<b class="gp-nm">${esc(r.name)}${r.note ? ` <small>${esc(r.note)}</small>` : ''}</b>` : ''}<div class="gp-2">${btn(r, i, 'show')}${btn(r, i, 'print')}</div></div>`).join('');
    document.body.appendChild(pop); a.setAttribute('aria-expanded', 'true'); place();
    pop.querySelector('.gp-b').focus({ preventScroll: true });
  }

  /* ---------- the site's lesson buttons ---------- */
  // the lesson's Print screen over this page, with one part checked
  function printLesson(base, only, title, a) {
    const url = base + (base.includes('?') ? '&' : '?') + 'only=' + only + '#print';
    const go = () => (window.AwsajPrintPop ? window.AwsajPrintPop.open(url, title, a) : window.open(url, '_blank'));
    if (window.AwsajPrintPop) return go();
    const s = document.createElement('script'); s.src = HOME + 'printpop.js'; s.onload = s.onerror = go; document.head.appendChild(s);
  }
  const follow = (a, href) => { const was = a.getAttribute('href'); if (href) a.setAttribute('href', href); pass = true; try { a.click(); } finally { pass = false; if (href) setTimeout(() => a.setAttribute('href', was), 0); } };
  const label = a => (a.textContent || '').replace(/\s+/g, ' ').trim();
  const NAME = { slides: 'Lesson slides', sheet: 'Lesson PDF', extra: 'Extra Practice', ms: 'Advanced Practice', hw: 'Homework' };
  // what a link is: { kind, base } with the lesson's own address, or null for a link that just opens
  function kindOf(a) {
    const h = a.href || ''; let m;
    if ((m = /^(.*\/lessons\/[a-z0-9-]+\/)(?:index\.html)?(\?[^#]*)?#(.*)$/.exec(h))) {
      const base = m[1] + (m[2] || ''), k = m[3], t = label(a); if (/[?&]nf=/.test(m[2] || '') || /(^|&)print$/.test(k)) return null;
      if (/(^|&)group(=\d)?(&|$)/.test(k)) return { kind: 'group', base };
      const kind = /^extra(&|$)/.test(k) ? 'extra' : /^mastery(&|$)/.test(k) ? 'ms' : /^sheet(&|$)/.test(k) && /(pdf|sheet)$/i.test(t) ? 'sheet' : /^slides(&(pw|cg)=[^&]*)*$/.test(k) && /slides$/i.test(t) ? 'slides' : '';
      if (!kind || (a.parentElement && a.parentElement.querySelector('a[href$="#print"]'))) return null;      // it has a Print button beside it
      return { kind, base };
    }
    if ((m = /[?&]src=([^&#]*)/.exec(h)) && /\/lessons\/paper\//.test(h)) { const f = decodeURIComponent(m[1]), s = /([a-z0-9-]+)\/homework[^/]*$/.exec(f);
      return s && (a.dataset.hwLesson || /^(hw|homework)$/i.test(label(a))) ? { kind: 'hw', base: h.slice(0, h.indexOf('/lessons/paper/')) + '/lessons/' + s[1] + '/' } : null; }
    if (a.matches('.ws-a') || (/\/lessons\/sheet\/\?/.test(h) && !a.closest('#mwBar, #mwList'))) return { kind: 'mw' };
    return null;
  }
  // the lesson's name, for the Print window: from its row, or from the support lesson's line or window
  function rowTitle(a) { const s = a.closest('.ll-suppop'), r = a.closest('.ll-ls'), t = a.closest('.mr-lad') ? a.querySelector('span') : s ? s.querySelector('.pwl-ph b') : r && r.querySelector('.t b'); return t ? t.textContent.trim() : ''; }
  function ask(a, w) {
    const title = rowTitle(a);
    if (w.kind === 'group') { 
      return open(a, { title: 'Group lesson', rows: [2, 3].map(n => ({ name: n + ' groups', note: n === 2 ? '20 minutes each' : '13 minutes each', gp: n, show: () => follow(a, a.getAttribute('href').replace(/([#&]group)(=\d)?/, '$1=' + n)), print: () => printLesson(w.base, 'g' + n, title, a) })) }); }
    if (w.kind === 'mw') { const id = a.closest('[data-ws-sheet]'), s = id ? ROOT + 'lessons/sheet/?' + new URLSearchParams({ id: id.dataset.wsSheet, t: id.dataset.wsName || a.title || label(a), g: ((id.querySelector('.ws-g') || {}).textContent || '') }) : a.href;
      return open(a, { title: 'MW4K sheet', rows: [{ show: () => follow(a), print: () => window.open(s + '&print=1', '_blank') }] }); }
    // HW is a link to the paper's print page: Show opens the same paper on the screen
    open(a, { title: NAME[w.kind], rows: [{ show: () => follow(a, w.kind === 'hw' ? a.getAttribute('href').replace(/&print=[^&#]*/, '') : ''), print: () => printLesson(w.base, w.kind, title, a) }] });
  }
  addEventListener('click', e => {
    if (pass || !e.target.closest) return;
    if (pop && pop.contains(e.target)) { const b = e.target.closest('[data-do]'); e.stopPropagation(); if (b) { const r = rows[+b.dataset.i]; close(); r[b.dataset.do](); } else if (e.target.closest('.gp-x')) close(true); return; }
    const a = e.target.closest('a[href]'), w = a && !e.button && !e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey ? kindOf(a) : null;
    if (w) { e.preventDefault(); e.stopPropagation(); if (from === a) close(); else ask(a, w); return; }
    if (!(from && from.contains(e.target))) close();
  }, true);
  addEventListener('keydown', e => {
    if (!pop) return;
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); return close(true); }
    if (/^Arrow/.test(e.key)) { const b = [...pop.querySelectorAll('.gp-b')], i = b.indexOf(document.activeElement); e.preventDefault(); b[(i + (/Down|Right/.test(e.key) ? 1 : b.length - 1)) % b.length].focus(); }
  }, true);
  addEventListener('scroll', place, true); addEventListener('resize', place);
  window.AwsajShowPrint = { open, close, isOpen: () => !!pop, press };
  window.AwsajGroupPop = { open: a => ask(a, kindOf(a) || { kind: 'group', base: a.href.replace(/#.*$/, '') }), close };
})();
