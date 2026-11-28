/* Menu mockups: one line-icon family, theme, scenes (?scene=), embed (?embed=1), and the fake slide + deck. Static only. */
(function () {
  'use strict';
  const P = {
    menu: 'M4 6h16M4 12h16M4 18h16', x: 'M6 6l12 12M18 6L6 18', check: 'M5 12l5 5 9-10', down: 'M6 9l6 6 6-6', right: 'M9 6l6 6-6 6', left: 'M15 6l-6 6 6 6',
    prev: 'M15 5l-7 7 7 7', next: 'M9 5l7 7-7 7', search: 'M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM16 16l5 5',
    guide: 'M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2zM4 19V5M8 7h7', support: 'M9 3h6v4a2 2 0 1 0 0 4v4h-4a2 2 0 1 0-4 0H3V9h4a2 2 0 1 0 0-4V3z',
    list: 'M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01', sun: 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4',
    moon: 'M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z', auto: 'M12 3a9 9 0 1 0 0 18zM12 3a9 9 0 0 1 0 18', print: 'M6 9V3h12v6M6 18H4v-7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v7h-2M7 14h10v7H7z',
    gear: 'M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 3 14H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1A1.7 1.7 0 0 0 10 3V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1A1.7 1.7 0 0 0 21 10h.1a2 2 0 1 1 0 4H21a1.7 1.7 0 0 0-1.6 1z',
    slides: 'M3 4h18v12H3zM8 20h8M12 16v4', sheet: 'M6 2h9l5 5v15H6zM14 2v6h6M9 13h7M9 17h7', pdf: 'M6 2h9l5 5v15H6zM14 2v6h6M9 15l3 3 3-3M12 11v7',
    point: 'M9 11V5a2 2 0 1 1 4 0v5l4.5 1a2 2 0 0 1 1.5 2.3L18 19a3 3 0 0 1-3 2.5h-3.5a3 3 0 0 1-2.4-1.2L5.5 15a1.6 1.6 0 0 1 2.4-2l1.1 1',
    pen: 'M4 20l4-1 11-11a2.1 2.1 0 0 0-3-3L5 16zM14 7l3 3', hl: 'M9 14l-4 4v2h5l3-3M9 14l7-9 4 3-7 9zM9 14l4 3', eraser: 'M20 20H9l-5-5a2 2 0 0 1 0-3L13 3a2 2 0 0 1 3 0l5 5a2 2 0 0 1 0 3l-9 9M7 10l7 7',
    wand: 'M4 20L16 8M14 4l1 2 2 1-2 1-1 2-1-2-2-1 2-1zM19 11l.7 1.3L21 13l-1.3.7L19 15l-.7-1.3L17 13l1.3-.7z', spark: 'M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z',
    eye: 'M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z', undo: 'M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3', tidy: 'M4 4l7 7M11 5v6H5M20 14v6h-6M14 14h6v6',
    tools: 'M3 9h18v11H3zM8 9V6a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v3M3 14h18', chat: 'M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z', plus: 'M12 5v14M5 12h14',
    notes: 'M5 3h14v18H5zM9 8h6M9 12h6M9 16h4', big: 'M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7', fs: 'M8 3H3v5M16 3h5v5M8 21H3v-5M16 21h5v-5', book: 'M2 4h7a3 3 0 0 1 3 3v14a2 2 0 0 0-2-2H2zM22 4h-7a3 3 0 0 0-3 3v14a2 2 0 0 1 2-2h8z',
    user: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0', school: 'M3 10l9-6 9 6M5 10v9h14v-9M10 19v-5h4v5', out: 'M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10', home: 'M3 11l9-7 9 7M5 10v10h14V10',
    cal: 'M4 5h16v16H4zM4 10h16M8 3v4M16 3v4', play: 'M7 4l13 8-13 8z', two: 'M3 4h18v16H3zM12 4v16', fold: 'M14 6l6 6-6 6M4 4v16', reset: 'M3 12a9 9 0 1 0 3-6.7L3 8M3 3v5h5',
    layout: 'M3 4h18v16H3zM3 9h18M15 9v11', dim: 'M12 3v18M12 3a9 9 0 0 1 0 18M12 3a9 9 0 0 0 0 18', star: 'M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z',
    key: 'M3 6h18v12H3zM7 10h.01M11 10h.01M15 10h.01M7 14h10', more: 'M5 12h.01M12 12h.01M19 12h.01', pin: 'M12 17v5M8 3h8l-1 6 3 4H6l3-4z', inbox: 'M3 13h5l1 3h6l1-3h5M5 5h14l2 8v6H3v-6z',
    bars: 'M4 6h16v4H4zM4 14h7v4H4zM13 14h7v4h-7z', line: 'M2 12h20M6 9v6M12 9v6M18 9v6', grid: 'M4 4h16v16H4zM4 10h16M4 15h16M10 4v16M15 4v16', clock: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 7v5l3 2',
    aa: 'M3 19l5-13 5 13M5 14h6M15 19l3-8 3 8M16 16h4', teach: 'M3 5h18v11H3zM8 20l4-4 4 4M7 9h6', display: 'M3 4h18v12H3zM8 20h8M12 16v4M7 8h4', flag: 'M5 21V4h11l-2 4 2 4H5',
    half: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 3v18', lead: 'M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z', paint: 'M4 20h4l11-11-4-4L4 16zM13 7l4 4'
  };
  const icon = (n, cls) => `<span class="ic${cls ? ' ' + cls : ''}" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="${P[n] || P.more}"/></svg></span>`;
  window.MI = { icon };
  const qs = new URLSearchParams(location.search);
  const root = document.documentElement;
  let th = qs.get('theme'); if (!th) { try { th = localStorage.getItem('menus-theme'); } catch (e) { th = null; } }
  root.dataset.theme = th === 'dark' ? 'dark' : 'light';
  const setTheme = t => { root.dataset.theme = t; try { localStorage.setItem('menus-theme', t); } catch (e) { /* private */ } document.querySelectorAll('[data-theme-btn]').forEach(b => { b.innerHTML = icon(t === 'dark' ? 'sun' : 'moon'); b.title = t === 'dark' ? 'Light theme' : 'Dark theme'; }); };
  window.MI.setTheme = setTheme;
  window.addEventListener('message', e => { if (e.data && e.data.theme) setTheme(e.data.theme); if (e.data && e.data.scene) scene(e.data.scene); });
  const SLIDE = '<div class="band">Add and subtract any two fractions</div><p>I can add and subtract fractions with any denominators.</p><div class="foot">Grade 5 · WRM Year 6 · Autumn Block 3 · Step 6 · 5.NF.A.1</div>';
  const DECK = `<div class="dk-body"><div class="card"><i>For the class</i><b>In this lesson we will add and subtract fractions when the denominators are different.</b></div>
    <div class="kw"><i class="lbl" style="font-style:normal;margin:0">Key words</i><div><b>denominator</b><span>المقام</span>al-maqam<small>the bottom number: the equal parts in 1 whole</small></div>
    <div><b>common multiple</b><span>مضاعف مشترك</span>muda'af mushtarak<small>a number in both times tables: 12 is in the 4s and the 6s</small></div>
    <div><b>simplify</b><span>تبسيط</span>tabsit<small>divide the numerator and the denominator by the same number</small></div></div></div>`;
  function scene(s) {
    const all = [...document.querySelectorAll('.scene')];
    if (!all.length) return;
    if (!all.some(x => x.dataset.scene === s)) s = all[0].dataset.scene;
    all.forEach(x => x.classList.toggle('on', x.dataset.scene === s));
    document.querySelectorAll('[data-go]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.go === s)));
  }
  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-copy]').forEach(el => { el.innerHTML = document.querySelector(el.dataset.copy).innerHTML; });
    document.querySelectorAll('[data-i]').forEach(el => { el.outerHTML = icon(el.dataset.i, el.className); });
    document.querySelectorAll('.slide:empty').forEach(el => { el.innerHTML = SLIDE; });
    document.querySelectorAll('[data-deck]').forEach(el => { el.insertAdjacentHTML('beforeend', DECK); });
    if (qs.get('embed')) document.body.classList.add('embed');
    setTheme(root.dataset.theme);
    document.querySelectorAll('[data-theme-btn]').forEach(b => { b.onclick = () => setTheme(root.dataset.theme === 'dark' ? 'light' : 'dark'); });
    document.addEventListener('click', e => {
      const g = e.target.closest('[data-go]'); if (g) scene(g.dataset.go);
      const t = e.target.closest('.tg'); if (t) t.classList.toggle('on');
      const sb = e.target.closest('.seg button'); if (sb) sb.parentNode.querySelectorAll('button').forEach(b => b.classList.toggle('on', b === sb));
      const rt = e.target.closest('[data-rt]'); if (rt) { const box = rt.closest('[data-rtbox]'); box.querySelectorAll('[data-rt]').forEach(b => b.classList.toggle('on', b === rt)); box.querySelectorAll('[data-rp]').forEach(p => { p.hidden = p.dataset.rp !== rt.dataset.rt; }); }
    });
    scene(qs.get('scene') || '');
    document.body.classList.add('ready');
  });
})();
