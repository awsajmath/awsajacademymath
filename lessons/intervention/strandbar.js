/* The site top bar on the static Intervention pages (lessons/intervention/ and lessons/intervention/<strand>/), R06 A (Tim, 20 Dec).
   The same bar as the home app's top bar (index.html MaTopBar): A Elementary Math, My Teaching, Assessments, Number Fluency, the
   Grade level | Intervention switch (Intervention on), the 8 strand pills (this strand marked as the current page), More, A- A+,
   and the breadcrumb line "Home > Intervention > <strand>" under it. Plain JS (these pages have no React); the look is copied from
   MaTopBar's inline styles, so keep the two in step. Current page = black / ink ring with a gold underline (R09 A).
   Links into the home app set localStorage awsaj_route (the page the app opens), as number-fluency.html does.
   Loaded by pathway.js: window.AwsajStrandBar.mount({ root, up, slug }). */
(function () {
  'use strict';
  const IC = {"user":"<circle cx=\"12\" cy=\"8\" r=\"5\"/><path d=\"M20 21a8 8 0 0 0-16 0\"/>","check":"<circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"m16 9-5.5 5.5L8 12\"/>","down":"<path d=\"m6 9 6 6 6-6\"/>","dots":"<circle cx=\"12\" cy=\"5\" r=\"1\"/><circle cx=\"19\" cy=\"5\" r=\"1\"/><circle cx=\"5\" cy=\"5\" r=\"1\"/><circle cx=\"12\" cy=\"12\" r=\"1\"/><circle cx=\"19\" cy=\"12\" r=\"1\"/><circle cx=\"5\" cy=\"12\" r=\"1\"/><circle cx=\"12\" cy=\"19\" r=\"1\"/><circle cx=\"19\" cy=\"19\" r=\"1\"/><circle cx=\"5\" cy=\"19\" r=\"1\"/>","plusminus":"<path d=\"M12 3v14\"/><path d=\"M5 10h14\"/><path d=\"M5 21h14\"/>","times":"<path d=\"M18 6 6 18\"/><path d=\"m6 6 12 12\"/>","bars":"<rect width=\"18\" height=\"18\" x=\"3\" y=\"3\" rx=\"2\"/><path d=\"M21 9H3\"/><path d=\"M21 15H3\"/>","ruler":"<path d=\"M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z\"/><path d=\"m14.5 12.5 2-2\"/><path d=\"m11.5 9.5 2-2\"/><path d=\"m8.5 6.5 2-2\"/><path d=\"m17.5 15.5 2-2\"/>","shape":"<path d=\"M8.3 10a.7.7 0 0 1-.626-1.079L11.4 3a.7.7 0 0 1 1.198-.043L16.3 8.9a.7.7 0 0 1-.572 1.1Z\"/><rect x=\"3\" y=\"14\" width=\"7\" height=\"7\" rx=\"1\"/><circle cx=\"17.5\" cy=\"17.5\" r=\"3.5\"/>","chart":"<path d=\"M3 3v16a2 2 0 0 0 2 2h16\"/><path d=\"M18 17V9\"/><path d=\"M13 17V5\"/><path d=\"M8 17v-3\"/>","algebra":"<path d=\"M8 21s-4-3-4-9 4-9 4-9\"/><path d=\"M16 3s4 3 4 9-4 9-4 9\"/><line x1=\"15\" x2=\"9\" y1=\"9\" y2=\"15\"/><line x1=\"9\" x2=\"15\" y1=\"9\" y2=\"15\"/>","star":"<path d=\"M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z\"/>","bolt":"<path d=\"M15.914 4a1.5 1.5 0 00-2.474-1.561l-9 9A1.5 1.5 0 005.5 14h4.002a.5.5 0 01.471.666L8.086 20a1.5 1.5 0 002.475 1.56l9-9A1.5 1.5 0 0018.5 10h-3.997a.5.5 0 01-.472-.667z\"/>","flag":"<path d=\"M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.333 2q2 0 3.067-.8A1 1 0 0 1 20 4v10a1 1 0 0 1-.4.8A6 6 0 0 1 16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.528\"/>","teach":"<path d=\"M2 3h20\"/><path d=\"M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3\"/><path d=\"m7 21 5-5 5 5\"/>","nf":"<path d=\"M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z\"/>"};
  const svg = (n, s) => `<svg viewBox="0 0 24 24" width="${s || 20}" height="${s || 20}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex:none">${IC[n]}</svg>`;
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  // the same lists as index.html (MA_TOP_STRANDS, MA_STRAND_NAME, MA_PAGES)
  const STRANDS = [['counting-place-value', 'dots', 'Count'], ['addition-subtraction', 'plusminus', '+ and \u2212'], ['multiplication-division-operations', 'times', '\u00d7 and \u00f7'],
    ['fractions-decimals-percentages', 'bars', 'Fractions'], ['measurement', 'ruler', 'Measure'], ['geometry', 'shape', 'Shapes'], ['statistics-data', 'chart', 'Data'], ['operations-algebra', 'algebra', 'Algebra']];
  const NAME = { 'counting-place-value': 'Counting and Place Value', 'addition-subtraction': 'Addition and Subtraction', 'multiplication-division-operations': 'Multiplication and Division',
    'fractions-decimals-percentages': 'Fractions, Decimals and Percentages', 'measurement': 'Measurement', 'geometry': 'Geometry', 'statistics-data': 'Statistics and Data', 'operations-algebra': 'Operations and Algebra' };
  const PAGES = [['fluency', 'Fluency Up!', 'star'], ['boost', 'Power Up!', 'bolt'], ['assess', 'Assessments', 'check'], ['ccss', 'Standards', 'flag'], ['howto', 'How we teach', 'teach']];
  const STEPS = [0.85, 1, 1.15, 1.3, 1.45];
  const get = (k, d) => { try { const v = localStorage.getItem(k); return v == null ? d : v; } catch (e) { return d; } };
  const set = (k, v) => { try { localStorage.setItem(k, v); } catch (e) { } };
  const CSS = `
#maTop{position:sticky;top:0;z-index:900;background:var(--paper,#fff);border-bottom:1px solid var(--line,#E5DED1);padding:8px 28px;display:flex;align-items:center;gap:8px;flex-wrap:wrap;zoom:.9;
  font-family:"Archivo","Helvetica Neue",Helvetica,Arial,sans-serif;color:var(--ink,#1A1614);-webkit-font-smoothing:antialiased}
#maTop .sb-b{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:50px;padding:0 12px;border-radius:12px;border:1px solid var(--line-2,#D6CDBD);background:var(--paper,#fff);color:var(--ink,#1A1614);
  font-family:inherit;font-size:16px;font-weight:600;cursor:pointer;text-decoration:none;white-space:nowrap;line-height:1.15;box-sizing:border-box}
#maTop .sb-b.ma-cur{background:var(--ink,#1A1614);color:#FBF7EF;border-color:var(--ink,#1A1614)}
#maTop .sb-home{display:inline-flex;align-items:center;gap:8px;min-height:50px;padding:0 8px 0 0;border:0;background:transparent;color:var(--ink,#1A1614);font-size:19px;font-weight:800;text-decoration:none;white-space:nowrap}
#maTop .sb-home i{width:34px;height:34px;border-radius:9px;background:var(--ink,#1A1614);color:var(--yellow,#F6C96A);display:grid;place-items:center;font-size:18px;font-style:normal}
#maTop .ma-toppw{display:inline-flex;gap:4px;padding:3px;border:3px solid #6B4FBB;border-radius:14px;background:var(--paper,#fff)}
#maTop .ma-toppw button{flex:1 1 0;font-family:inherit;font-size:14.5px;font-weight:700;min-height:49px;padding:0 9px;border:0;border-radius:10px;cursor:pointer;white-space:nowrap;background:transparent;color:var(--ink,#1A1614)}
#maTop .ma-toppw button[aria-pressed=true]{background:#6B4FBB;color:#fff}
#maTop .ma-pills{display:inline-flex;gap:4px}
#maTop .sb-st{min-width:50px;height:50px;padding:0 2px;border-radius:10px;border:1px solid rgba(26,22,20,.3);display:inline-flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;text-decoration:none;box-sizing:border-box}
#maTop .sb-st span{font-size:12px;font-weight:800;line-height:1.05;white-space:nowrap}
#maTop .sb-st.ma-cur{border:3px solid var(--ink,#1A1614)}
#maTop .ma-tb{position:relative}
#maTop .ma-tb.ma-cur::after{content:"";position:absolute;left:50%;transform:translateX(-50%);bottom:-9px;width:calc(100% - 12px);min-width:24px;height:5px;border-radius:3px;background:var(--yellow,#F6C96A);box-shadow:0 0 0 1.5px var(--ink,#1A1614)}
#maTop .ma-tb:focus-visible,#maTop .sb-home:focus-visible,#maTop .ma-toppw button:focus-visible,#maTop .sb-ts button:focus-visible,#maTop .sb-menu a:focus-visible{outline:3px solid #1F4E8C;outline-offset:3px}
#maTop .sb-more{position:relative}
#maTop .sb-menu{position:absolute;top:calc(100% + 6px);left:0;z-index:950;min-width:260px;background:var(--paper,#fff);border:1px solid var(--line,#E5DED1);border-radius:14px;box-shadow:0 14px 40px rgba(20,16,12,.22);padding:6px}
#maTop .sb-menu[hidden]{display:none}
#maTop .sb-menu a{display:flex;align-items:center;gap:8px;width:100%;min-height:48px;padding:0 16px;border-radius:12px;color:var(--ink,#1A1614);text-decoration:none;font-size:17px;font-weight:600;box-sizing:border-box}
#maTop .sb-menu a:hover{background:var(--bg,#FBF7EF)}#maTop .sb-menu a.sb-pd{border-top:1px solid var(--line,#E5DED1);border-radius:0}
#maTop .sb-sp{flex:1 1 50px;min-width:50px;height:50px}
#maTop .sb-ts{display:inline-flex;gap:3px;margin-left:auto;align-items:center}
#maTop .sb-ts button{font-family:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace;min-width:52px;min-height:50px;font-weight:700;cursor:pointer;line-height:1;border:1px solid var(--line-2,#D6CDBD);background:var(--paper,#fff);color:var(--ink-2,#3B322A);border-radius:10px;padding:0 10px}
#maTop .sb-ts button:disabled{opacity:.35;cursor:default}#maTop .sb-ts .sb-rs{min-width:0;border:0;background:transparent;font-size:14px}
.ma-crumbs{background:var(--paper,#fff);border-bottom:3px solid var(--ink,#1A1614);padding:9px 28px;zoom:.9;font-family:"Archivo","Helvetica Neue",Helvetica,Arial,sans-serif}
.ma-crumbs ol{display:flex;flex-wrap:wrap;align-items:center;gap:4px 0;margin:0;padding:0;list-style:none;font-size:16px;font-weight:600;color:var(--ink,#1A1614)}
.ma-crumbs li{display:inline-flex;align-items:center}
.ma-crumbs li+li::before{content:"\\203A";margin:0 10px;color:var(--ink-3,#6B6158);font-weight:700;font-size:18px}
.ma-crumbs a{color:inherit;text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:2px;min-height:32px;display:inline-flex;align-items:center}
.ma-crumbs a:hover{color:#1F4E8C}.ma-crumbs a:focus-visible{outline:3px solid #1F4E8C;outline-offset:2px;border-radius:4px}
.ma-crumbs [aria-current]{font-weight:800}
@media (max-width:1440px){#maTop{padding-left:16px;padding-right:16px;gap:6px}}
@media (max-width:1580px){#maTop .sb-brand{display:none}#maTop [data-nav=track]>svg,#maTop [data-nav=assess]>svg,#maTop [data-nav=fluency]>svg{display:none}}
@media (max-width:1340px){#maTop .sb-b{padding:0 8px}}
@media (max-width:700px){#maTop .ma-toppw{flex:1 1 100%;order:5}#maTop .ma-toppw button{font-size:14px;padding:0 6px}}`;

  function mount(o) {
    const root = o.root || '', up = o.up || '', slug = o.slug || '';
    if (document.getElementById('maTop')) return;
    // the site's fonts (the all-strands page does not link them)
    if (![...document.querySelectorAll('link[rel=stylesheet]')].some(l => /home\/fonts\.css$/.test(l.getAttribute('href') || ''))) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = root + 'home/fonts.css'; document.head.appendChild(l); }
    if (!document.getElementById('sbCss')) { const st = document.createElement('style'); st.id = 'sbCss'; st.textContent = CSS; document.head.appendChild(st); }
    const home = root + 'index.html';
    // a link into the home app: the app opens the page kept in awsaj_route
    const rt = (r, label, extra) => `<a href="${home}" data-route='${r}' ${extra || ''}>${label}</a>`;
    const sc = id => (window.AwsajStrandCol || {})[id] || ['#8B7FC0', '#1A1614'];
    const pills = STRANDS.map(([id, icon, word]) => { const on = id === slug, c = sc(id);
      return `<a href="${up}${id}/" data-top-strand="${id}" class="ma-tb sb-st${on ? ' ma-cur' : ''}"${on ? ' aria-current="page"' : ''} aria-label="${esc(NAME[id])}" title="${esc(NAME[id])}" style="background:${c[0]};color:${c[1]}">${svg(icon, 20)}<span>${esc(word)}</span></a>`; }).join('');
    const bar = document.createElement('nav'); bar.id = 'maTop'; bar.setAttribute('aria-label', 'Main'); bar.dataset.strandBar = '1';
    bar.innerHTML =
      rt('null', '<i>E</i><span class="sb-brand">Elementary Math</span>', 'class="sb-home" data-nav="home" title="Home: all grades and pathways"') +
      rt('{"p":"track"}', svg('user') + 'My Teaching', 'class="ma-tb sb-b" data-nav="track" title="My Teaching: your groups, this week\'s lessons and what you taught"') +
      rt('{"p":"assess"}', svg('check') + 'Assessments', 'class="ma-tb sb-b" data-nav="assess" title="Assessments: every assessment, one page per grade and one per Intervention strand"') +
      `<a href="${root}number-fluency.html" data-nav="fluency" class="ma-tb sb-b" title="Number Fluency: 2 minutes a day of quick facts"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="#B8860B" style="flex:none">${IC.nf}</svg>Number Fluency</a>` +
      `<div role="group" aria-label="Pathway" class="ma-toppw"><button type="button" data-top-pathway="grade" aria-pressed="false" title="Show the Grade level pathway">Grade level</button><button type="button" data-top-pathway="intervention" aria-pressed="true" title="Show the Intervention pathway">Intervention</button></div>` +
      `<span class="ma-pills">${pills}</span>` +
      `<div class="sb-more"><button type="button" class="ma-tb sb-b" data-nav="school" aria-haspopup="menu" aria-expanded="false" title="More pages: Fluency Up!, Power Up!, Standards, How we teach, PD guides">More${svg('down', 18)}</button>` +
      `<div class="sb-menu" role="menu" aria-label="Whole school" hidden>${PAGES.map(([p, label, icon]) => rt(`{"p":"${p}"}`, svg(icon) + esc(label), `role="menuitem" data-page="${p}"`)).join('')}<a role="menuitem" class="sb-pd" href="${root}lessons/pd/" data-act="pd">${svg('teach')}PD guides</a></div></div>` +
      `<span class="sb-sp"></span><span class="sb-ts" title="Text size · remembered on this device"></span>`;
    const crumbs = document.createElement('nav'); crumbs.className = 'ma-crumbs'; crumbs.setAttribute('aria-label', 'You are here');
    crumbs.innerHTML = '<ol><li>' + rt('null', 'Home', 'data-crumb="home"') + '</li>' +
      (slug ? `<li><a href="${up}index.html" data-crumb="intervention" title="All 8 strands">Intervention</a></li><li><span aria-current="page">${esc(NAME[slug] || slug)}</span></li>` : '<li><span aria-current="page">Intervention</span></li>') + '</ol>';
    document.body.insertBefore(crumbs, document.body.firstChild); document.body.insertBefore(bar, crumbs);
    // links into the home app
    [bar, crumbs].forEach(n => n.querySelectorAll('[data-route]').forEach(a => a.addEventListener('click', () => { set('awsaj_route', a.getAttribute('data-route')); if (a.dataset.route === 'null') set('awsaj_pathway', 'intervention'); })));
    // the switch: Grade level opens the home page at the grade level lessons (as the home app's switch does from an inner page)
    bar.querySelector('[data-top-pathway=grade]').addEventListener('click', () => { set('awsaj_pathway', 'grade'); set('awsaj_route', 'null'); location.href = home; });
    bar.querySelector('[data-top-pathway=intervention]').addEventListener('click', () => { set('awsaj_pathway', 'intervention'); });
    // More
    const mb = bar.querySelector('[data-nav=school]'), menu = bar.querySelector('.sb-menu');
    const close = () => { menu.hidden = true; mb.setAttribute('aria-expanded', 'false'); };
    mb.addEventListener('click', () => { const o2 = menu.hidden; menu.hidden = !o2; mb.setAttribute('aria-expanded', String(o2));
      // it moves left when it would run off the right edge (the page is zoomed, so divide)
      if (o2) { menu.style.left = '0px'; const r = menu.getBoundingClientRect(), over = r.right + 8 - window.innerWidth; if (over > 0) menu.style.left = -over / (r.width / menu.offsetWidth || 1) + 'px'; } });
    document.addEventListener('pointerdown', e => { if (!menu.hidden && !bar.querySelector('.sb-more').contains(e.target)) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) { close(); mb.focus(); } });
    // A- / A+ : the site's text size (index.html TextSize: localStorage awsaj_textzoom, the page zoomed)
    // the search box fills the free room (Tim, 25 Dec: "Yes, on every page"): home/search.js
    { const sp = bar.querySelector('.sb-sp'), put = () => window.AwsajSearch && window.AwsajSearch.mount(sp); if (window.AwsajSearch) put(); else { const sc = document.createElement('script'); sc.src = root + 'home/search.js'; sc.onload = put; document.head.appendChild(sc); } }
    const ts = bar.querySelector('.sb-ts');
    const draw = () => {
      let z = parseFloat(get('awsaj_textzoom', '1')); if (STEPS.indexOf(z) < 0) z = 1; const i = STEPS.indexOf(z);
      document.body.style.zoom = z === 1 ? '' : String(z);
      ts.innerHTML = `<button type="button" data-z="-1" style="font-size:16px"${i <= 0 ? ' disabled' : ''} title="Smaller text · now ${Math.round(z * 100)}%">A\u2212</button>` +
        (z !== 1 ? `<button type="button" class="sb-rs" data-z="0" title="Reset text size">${Math.round(z * 100)}%</button>` : '') +
        `<button type="button" data-z="1" style="font-size:21px"${i >= STEPS.length - 1 ? ' disabled' : ''} title="Larger text · now ${Math.round(z * 100)}%">A+</button>`;
    };
    ts.addEventListener('click', e => { const b = e.target.closest('[data-z]'); if (!b || b.disabled) return;
      let z = parseFloat(get('awsaj_textzoom', '1')); if (STEPS.indexOf(z) < 0) z = 1; const d = +b.dataset.z;
      set('awsaj_textzoom', String(d === 0 ? 1 : STEPS[Math.max(0, Math.min(STEPS.length - 1, STEPS.indexOf(z) + d))])); draw(); });
    draw();
  }
  window.AwsajStrandBar = { mount };
})();
