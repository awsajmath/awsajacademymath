/* Resources button (M20, Tim 11 Dec, option A; mockup /mnt/project-files/m-jobs/m19-21/round2/M20-A-*.png).
   A blue "Resources" button with a paperclip, next to Print in the top bar. It opens the same items as the paperclip
   on the pacing page, for this lesson:
     White Rose: teach the lesson (video, guide, slides, PPT, lesson), pupil practice (sheet, display, answers,
     true or false), assistant pre-teach; More practice (Twinkl search, MW4K sheets, IXL); For me (PD videos, standards).
   The data is one small file per lesson, lessons/player/res/<slug>.json, made by lessons/_kit/build_lesson_res.js from
   the pacing page's own data, so both places list the same files. It is fetched the first time the button is pressed.
   IXL skills and MW4K sheets are big picture tiles, 3 across (Tim, 23 Dec, look A): our own example of each IXL skill
   (home/ixlpics.js, never a picture of IXL's), and the sheet's first page, live from Google Drive.
   Every link opens in a new tab, except the MW4K sheets: they open in this player (lessons/sheet/). Loaded by nav.js. */
(function () {
  'use strict';
  if (window.AwsajRes) return;
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : '../player/';
  const slug = (location.pathname.match(/\/lessons\/([^/]+)\/(?:index\.html)?$/) || [])[1] || '';
  const $ = id => document.getElementById(id);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const LU = n => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
  const CSS = `
#navbar .nb-res{background:#fff;color:#1f4e8c;border:2px solid #1f4e8c;margin-left:auto;margin-right:10px}
#navbar .nb-res:hover{background:#eef4fc}#navbar .nb-res.on{background:#1f4e8c;color:#fff;border-color:#fff}
@media (max-width:1100px){#navbar .nb-res .rl{display:none}#navbar .nb-res{padding:0 12px}}
#navbar .nb-res ~ .nb-print,#navbar .nb-res ~ #stChip{margin-left:0}
html.aplus #aphdr #apRes{color:#1f4e8c;border-color:#1f4e8c}html.aplus #aphdr #apRes.on{background:#1f4e8c;color:#fff}html.aplus[data-theme=dark] #aphdr #apRes{color:#a9c8ff;border-color:#a9c8ff}html.aplus[data-theme=dark] #aphdr #apRes.on{background:#a9c8ff;color:#0B0F13}
@media (max-width:1240px){html.aplus #aphdr #apRes .bl{display:none}}
/* the Stations timer chip grows when it runs: Resources shows its paperclip only, so the lesson title still fits */
html.aplus #aphdr:has(#stChip:not([data-st=off])) #apRes .bl{display:none}html.aplus #aphdr:has(#stChip:not([data-st=off])) #apRes{min-width:56px;padding-left:10px;padding-right:10px}
#navbar:has(#stChip:not([data-st=off])) .nb-res .rl{display:none}
#navResBox{position:fixed;top:62px;right:16px;width:min(880px,calc(100vw - 24px));max-height:calc(100vh - 150px);overflow:auto;z-index:9700;
 background:#fff;border-radius:16px;box-shadow:0 18px 50px rgba(0,0,0,.45);display:none;font:16px Lexend,'Segoe UI',sans-serif;color:#1a1614}
#navResBox.open{display:block}
#navResBox .rh{position:sticky;top:0;display:flex;align-items:center;gap:10px;background:#1c1a18;color:#fff;padding:14px 16px;font-weight:800;font-size:20px;border-radius:16px 16px 0 0}
#navResBox .rh .lu{width:22px;height:22px}#navResBox .rx{margin-left:auto;width:44px;height:44px;border-radius:10px;border:0;background:#3a3633;color:#fff;font-size:22px;cursor:pointer}
#navResBox .rb{padding:6px 16px 16px}#navResBox .rsub{color:#6b6157;font-size:13px;margin:8px 0 0}
#navResBox .rg{margin-top:12px}#navResBox .rt{font-size:12.5px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px}
#navResBox .rs{display:flex;flex-wrap:wrap;gap:7px}
#navResBox .ra{display:inline-flex;align-items:center;gap:6px;min-height:44px;box-sizing:border-box;border:2px solid #cfd6e3;background:#f6f8fc;border-radius:10px;padding:6px 12px;font-weight:700;font-size:15px;color:#1a1614;text-decoration:none}
#navResBox .ra:hover{border-color:#1f4e8c;background:#eef4fc}#navResBox .ra.star{background:#1565C0;border-color:#1565C0;color:#fff}
#navResBox .ra small{font-weight:500;color:#6b6157;font-size:12.5px}
#navResBox .rnote{border:2px dashed #cfd6e3;border-radius:10px;padding:8px 10px;font-size:14px;color:#4a4038;margin-top:8px}
#navResBox .px-g{grid-template-columns:repeat(3,minmax(0,1fr))}@media (max-width:640px){#navResBox .px-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
#navResBox .rall{margin-top:8px;min-height:44px;border:2px solid #cfd6e3;background:#fff;color:#1a1614;border-radius:10px;padding:6px 14px;font:700 15px Lexend,'Segoe UI',sans-serif;cursor:pointer}#navResBox .rall:hover{border-color:#1f4e8c}`;
  const GROUPS = [['teach', 'White Rose: teach the lesson', '#1565C0'], ['practise', 'White Rose: student practice', '#00838F'], ['ta', 'Assistant pre-teach', '#6A1B9A'], ['extra', 'White Rose: extra', '#8A7F6D']];
  // shorter, plain names for the White Rose chips
  const NICE = { '▶ VIDEO': '▶ Video', GUIDE: '★ Guide', SLIDES: 'Slides', PPT: 'PPT', LESSON: 'Lesson', SHEET: 'Sheet', DISPLAY: 'Display', ANSWERS: 'Answers', 'T/F': 'True or false', 'PRE-TEACH': 'Pre-teach', 'TA SHEET': 'Assistant sheet', 'TA ANS': 'Assistant answers' };
  const nice = l => NICE[l] || (l.charAt(0) + l.slice(1).toLowerCase());
  const a = (u, label, title, cls) => `<a class="ra${cls ? ' ' + cls : ''}" href="${esc(u)}" target="_blank" rel="noopener noreferrer" title="${esc(title || '')}">${label}</a>`;

  // an MW4K sheet opens in the player (lessons/sheet/), so the pens and tools work on it; Back returns to this slide (Tim, 23 Dec)
  const sheetUrl = s => { const i = (/\/d\/([^/?#]+)/.exec(s.u) || [])[1]; return i ? DIR + '../sheet/?' + new URLSearchParams({ id: i, t: s.n, g: s.g || '', from: slug }) : s.u; };

  const thumb = s => { const i = (/\/d\/([^/?#]+)/.exec(s.u) || [])[1]; return i ? `https://drive.google.com/thumbnail?id=${i}&sz=w700` : ''; };
  // the IXL skills of this lesson: [[key, [{n, u, g}]]], this skill first (home/ixl_links.json; the lesson's own file when it is not there)
  let X = null;
  function ixlOf(e) {
    const l = X && X.l[slug], own = (e.ixl || []).filter(x => !/^Search IXL/.test(x.n));
    if (!l) return own.length ? [['c', own]] : [];
    return ['c', 'r', 'p'].map(k => [k, (l[k] || []).map(([g, i]) => { const q = (X.s[g] || [])[i]; return q && { n: q[0], u: `https://www.ixl.com/math/${X.g[g]}/${q[1]}`, g }; }).filter(Boolean)]).filter(x => x[1].length);
  }
  const KIND = { c: ['this skill', '#2E7D32'], r: ['related skills', '#B26A00'], p: ['skills before this one', '#6A1B9A'] };
  // one group of tiles: the first 3, then "Show all"
  const tiles = (head, k, xs, one) => `<div class="rg"><div class="rt" style="color:${KIND[k][1]}">${head}: ${KIND[k][0]} (${xs.length})</div><div class="px-g">${xs.map((x, i) => one(x, i > 2)).join('')}</div>` +
    (xs.length > 3 ? `<button type="button" class="rall" data-all="${xs.length}">Show all ${xs.length}</button>` : '') + '</div>';

  function html(e) {
    let h = '';
    if (e.wrb) h += `<div class="rsub">${esc(e.wrb)}</div>`;
    const by = {}; (e.wr || []).forEach(f => (by[f.g] = by[f.g] || []).push(f));
    GROUPS.forEach(([g, t, c]) => { const xs = by[g]; if (!xs || !xs.length) return;
      h += `<div class="rg"><div class="rt" style="color:${c}">${t}</div><div class="rs">${xs.map(f => a(f.u, esc(nice(f.l)), f.n, f.s ? 'star' : '')).join('')}</div></div>`; });
    if ((e.own || []).length) h += `<div class="rg"><div class="rt" style="color:#1565C0">This lesson's own files</div><div class="rs">${e.own.map(f => a(f.u, esc(f.l), f.n, f.s ? 'star' : '')).join('')}</div></div>`;
    if (!(e.wr || []).length && !(e.own || []).length) h += `<div class="rnote">White Rose has no file for this lesson (it is a CCSS lesson made for this site). Use the practice links below.</div>`;
    const ws = e.ws || {}, P = window.AwsajIxlPics, xl = P ? ixlOf(e) : [], srch = (e.ixl || []).filter(x => !P || (!xl.length && /^Search IXL/.test(x.n))).slice(0, 3);
    h += `<div class="rg"><div class="rt" style="color:#2E7D32">More practice</div><div class="rs">` +
      a(e.tw, 'Twinkl', 'Search Twinkl for this lesson topic (school sign-in)') +
      srch.map(x => a(x.u, 'IXL <small>' + esc(x.n.replace(/^Search IXL: /, 'search')) + '</small>', x.n)).join('') + `</div></div>`;
    xl.forEach(([k, xs]) => { h += tiles('IXL', k, xs, (x, hidden) => P.tile({ u: x.u, n: x.n, g: x.g, hidden, tip: 'IXL: ' + x.n + ' (school sign-in)' })); });
    ['c', 'r', 'p'].forEach(k => { const xs = ws[k] || []; if (!xs.length) return;
      h += P ? tiles('MW4K sheets', k, xs, (s, hidden) => P.tile({ u: sheetUrl(s), p: thumb(s), n: s.n, g: s.g, hidden, here: 1 }))
        : `<div class="rg"><div class="rt" style="color:${KIND[k][1]}">MW4K sheets: ${KIND[k][0]}</div><div class="rs">${xs.map(s => `<a class="ra" href="${esc(sheetUrl(s))}">${esc(s.n)}</a>`).join('')}</div></div>`; });
    const pd = e.pd || [], std = e.std || [];
    if (pd.length || std.length) h += `<div class="rg"><div class="rt" style="color:#8A7F6D">For me</div><div class="rs">` +
      pd.map(p => a(p.u, '▶ ' + esc(p.l.charAt(0) + p.l.slice(1).toLowerCase()), p.n)).join('') +
      (std.length ? `<span class="ra" title="${esc(std.map(s => s.c + ': ' + s.t).join('\n'))}">Standards <small>${esc(std.map(s => s.c).join(', '))}</small></span>` : '') + `</div></div>`;
    return h;
  }

  let data = null, box, btn;
  function load() {
    if (data) return Promise.resolve(data);
    return fetch(DIR + 'res/' + encodeURIComponent(slug) + '.json').then(r => r.ok ? r.json() : null).catch(() => null).then(d => Promise.all([pics(), links()]).then(() => (data = d)));
  }
  // the drawings and the IXL list, the first time the panel opens
  const HOME = DIR + '../../home/';
  const links = () => fetch(HOME + 'ixl_links.json').then(r => r.ok ? r.json() : null).catch(() => null).then(d => { X = d; });
  const pics = () => (window.AwsajIxlPics ? Promise.resolve() : new Promise(ok => { const s = document.createElement('script'); s.src = HOME + 'ixlpics.js'; s.onload = s.onerror = ok; document.head.appendChild(s); })).then(() => window.AwsajIxlPics && window.AwsajIxlPics.load());
  function close() { if (box) box.classList.remove('open'); document.querySelectorAll('.res-btn').forEach(b => b.classList.remove('on')); }
  function open() {
    box.innerHTML = `<div class="rh">${LU('paperclip')} Resources for this lesson<button type="button" class="rx" aria-label="Close">✕</button></div><div class="rb"><div class="rsub">Loading…</div></div>`;
    box.classList.add('open'); document.querySelectorAll('.res-btn').forEach(b => b.classList.add('on'));
    box.querySelector('.rx').onclick = close;
    load().then(d => {
      const b = box.querySelector('.rb'); if (!b) return;
      b.innerHTML = d ? html(d) : '<div class="rnote">No resources were found for this lesson.</div>';
b.onclick = ev => { const w = ev.target.closest('[data-all]'); if (!w) return; const on = w.classList.toggle('on');
        w.parentNode.querySelectorAll('.px-t').forEach((t, i) => { t.hidden = !on && i > 2; }); w.textContent = on ? 'Show fewer' : 'Show all ' + w.dataset.all; };
    });
  }
  let bound = false;
  function toggle(e) { e.stopPropagation(); if (box.classList.contains('open')) close(); else { if (window.AwsajNav && window.AwsajNav.closeAll) window.AwsajNav.closeAll(); open(); } }
  // a Resources button next to each Print: the classic top bar (#navPrint) and the A+ header (#apHdrPrint, aplus.js,
  // which is built a moment later, so this looks again for a few seconds)
  function place() {
    if (!slug) return true;
    if (!bound) {
      const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
      document.body.insertAdjacentHTML('beforeend', '<div id="navResBox" class="navpop" role="dialog" aria-label="Resources"></div>');
      box = $('navResBox'); bound = true;
      document.addEventListener('pointerdown', e => { if (box.classList.contains('open') && !box.contains(e.target) && !e.target.closest('.res-btn')) close(); }, true);
      window.addEventListener('keydown', e => {
        const t = e.target; if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return;
        if (e.key === 'Escape' && box.classList.contains('open') && !document.querySelector('.ah')) { e.stopImmediatePropagation(); close(); }
      }, true);
    }
    const tip = 'Resources: White Rose files, pre-teach, Twinkl, MW4K, IXL, PD videos';
    const np = $('navPrint');
    if (np && !$('navRes')) {
      np.insertAdjacentHTML('beforebegin', `<button id="navRes" class="nb nb-res res-btn" title="${tip}" aria-haspopup="true"><span class="ni">${LU('paperclip')}</span><span class="rl">Resources</span></button>`);
      $('navRes').onclick = toggle; np.addEventListener('click', close); const toc = $('navToc'); if (toc) toc.addEventListener('click', close);
    }
    const ap = $('apHdrPrint');
    if (ap && !$('apRes')) {
      ap.insertAdjacentHTML('beforebegin', `<button id="apRes" class="ap-btn res-btn" title="${tip}" aria-haspopup="true">${LU('paperclip')}<span class="bl">Resources</span></button>`);
      $('apRes').onclick = toggle; ap.addEventListener('click', close);
    }
    btn = document.querySelector('.res-btn:not([hidden])');
    return !!ap;
  }
  function init() {
    let n = 0; if (place()) return;
    const t = setInterval(() => { if (place() || ++n > 30) clearInterval(t); }, 300);
  }
  window.AwsajRes = { open: () => { place(); if (box) open(); }, close, html };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
