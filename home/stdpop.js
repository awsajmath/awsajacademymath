/* Clickable standards (Tim 16 Dec, thread "Make standards and IXL links work in More resources", question 1: pop-up list +
   Standards link). Any element with data-std="<code>" (a CCSS code like 4.NF.B.3 or an EE code like M.EE.4.NF.2) opens a
   black pop-up under it: the code, its words, and every lesson tagged with it (this grade first, the other grades folded),
   each opening the lesson's slides, then "Open on the Standards page". data-std-grade: the grade the code is shown in;
   data-std-lesson: the lesson it is shown for (marked "this lesson").
   AwsajStd.chips(slug, grade): the lesson's STANDARDS chips (CCSS blue, EE purple, a hand-picked EE marked Nearest), as HTML
   to fill a [data-std-chips] box; AwsajStd.fill(root) fills every such box under root once the index is loaded.
   Data: home/std_index.json (lessons/_kit/build_std_index.js). Used by index.html (MaMoreRes) and
   lessons/intervention/pathway.js (the pathway's More resources), and by the Standards page link (#std=<code>). */
(function () {
  'use strict';
  if (window.AwsajStd) return;
  const me = document.currentScript && document.currentScript.src || '';
  const ROOT = me ? me.replace(/home\/stdpop\.js.*$/, '') : '';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const GO = ['PK', 'K', 'G1', 'G2', 'G3', 'G4', 'G5'];
  const GN = { PK: 'PK4', K: 'Kindergarten', G1: 'Grade 1', G2: 'Grade 2', G3: 'Grade 3', G4: 'Grade 4', G5: 'Grade 5' };
  const GC = { PK: ['#F2C8A0', '#1A1614'], K: ['#F6C96A', '#1A1614'], G1: ['#E86A5C', '#FFF7F3'], G2: ['#9AB88B', '#0F1C10'], G3: ['#7A9AC2', '#F3F7FB'], G4: ['#C291B8', '#FBF5FA'], G5: ['#8B7FC0', '#F5F3FB'] };
  const isEE = c => /^(M\.)?EE\./.test(c);
  const eeKey = c => (/^EE\./.test(c) ? 'M.' + c : c);
  const show = c => String(c).replace(/^M\./, '');
  // the grade a code belongs to: K.CC.A.1 -> K, 4.NF.B.3 -> G4, M.EE.4.NF.2 -> G4
  const gradeOf = c => { const m = String(c).replace(/^M\.EE\.|^EE\./, '').match(/^(K|\d)\./); return m ? (m[1] === 'K' ? 'K' : 'G' + m[1]) : ''; };
  let D = null, P = null;
  const load = () => P || (P = fetch(ROOT + 'home/std_index.json').then(r => (r.ok ? r.json() : null)).catch(() => null).then(d => (D = d)));

  function chips(slug, grade) {
    const t = D && D.t[slug]; if (!t) return '';
    const b = (c, cls, extra) => `<button type="button" class="mr-c std${cls}" data-std="${esc(c)}" data-std-grade="${esc(grade || '')}" data-std-lesson="${esc(slug)}" aria-haspopup="dialog" aria-expanded="false" title="${esc((isEE(c) ? D.ee[c] : D.cc[c]) || '')}">${esc(show(c))}${extra || ''}</button>`;
    return t[0].map(c => b(c, '')).join('') + t[1].map(c => b(c, ' ee')).join('') + t[2].map(c => b(c, ' ee near', ' <i>Nearest</i>')).join('') +
      (t[3] ? '<span class="mr-c std-none" title="The Essential Elements list has no close alternate for this lesson\'s math">No close EE</span>' : '');
  }
  // IXL (Q5): this skill (the best first), related skills (same standard, nearby grades) and prerequisite skills (lower grades, from the support lessons), big picture tiles
  // (Tim, 23 Dec: our own example of each skill, home/ixlpics.js) with the whole skill name; home/ixl_links.json (lessons/_kit/build_ixl_links.py)
  let X = null, XP = null;
  const loadX = () => XP || (XP = fetch(ROOT + 'home/ixl_links.json').then(r => (r.ok ? r.json() : null)).catch(() => null).then(d => pics().then(() => (X = d))));
  // the drawings (home/ixlpics.js), fetched the first time a More resources panel opens
  const pics = () => (window.AwsajIxlPics ? Promise.resolve() : new Promise(ok => { const s = document.createElement('script'); s.src = ROOT + 'home/ixlpics.js'; s.onload = s.onerror = ok; document.head.appendChild(s); })).then(() => window.AwsajIxlPics && window.AwsajIxlPics.load());
  const GT = { PK: 'PK', K: 'K', G1: 'G1', G2: 'G2', G3: 'G3', G4: 'G4', G5: 'G5' };
  function ixl(slug, grade) {
    const e = X && X.l[slug]; if (!e || !(e.c || e.r || e.p)) return '';
    const N = 4, tile = ([g, i], hidden) => { const k = (X.s[g] || [])[i]; if (!k || !window.AwsajIxlPics) return '';
      return window.AwsajIxlPics.tile({ u: `https://www.ixl.com/math/${X.g[g]}/${k[1]}`, n: k[0], g: GT[g], hidden, cls: 'ixl' + (hidden ? ' ixl-more' : ''), tip: `IXL practice (${GN[g] || g}): ${k[0]} - school subscription, students sign in as usual` }); };
    const list = xs => xs.map((x, n) => tile(x, n >= N)).join('');
    const box = (xs, label, col) => xs ? `<div class="mr-ixl"><div class="mr-l" style="color:${col}">${label} (${xs.length})</div><div class="px-g">${list(xs)}</div>` +
      (xs.length > N ? `<button type="button" class="ws-all" data-ixl-all="${xs.length}">show all ${xs.length}</button>` : '') + '</div>' : '';
    return box(e.c, 'IXL · THIS SKILL', '#1B7A3D') + box(e.r, 'IXL · RELATED', '#B26A00') + box(e.p, 'IXL · PREREQUISITE', '#6A1B9A');
  }
  function fill(root) {
    load().then(() => (root || document).querySelectorAll('[data-std-chips]').forEach(el => {
      const h = chips(el.dataset.stdChips, el.dataset.stdGrade); el.innerHTML = h; const g = el.closest('[data-std-group]'); if (g) g.hidden = !h; }));
    loadX().then(() => (root || document).querySelectorAll('[data-ixl-for]').forEach(el => {
      if (el.dataset.ixlDone === el.dataset.ixlFor) return; const h = ixl(el.dataset.ixlFor, el.dataset.ixlGrade);
      if (h) { el.innerHTML = h; el.dataset.ixlDone = el.dataset.ixlFor; el.hidden = false; } else el.hidden = !el.dataset.ixlKeep; }));
  }
  document.addEventListener('click', e => { const b = e.target.closest && e.target.closest('[data-ixl-all]'); if (!b) return; e.preventDefault();
    const box = b.parentNode, all = !box.classList.contains('ixl-all'); box.classList.toggle('ixl-all', all);
    box.querySelectorAll('.ixl-more').forEach(a => { a.hidden = !all; }); b.textContent = all ? 'show fewer' : 'show all ' + b.dataset.ixlAll; });

  // ---- the pop-up
  let pop = null, at = null;
  function close() { if (pop) { pop.remove(); pop = null; } if (at) { at.setAttribute('aria-expanded', 'false'); const a = at; at = null; return a; } return null; }
  // placed like the pathway's pop-ups (lessons/intervention/pathway.js place: under the sticky top bar, the page zoom measured)
  function place(b) {
    if (window.AwsajPathway && window.AwsajPathway.place) { window.AwsajPathway.place(pop, b); return; }
    const r = b.getBoundingClientRect(); pop.style.left = Math.max(8, r.left) + 'px'; pop.style.top = r.bottom + 6 + 'px';
  }
  function html(code, grade, slug) {
    const c = eeKey(code), ids = (D.by[c] || []).map(i => D.l[i]), word = (isEE(c) ? D.ee[c] : D.cc[c]) || '';
    const g0 = GO.includes(grade) ? grade : gradeOf(c) || (ids[0] || [])[1];
    const byG = {}; ids.forEach(l => { (byG[l[1]] = byG[l[1]] || []).push(l); });
    const line = l => { const col = GC[l[1]] || ['#ddd', '#111'], here = l[0] === slug;
      return `<a class="sp-l${here ? ' here' : ''}" href="${esc(ROOT + 'lessons/' + l[0] + '/#slides')}" target="_blank" rel="noopener"><b style="background:${col[0]};color:${col[1]}">${l[1] === 'PK' ? 'P' : l[1].replace('G', '')}</b><span>${esc(l[2])}${here ? ' · this lesson' : ''}</span>${here ? '' : '<u>▷ Slides</u>'}</a>`; };
    const grp = (g, open) => `<details class="sp-g"${open ? ' open' : ''}><summary>${esc(GN[g] || g)} · ${byG[g].length}</summary>${byG[g].map(line).join('')}</details>`;
    const mine = byG[g0] ? grp(g0, 1) : '', rest = GO.filter(g => g !== g0 && byG[g]).sort((a, z) => Math.abs(GO.indexOf(a) - GO.indexOf(g0)) - Math.abs(GO.indexOf(z) - GO.indexOf(g0)) || GO.indexOf(z) - GO.indexOf(a)).map(g => grp(g, 0)).join('');
    const sg = gradeOf(c) || g0;
    return `<div class="sp-h"><span class="sp-c">${esc(show(c))} · ${ids.length} lesson${ids.length === 1 ? '' : 's'}</span><button type="button" class="sp-x" data-sp-close aria-label="Close">×</button></div>` +
      (isEE(c) ? '<div class="sp-k">ESSENTIAL ELEMENT · SAME GRADE, REDUCED EXPECTATION</div>' : '') +
      (word ? `<div class="sp-t">${esc(word.replace(/\*/g, ''))}</div>` : '') +
      (ids.length ? mine + rest : '<p class="sp-t">No lesson is tagged with this code yet.</p>') +
      (sg && sg !== 'PK' ? `<a class="sp-more" href="${esc(ROOT + 'index.html#std=' + encodeURIComponent(c) + '&g=' + sg)}" data-sp-std="${esc(c)}" data-sp-g="${esc(sg)}">Open on the Standards page →</a>` : '');
  }
  function open(b) {
    const was = at; close(); if (was === b) return;
    load().then(() => {
      if (!D) return;
      pop = document.createElement('div'); pop.className = 'sp-pop'; pop.setAttribute('role', 'dialog'); pop.setAttribute('aria-label', 'Lessons tagged ' + show(b.dataset.std));
      pop.innerHTML = html(b.dataset.std, b.dataset.stdGrade, b.dataset.stdLesson); document.body.appendChild(pop); place(b);
      at = b; b.setAttribute('aria-expanded', 'true');
      pop.addEventListener('toggle', () => place(b), true);
    });
  }
  // in the home app the Standards page opens in place; elsewhere the link opens the home app on it
  function goStd(code, g) {
    try { localStorage.setItem('awsaj_grade_sub_' + g, JSON.stringify('ccss')); } catch (e) { }
    window.__awsajStdGo = code;
    if (typeof window.__goto === 'function') { window.__goto({ g }); window.dispatchEvent(new CustomEvent('awsaj-std-go', { detail: code })); seek(); return true; }
    return false;
  }
  // scroll the Standards page to the code's row (the app draws it a moment later)
  function seek() {
    const code = window.__awsajStdGo; if (!code) return; let n = 0;
    const t = setInterval(() => {
      const el = document.querySelector(`[data-std-row="${CSS.escape(code)}"]`) || [...document.querySelectorAll('[data-std-row]')].find(x => x.dataset.stdRow === code);
      if (el) { clearInterval(t); window.__awsajStdGo = null; if (el.tagName === 'DETAILS') el.open = true; const d = el.closest('details'); if (d) d.open = true;
        el.scrollIntoView({ block: 'center' }); el.classList.add('sp-flash'); setTimeout(() => el.classList.remove('sp-flash'), 2400); }
      else if (++n > 60) clearInterval(t);
    }, 150);
  }
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('[data-std]');
    if (b && !(pop && pop.contains(b))) { e.preventDefault(); e.stopPropagation(); open(b); return; }
    if (!pop) return;
    const m = e.target.closest && e.target.closest('[data-sp-std]');
    if (m && goStd(m.dataset.spStd, m.dataset.spG)) { e.preventDefault(); close(); return; }
    if (e.target.closest && e.target.closest('[data-sp-close]')) { const a = close(); if (a) a.focus({ preventScroll: true }); return; }
    if (!pop.contains(e.target)) close();
  }, true);
  window.addEventListener('keydown', e => { if (e.key === 'Escape' && pop) { e.stopPropagation(); const a = close(); if (a) a.focus({ preventScroll: true }); } }, true);
  window.addEventListener('scroll', () => { if (pop && at) place(at); }, { passive: true });
  // index.html#std=<code>&g=<grade>: open the home app on that grade's Standards page at the code
  const hm = location.hash.match(/(?:^#|&)std=([^&]+)&g=(\w+)/);
  if (hm && /(^|\/)(index\.html)?$/.test(location.pathname)) {
    const code = decodeURIComponent(hm[1]), g = hm[2];
    try { sessionStorage.setItem('awsajBack', '1'); localStorage.setItem('awsaj_route', JSON.stringify({ g })); localStorage.setItem('awsaj_grade_sub_' + g, JSON.stringify('ccss')); } catch (e) { }
    window.__awsajStdGo = code; history.replaceState(null, '', location.pathname + location.search);
    window.addEventListener('load', seek);
  }
  // the Standards page counts (home/std_counts.json, lessons/_kit/build_ws_extra.js): {code: [lessons, IXL, MW4K]}
  let N = null, NP = null;
  const data = () => D;   // the index once load() is done (home/pacing.js: every lesson with a standard)
  const counts = () => NP || (NP = fetch(ROOT + 'home/std_counts.json').then(r => (r.ok ? r.json() : {})).catch(() => ({})).then(d => (N = d)));
  const count = c => (N && N[eeKey(c)]) || null;
  window.AwsajStd = { load, data, chips, fill, ixl, loadX, gradeOf, close, counts, count };
  load();
})();
