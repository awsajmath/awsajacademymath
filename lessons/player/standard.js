/* The standard on every slide (Tim, 25 Dec: "make sure the standard is on the lesson slides and documents and introduction
   slide"; the lesson rows do not show it any more). The opening slide has a clear "Standard 3.MD.D.8" under the "I can" line,
   and every other slide has the code at the right end of its title bar. Both are drawn by CSS from a variable, so a slide's own
   words do not change (Show answer, Steps and the tools find a problem by its words).
   The code is LESSON.ccss; a lesson with no US standard of its own shows the nearest one ("Nearest standard"), from
   standards.json (lessons/_kit/build_std_index.js). */
(function () {
  'use strict';
  const L = window.LESSON, stage = document.getElementById('stage');
  if (window.AwsajStandard || !L || L.paper || !stage || !stage.querySelector('section[data-sec="Title"]')) return;
  const me = [...document.scripts].map(s => s.src).find(s => /\/player\/standard\.js/.test(s)) || '', DIR = me.replace(/standard\.js.*$/, '');
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\/[^/]*$/) || [])[1] || '';
  const codes = s => [...new Set((String(s || '').replace(/\([^)]*\)/g, ' ').match(/\b(?:K|[1-8])\.[A-Z]+\.[A-Z]\.\d+(?:\.[A-D])?/gi) || []))];
  const CSS = `
#stage .bar>small{margin-left:auto;padding-left:24px}
#stage .bar::after{content:var(--std);flex:none;margin-left:18px;padding:7px 14px;border-radius:8px;background:rgba(255,255,255,.94);color:#1A1614;font:700 22px/1.1 Lexend,sans-serif;white-space:nowrap}
#stage section[data-sec="Title"] .ican::after{content:var(--std-title);display:block;width:max-content;max-width:90%;margin:34px auto 0;padding:9px 22px;box-sizing:border-box;border:3px solid #1F5FA8;border-radius:12px;background:#fff;color:#174A85;font:700 32px/1.2 Lexend,sans-serif}`;
  const A = window.AwsajStandard = { codes: [], near: false };
  function show(list, near) {
    if (!list.length) return;
    A.codes = list; A.near = near;
    const bar = list.length > 2 ? list.slice(0, 2).join(' · ') + ' +' + (list.length - 2) : list.join(' · ');
    const st = document.createElement('style'); st.id = 'stdCss';
    st.textContent = `:root{--std:"${(near ? 'Nearest: ' : '') + bar}";--std-title:"${(near ? 'Nearest standard: ' : list.length > 1 ? 'Standards: ' : 'Standard: ') + list.join(', ')}"}` + CSS;
    document.head.appendChild(st);
    // the small line at the foot of the opening slide had the code as its last part: it is not said twice
    const m = stage.querySelector('section[data-sec="Title"] .meta');
    if (m && L.ccss && m.textContent.endsWith(' · ' + L.ccss)) m.textContent = m.textContent.slice(0, -(L.ccss.length + 3));
  }
  const own = codes(L.ccss);
  if (own.length) show(own, false);
  else if (DIR && slug) fetch(DIR + 'standards.json').then(r => (r.ok ? r.json() : {})).then(d => { const v = d[slug] || ''; show(codes(v), v[0] === '~'); }).catch(() => { });
})();
