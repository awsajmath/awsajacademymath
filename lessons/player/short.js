/* Short lesson (Tim, 12 Dec; mockups /mnt/project-files/large/L8/split/: PROPOSAL.md with its Update, short-lesson-split-
   options.png, assistant-pack.png, teacher-short-path.png). The full lesson is never changed: Short is a view of it.
   Two parts, 20 minutes each at most, run one after the other (one adult) or side by side (the teacher and the
   instructional assistant swap groups):
     - REVIEW: run by the instructional assistant at a table with no board (folded stand-up pages), or by the teacher.
     - TEACHING: the teacher at the board, the same rule in every lesson: Title, Learn, I Do 1-2, We Do 1-3, You Do 1,
       Exit ticket (9 slides in most lessons), timed Learn + I Do 6, We Do 7, You Do 1 4, Exit 3. Show all = the full lesson.
   Review options (a saved setting on this device; A is the default):
     A Review + Teach: warm-up 8 + yesterday's practice 12 (the previous lesson's You Do problems, a day late). The You Do
       problems not reached and Extra Practice go home.
     B Get ready + Teach: warm-up 8 + this lesson's Check slides 6 + 1 or 2 problems from the ladder rung 2 grades below 6.
     C Mixed: warm-up 5 + yesterday's You Do 10 + one Get ready box 5.
     D Teach + Practice (same day): teaching first (with a 3 minute warm-up), then today's You Do 2-4, Extra Practice and
       the exit ticket. Best one after the other, not as a swap.
   Each option's resources can be switched off (saved too). Print (nav.js) then offers the short set: the teaching slides,
   the folded assistant pages for the review part, and the student sheets (the lesson's own sheet pages; yesterday's
   practice: the previous lesson's sheet You Do page).
   Folded assistant page (A4, one fold): the top half prints upside down and faces the students when the page stands on
   the table (the problem's slide, large); the bottom half is the adult's: the big blue circled number, the lesson's Class
   echo lines (Say, Then; answers bold green), the answer. A key skill / why line per problem comes later: the optional file
   lessons/_kit/assistant/<slug>.json {"slug": ..., "lines": {"<problem key, e.g. youdo-3>": "Key skill: ... Why: ..."}}
   (listed in lessons/_kit/assistant/index.json, made by lessons/_kit/short_data.py). No file, no line: nothing shows.
   Data: lessons/player/shortprev.json (the lesson before, per pacing and for the pathway) and lessons/player/ladders.json
   (prerequisite rungs), both made by lessons/_kit/short_data.py. Pacing: awsajAssess:pace; pathway: ?pw= / #pw= or
   localStorage awsaj_pathway (as seqbar.js). Saved: localStorage awsajShort. Opened by the Lesson menu's "Short lesson"
   (aplus.js), by #short on the address (the old Group view, group.html, sends teachers here) and by the Short chip.
   API: window.AwsajShort = { on, open, close, setOn, setOpt, opt, pos, plan, printRows, setPrint, print, keep } */
(function () {
  'use strict';
  if (window.AwsajShort) return;
  const P = window.AwsajPlayer;
  if (!P || !P.slides || !P.nav) return;
  const L = window.LESSON || {};
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : new URL('../player/', location.href).href;
  const LESSONS = new URL('../', DIR).href;                      // .../lessons/
  const SLUG = (location.pathname.match(/\/lessons\/([^/]+)\/(?:index\.html)?$/) || [])[1] || '';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const LU = n => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
  const toast = t => { try { P.nav.toast(t); } catch (e) { } };

  /* ------------------------------------------------------------------ the saved setting */
  const KEY = 'awsajShort';
  const OPTS = {
    A: { name: 'Review + Teach', tag: 'Default', line: 'Review looks back: the warm-up, then yesterday\'s practice. Teach is today\'s short lesson.',
      res: [['warm', 'Warm-up', 8], ['yday', 'Yesterday\'s practice', 12], ['home', 'Homework: You Do not reached + Extra Practice', 0]] },
    B: { name: 'Get ready + Teach', line: 'Review looks down the ladder: the warm-up, the Check slides and 2 problems from 2 grades below.',
      res: [['warm', 'Warm-up', 8], ['check', 'Check slides', 6], ['ladder', 'Get ready: 2 problems from 2 grades below', 6], ['home', 'Homework: You Do not reached + Extra Practice', 0]] },
    C: { name: 'Mixed', line: 'Review does a bit of both: the warm-up, yesterday\'s practice and one Get ready box.',
      res: [['warm', 'Warm-up', 5], ['yday', 'Yesterday\'s practice', 10], ['ladder1', 'Get ready: 1 problem from 2 grades below', 5], ['home', 'Homework: You Do not reached + Extra Practice', 0]] },
    D: { name: 'Teach + Practice (same day)', line: 'Teach first, then practise today\'s lesson: You Do 2-4, Extra Practice, the exit ticket.',
      note: 'Best one after the other, not as a swap: in a swap, one group would practise before it is taught.',
      res: [['warm3', 'Warm-up (3 min, at the start)', 3], ['youdo', 'You Do 2-4', 10], ['xp', 'Extra Practice', 6], ['exit', 'Exit ticket', 4]] }
  };
  const rd = () => { try { return JSON.parse(localStorage.getItem(KEY) || 'null') || {}; } catch (e) { return {}; } };
  let S = (() => { const s = rd(); return { on: !!s.on, opt: OPTS[s.opt] ? s.opt : 'A', res: s.res && typeof s.res === 'object' ? s.res : {},
    print: Object.assign({ slides: true, fold: true, sheets: true }, s.print || {}) }; })();
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } };
  const resOn = (o, k) => !(S.res[o] && S.res[o][k] === false);

  /* ------------------------------------------------------------------ a lesson's parts and problems */
  const isXp = s => /^Extra Practice/i.test(s.bar);
  const num = k => +((k.match(/-(\d+)$/) || [])[1] || 0);
  // [{sec, bar, el}] -> the slide indexes of each part
  function classify(list) {
    const ix = (f) => list.map((s, i) => i).filter(i => f(list[i]));
    const first = f => { const a = ix(f); return a.length ? a[0] : null; };
    return {
      title: first(s => s.sec === 'Title'),
      warm: first(s => s.sec === 'Warm-up' && !/answers/i.test(s.bar)), warmA: first(s => s.sec === 'Warm-up' && /answers/i.test(s.bar)),
      check: first(s => s.sec === 'Check' && !/answers/i.test(s.bar)), checkA: first(s => s.sec === 'Check' && /answers/i.test(s.bar)),
      learn: ix(s => s.sec === 'Learn'),
      ido: ix(s => s.sec === 'I Do' && !isXp(s)),
      wedo: ix(s => s.sec === 'We Do' && !isXp(s)),
      youdo: ix(s => s.sec === 'You Do' && !isXp(s) && !/answers/i.test(s.bar) && !s.el.querySelector('.ylist')),
      exit: ix(s => s.sec === 'Exit' && !isXp(s)),
      xp: ix(s => isXp(s))
    };
  }
  const barOf = el => (($('.bar span', el) || {}).textContent || '').trim();
  const slideName = s => s.sec === 'Title' ? 'Title' : s.bar === 'Let\'s learn' || s.bar === 'Let’s learn' ? 'Learn' : (s.bar || s.sec).replace(/^Check: .*/, 'Check');
  // a slide shown outside the player (a thumbnail, the board view, print) has no fit-to-slide: content taller than the
  // slide is scaled down to fit, as the player does (player.js fitSlide)
  const FIT = "function shFit(r){(r||document).querySelectorAll('section').forEach(function(s){if(s.dataset.shfit)return;s.dataset.shfit=1;var t=s.getBoundingClientRect(),k0=t.height/900||1,m=0;[].forEach.call(s.children,function(e){if(e.tagName==='STYLE'||getComputedStyle(e).position==='absolute')return;var r=e.getBoundingClientRect();if(r.height)m=Math.max(m,(r.bottom-t.top)/k0);});if(m>895){var w=document.createElement('div');w.style.zoom=Math.max(.4,885/m);[].slice.call(s.childNodes).filter(function(n){return n.nodeType!==1||(n.tagName!=='STYLE'&&getComputedStyle(n).position!=='absolute');}).forEach(function(n){w.appendChild(n);});s.appendChild(w);}});}";
  // the teaching part: Title, Learn, I Do 1-2, We Do 1-3, You Do 1, Exit (D: the warm-up instead of the exit ticket)
  function teachPlan(C, opt) {
    const segs = [];
    const lead = [C.title, ...C.learn, ...C.ido.slice(0, 2)].filter(x => x != null);
    if (opt === 'D' && C.warm != null && resOn('D', 'warm3')) segs.push({ name: 'Warm-up', min: 3, idx: [C.warm] });
    segs.push({ name: 'Learn + I Do', min: 6, idx: lead });
    segs.push({ name: 'We Do', min: 7, idx: C.wedo.slice(0, 3) });
    if (C.youdo.length) segs.push({ name: 'You Do 1', min: 4, idx: [C.youdo[0]] });
    if (opt !== 'D' && C.exit.length) segs.push({ name: 'Exit ticket', min: 3, idx: [C.exit[0]] });
    const idx = [...new Set(segs.flatMap(s => s.idx))].sort((a, b) => a - b);
    return { segs: segs.filter(s => s.idx.length), idx };
  }

  /* ------------------------------------------------------------------ the live deck: the short path on the board */
  const live = () => P.slides.map(el => ({ sec: el.dataset.sec || '', bar: barOf(el), el }));
  let LIVE = null, KEEP = new Set(), SEGS = [];
  function compute() {
    LIVE = classify(live());
    const t = teachPlan(LIVE, S.opt); KEEP = new Set(t.idx); SEGS = t.segs;
  }
  function apply(jump) {
    compute();
    const on = S.on && KEEP.size > 1;
    P.skip(on ? (i => !KEEP.has(i)) : null);
    document.documentElement.classList.toggle('short-on', on);
    if (on && jump !== false && P.nav.mode() === 'slides' && !KEEP.has(P.nav.cur())) P.nav.go(Math.min(...KEEP));
    chip();
    try { window.AwsajAplus && window.AwsajAplus.renderPos && window.AwsajAplus.renderPos(); } catch (e) { }
    try { window.AwsajNav && window.AwsajNav.render && window.AwsajNav.render(); } catch (e) { }
  }
  const pos = () => { const k = [...KEEP].sort((a, b) => a - b), i = k.indexOf(P.nav.cur()); return (i >= 0 ? i + 1 : '·') + ' / ' + k.length; };
  const segOf = i => SEGS.find(s => s.idx.includes(i));

  /* ------------------------------------------------------------------ fetching other lessons (and this one, untouched) */
  const cache = {};
  const json = u => fetch(u).then(r => r.ok ? r.json() : null).catch(() => null);
  let PREV = null, LAD = null, ASSIST = null;
  const prevMap = () => PREV || (PREV = json(DIR + 'shortprev.json'));
  const ladMap = () => LAD || (LAD = json(DIR + 'ladders.json'));
  const assistIndex = () => ASSIST || (ASSIST = json(LESSONS + '_kit/assistant/index.json').then(d => new Set((d && d.slugs) || [])));
  function lessonUrl(slug) { return LESSONS + encodeURIComponent(slug) + '/'; }
  function parseLesson(text) {
    let o = {};
    const m1 = text.match(/^<script>window\.LESSON = (.*);<\/script>$/m), m2 = text.match(/^<script>Object\.assign\(window\.LESSON, (.*)\);<\/script>$/m);
    try { if (m1) o = JSON.parse(m1[1]); } catch (e) { }
    try { if (m2) Object.assign(o, JSON.parse(m2[1])); } catch (e) { }
    return o;
  }
  function loadLesson(slug) {
    if (!slug) return Promise.resolve(null);
    if (cache[slug]) return cache[slug];
    return (cache[slug] = fetch(lessonUrl(slug) + 'index.html').then(r => r.ok ? r.text() : '').then(async text => {
      if (!text) return null;
      const doc = new DOMParser().parseFromString(text, 'text/html');
      const list = $$('section[data-sec]', doc).map(el => ({ sec: el.dataset.sec || '', bar: barOf(el), el }));
      const LL = parseLesson(text);
      let lines = {};
      if ((await assistIndex()).has(slug)) { const a = await json(LESSONS + '_kit/assistant/' + encodeURIComponent(slug) + '.json'); lines = (a && a.lines) || {}; }
      return { slug, url: lessonUrl(slug), L: LL, title: LL.title || slug, grade: LL.gradeName || LL.grade || '', list, C: classify(list), lines };
    }).catch(() => null));
  }

  /* ------------------------------------------------------------------ problems: pages with their adult lines */
  const clean = el => { if (!el) return ''; const c = el.cloneNode(true); $$('.badge, .st, svg, .ymini', c).forEach(x => x.remove()); return c.textContent.replace(/\s+/g, ' ').trim(); };
  // the Class echo script of a problem: "idea / chunks | answer line [x]" (lessons/_kit/students_say.py)
  function echo(M, key) {
    const g = (M.L.guideProblems || {})[key]; if (!g) return null;
    const h = g.html || '';
    const m = h.match(/Students say:\s*[“"]([^”"]*)[”"]/);
    if (m) { const [a, b] = m[1].split('|'); return { say: (a || '').trim(), then: (b || '').trim() }; }
    const t = h.match(/<h4>(?:Tell students|Teacher words|Say)<\/h4>\s*<p>([\s\S]*?)<\/p>/i);
    return t ? { say: t[1].replace(/<[^>]+>/g, '').trim(), then: '' } : null;
  }
  const keysOf = (M, pfx, xp) => Object.keys(M.L.guideProblems || {}).filter(k => k.startsWith(pfx + '-') && (/^Extra Practice/i.test(M.L.guideProblems[k].label || '') === !!xp)).sort((a, b) => num(a) - num(b));
  const xpKeys = M => Object.keys(M.L.guideProblems || {}).filter(k => /^Extra Practice/i.test(M.L.guideProblems[k].label || '')).sort((a, b) => (+(M.L.guideProblems[a].label.match(/\d+/) || [0])[0]) - (+(M.L.guideProblems[b].label.match(/\d+/) || [0])[0]));
  function item(M, key, n, answer, fallback) {
    const g = (M.L.guideProblems || {})[key] || {};
    const e = echo(M, key) || {};
    return { key, n: String(n || '').trim(), label: g.label || fallback || '', answer: String(answer || '').replace(/^\s*(Answer:|=)\s*/i, '').trim(), say: e.say || '', then: e.then || '', ks: M.lines[key] || '' };
  }
  // a slide with one problem (I Do, We Do, You Do, Extra Practice)
  function onePage(M, i, key, part) {
    const s = M.list[i]; if (!s) return null;
    const b = $('.badge', s.el), a = $('.answer', s.el);
    return { lesson: M, idx: i, html: s.el.outerHTML, ansHtml: null, part, items: [item(M, key, b ? b.textContent : '', a ? a.textContent : '')], keys: key ? [key] : [] };
  }
  // a grid slide (Warm-up: 4 boxes; Check: 3 boxes); the answers slide for Show answer
  function gridPage(M, i, iA, pfx, cellSel, part) {
    const s = M.list[i]; if (!s) return null;
    const cells = $$(cellSel, s.el), aCells = iA != null ? $$('.acell, .ccell', M.list[iA].el) : [];
    const items = cells.map((c, k) => {
      const key = pfx + '-' + k, b = $('.badge', c);
      let ans = pfx === 'warm' && M.L.warm4 && M.L.warm4[k] ? M.L.warm4[k].a : '';
      const ac = aCells[k];
      if (!ans && ac) { const av = $('.aval', ac); ans = av ? av.textContent : $$('[data-an]', ac).map(x => x.dataset.an).join(', '); }
      if (!ans) ans = $$('[data-an]', c).map(x => x.dataset.an).join(', ');
      return item(M, key, b ? b.textContent : k + 1, ans, (pfx === 'warm' ? 'Warm-up ' : 'Check ') + (b ? b.textContent : k + 1));
    });
    return { lesson: M, idx: i, html: s.el.outerHTML, ansHtml: iA != null ? M.list[iA].el.outerHTML : null, part, items, keys: items.map(x => x.key) };
  }
  function exitPage(M, part) {
    const i = M.C.exit[0]; if (i == null) return null;
    const s = M.list[i], c = $('.ecell', s.el) || s.el, b = $('.badge', c), a = $('.answer', s.el);
    const key = keysOf(M, 'exit', false)[0] || 'exit-0';
    return { lesson: M, idx: i, html: s.el.outerHTML, ansHtml: null, part, items: [item(M, key, b ? b.textContent : '1', a ? a.textContent : '', 'Exit ticket')], keys: [key] };
  }
  const youdoPages = (M, from, to, part) => { const ks = keysOf(M, 'youdo', false); return M.C.youdo.slice(from, to).map((i, k) => onePage(M, i, ks[from + k], part)).filter(Boolean); };
  const warmPage = (M, part) => M.C.warm != null ? gridPage(M, M.C.warm, M.C.warmA, 'warm', '.wcell', part) : null;
  const checkPage = (M, part) => M.C.check != null ? gridPage(M, M.C.check, M.C.checkA, 'pre', '.ccell', part) : null;

  /* ------------------------------------------------------------------ which lesson came before; the rung 2 grades below */
  const GORD = ['pk', 'k', 'g1', 'g2', 'g3', 'g4', 'g5'];
  const gradeOf = s => GORD.indexOf((s.match(/^(pk|k|g\d)-/) || [])[1]);
  function pathway() {
    const q = new URLSearchParams(location.search).get('pw') || decodeURIComponent((location.hash.match(/(?:^#|&)pw=([^&]+)/) || [])[1] || '');
    try { return q ? q !== 'grade' : localStorage.getItem('awsaj_pathway') === 'intervention'; } catch (e) { return !!q && q !== 'grade'; }
  }
  async function prevSlug() {
    const m = await prevMap(); if (!m) return null;
    let pace = 'Standard'; try { pace = ['Standard', 'Priority', 'Essential'].find(x => x === localStorage.getItem('awsajAssess:pace')) || 'Standard'; } catch (e) { }
    const pw = (m.pathway || {})[SLUG], pc = (m[pace] || {})[SLUG] || (m.Standard || {})[SLUG];
    return pathway() ? (pw || pc || null) : (pc || pw || null);
  }
  async function rungs(n) {
    const m = await ladMap(); const lad = (m && m[SLUG]) || [];
    const g = gradeOf(SLUG); if (!lad.length || g < 0) return [];
    const at = d => lad.filter(s => gradeOf(s) === d);
    for (const d of [g - 2, g - 1, g - 3, g - 4]) { if (d < 0) continue; const r = at(d); if (r.length) return r.slice(0, n); }
    return [];
  }

  /* ------------------------------------------------------------------ the plan: two parts, their pages and student sheets */
  // a block: { id, name, min, pages: [page], fold (assistant pages), sheet: [{M, keys | all}], note }
  async function plan() {
    const opt = S.opt, O = OPTS[opt], on = k => resOn(opt, k);
    const M = await loadLesson(SLUG); if (!M) return null;
    const T = teachPlan(M.C, opt);
    const teachKeys = ['learn', ...keysOf(M, 'ido', false).slice(0, 2), ...keysOf(M, 'wedo', false).slice(0, 3), ...keysOf(M, 'youdo', false).slice(0, 1)]
      .concat(opt === 'D' ? (on('warm3') ? keysOf(M, 'warm', false) : []) : keysOf(M, 'exit', false).slice(0, 1));
    const teach = { kind: 'teach', name: 'Teach', min: T.segs.reduce((a, s) => a + s.min, 0), segs: T.segs, slides: T.idx.map(i => ({ M, idx: i, html: M.list[i].el.outerHTML, bar: M.list[i].bar, name: slideName(M.list[i]), seg: T.segs.find(s => s.idx.includes(i)) })),
      sheet: [{ M, keys: teachKeys }] };
    const blocks = [], minOf = k => (O.res.find(r => r[0] === k) || [])[2] || 0, nameOf = k => (O.res.find(r => r[0] === k) || [])[1] || k;
    const lesson = M;
    if (opt !== 'D') {
      if (on('warm')) { const p = warmPage(M, 'Warm-up'); blocks.push({ id: 'warm', name: 'Warm-up', min: minOf('warm'), pages: p ? [p] : [], fold: true, sheet: [{ M, keys: p ? p.keys : [] }] }); }
      if ((opt === 'A' || opt === 'C') && on('yday')) {
        const ps = await prevSlug(), PM = await loadLesson(ps);
        const pages = PM ? youdoPages(PM, 0, 4, 'Yesterday\'s practice') : [];
        blocks.push({ id: 'yday', name: 'Yesterday\'s practice', sub: PM ? PM.title : '', min: minOf('yday'), pages, fold: true, sheet: PM ? [{ M: PM, keys: keysOf(PM, 'youdo', false) }] : [],
          note: PM ? '' : 'There is no lesson before this one in the pacing. Use the warm-up and the Check slides.' });
      }
      if (opt === 'B' && on('check')) { const p = checkPage(M, 'Check'); blocks.push({ id: 'check', name: 'Check slides', min: minOf('check'), pages: p ? [p] : [], fold: true, sheet: [{ M, keys: p ? p.keys : [] }] }); }
      const lk = opt === 'B' ? 'ladder' : opt === 'C' ? 'ladder1' : null;
      if (lk && on(lk)) {
        const want = lk === 'ladder' ? 2 : 1, rs = await rungs(2), pages = [], sheet = [];
        const Ms = (await Promise.all(rs.map(loadLesson))).filter(Boolean);
        // one You Do problem from each rung; one rung only: its You Do 1 and 2
        Ms.forEach(R => { const ps = youdoPages(R, 0, Ms.length === 1 ? want : 1, 'Get ready'); ps.forEach(p => pages.push(p)); });
        const use = pages.slice(0, want);
        Ms.forEach(R => { const ks = use.filter(p => p.lesson === R).flatMap(p => p.keys); if (ks.length) sheet.push({ M: R, keys: ks }); });
        blocks.push({ id: lk, name: 'Get ready', sub: [...new Set(use.map(p => p.lesson.title))].join(', '), min: minOf(lk), pages: use, fold: true, sheet,
          note: use.length ? '' : (gradeOf(SLUG) <= 0 ? 'PK4 has no rung below it.' : 'No ladder rung was found for this lesson.') });
      }
      if (on('home')) blocks.push({ id: 'home', name: 'Homework', sub: 'You Do problems not reached + Extra Practice', min: 0, pages: [], fold: false, home: true, sheet: [{ M, extra: true }] });
      return { opt, lesson, first: { kind: 'review', name: 'Review', blocks, min: blocks.reduce((a, b) => a + b.min, 0) }, second: teach };
    }
    // D: teach first, then practise today's lesson
    if (on('youdo')) { const pages = youdoPages(M, 1, 4, 'Practice'); blocks.push({ id: 'youdo', name: 'You Do 2-4', min: minOf('youdo'), pages, fold: true, sheet: [{ M, keys: pages.flatMap(p => p.keys) }] }); }
    if (on('xp')) { const ks = xpKeys(M); const pages = M.C.xp.map((i, k) => onePage(M, i, ks[k], 'Extra Practice')).filter(Boolean);
      blocks.push({ id: 'xp', name: 'Extra Practice', min: minOf('xp'), pages, fold: false, sheet: [{ M, extra: true }] }); }
    if (on('exit')) { const p = exitPage(M, 'Exit ticket'); blocks.push({ id: 'exit', name: 'Exit ticket', min: minOf('exit'), pages: p ? [p] : [], fold: true, sheet: [{ M, keys: p ? p.keys : [] }] }); }
    return { opt, lesson, first: teach, second: { kind: 'practice', name: 'Practice', blocks, min: blocks.reduce((a, b) => a + b.min, 0) } };
  }
  const reviewOf = pl => pl.first.kind === 'teach' ? pl.second : pl.first;

  /* ------------------------------------------------------------------ a slide picture (on screen: an iframe, nothing leaks) */
  function frameDoc(html, base) {
    return `<!doctype html><html><head><meta charset="utf-8"><base href="${esc(base)}"><link rel="stylesheet" href="${esc(DIR)}player.css">` +
      `<style>html,body{margin:0!important;width:1600px!important;height:900px!important;overflow:hidden!important;background:#fff!important;position:relative}section{display:block!important}</style></head><body>${html}<script>${FIT};addEventListener('load',function(){shFit()});</script></body></html>`;
  }
  const thumb = (html, base, w, attrs = '') => `<span class="sh-th" style="width:${w}px;height:${Math.round(w * 9 / 16)}px" ${attrs}><iframe tabindex="-1" aria-hidden="true" loading="lazy" style="transform:scale(${w / 1600})" srcdoc="${esc(frameDoc(html, base))}"></iframe></span>`;

  /* ------------------------------------------------------------------ the chip (bottom bar in A+, top bar in classic) */
  const CSS = `
.sh-chip{display:none;align-items:center;gap:8px;min-height:44px;padding:3px 10px;border-radius:10px;border:2px solid #b38600;background:#FFD23F;color:#1a1614;font:700 14px/1.15 Lexend,'Segoe UI',sans-serif;cursor:pointer;text-align:center;white-space:nowrap}
html.short-on .sh-chip{display:inline-flex}.sh-chip small{display:block;font-weight:400;font-size:12.5px}html.aplus #apNav .sh-chip{max-width:88px;padding:3px 6px}.sh-chip span{overflow:hidden;max-width:100%}.sh-chip small{overflow:hidden;text-overflow:ellipsis;font-size:11.5px}.sh-chip .lu{width:20px;height:20px;flex:none}
html.aplus #apNav .sh-chip{margin-top:12px;margin-left:6px}
#navbar .sh-chip{margin-right:10px}
#shBox{position:fixed;inset:0;z-index:9800;display:none;align-items:flex-start;justify-content:center;background:rgba(20,18,16,.55);padding:16px;overflow:auto;font:16px/1.35 Lexend,'Segoe UI',sans-serif;color:#1a1614}
#shBox.open{display:flex}
#shBox .shp{background:#fbf8f2;border-radius:16px;width:min(1260px,100%);box-shadow:0 18px 60px rgba(0,0,0,.5);overflow:hidden}
#shBox .shh{display:flex;align-items:center;gap:12px;background:#1c1a18;color:#fff;padding:12px 16px}
#shBox .shh b{font-size:22px}#shBox .shh span{opacity:.8;font-size:15px}#shBox .shh .sx{margin-left:auto;min-width:44px;height:44px;border-radius:10px;border:0;background:#3a3633;color:#fff;font:700 16px Lexend,sans-serif;cursor:pointer;padding:0 12px}
#shBox .shb{padding:12px 18px 18px}
#shBox h3{font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:#6b6157;margin:14px 0 8px}
#shBox .shsw{display:flex;gap:10px;flex-wrap:wrap}
#shBox .shsw button{min-height:52px;border-radius:12px;border:3px solid #cfc6b8;background:#fff;font:700 17px Lexend,sans-serif;padding:6px 18px;cursor:pointer;color:#1a1614}
#shBox .shsw button small{display:block;font-weight:400;font-size:13px;color:#6b6157}
#shBox .shsw button.on{border-color:#1a1614;background:#FFD23F}#shBox .shsw button.on.all{background:#e8eef8}
#shBox .shopts{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
#shBox .sho{position:relative;display:flex;flex-direction:column;align-items:stretch;justify-content:flex-start;text-align:left;border:3px solid #ddd3c4;border-radius:14px;background:#fff;padding:10px 12px 12px;cursor:pointer;font:15px/1.3 Lexend,sans-serif;color:#1a1614;min-height:120px}
#shBox .sho.on{border-color:#2e7d32;box-shadow:0 0 0 3px rgba(46,125,50,.18)}
#shBox .sho .l{display:inline-flex;width:34px;height:34px;border-radius:50%;background:#1F4E8C;color:#fff;align-items:center;justify-content:center;font-weight:800;margin-right:6px}
#shBox .sho b{font-size:17px}#shBox .sho .oh{display:flex;align-items:center;padding-right:64px}#shBox .sho .tg{position:absolute;right:10px;top:10px;background:#2e7d32;color:#fff;border-radius:999px;font-size:12px;font-weight:700;padding:2px 8px}
#shBox .sho p{margin:6px 0 0;color:#4a4038;font-size:14px}#shBox .sho .mn{margin-top:6px;font-size:13.5px;font-weight:700;color:#7a4a12}
#shBox .sho .nt{margin-top:6px;font-size:13px;background:#f3ecff;border-radius:8px;padding:4px 7px;color:#4b2a85}
#shBox .shres{display:flex;flex-wrap:wrap;gap:8px}
#shBox .shres label{display:inline-flex;align-items:center;gap:8px;min-height:44px;border:2px solid #cfd6e3;background:#fff;border-radius:10px;padding:4px 12px;font-size:15px;cursor:pointer}
#shBox .shres input{width:22px;height:22px}
#shBox .shplan{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:6px}
#shBox .shpart{border-radius:14px;padding:10px 12px 12px;color:#fff}
#shBox .shpart.review{background:#B5561A}#shBox .shpart.teach{background:#1F5FA8}#shBox .shpart.practice{background:#6A4C93}
#shBox .shpart>b{font-size:19px}#shBox .shpart>small{display:block;font-size:14px;opacity:.95;margin:2px 0 8px}
#shBox .shitems{display:flex;flex-wrap:wrap;gap:8px}
#shBox .shit{display:flex;flex-direction:column;gap:4px;background:rgba(255,255,255,.14);border-radius:10px;padding:6px;border:0;color:#fff;font:13px/1.2 Lexend,sans-serif;text-align:left;cursor:pointer;max-width:200px}
#shBox .shit b{font-size:13.5px}#shBox .shit:hover{background:rgba(255,255,255,.26)}
#shBox .shnote{background:#fff6e0;color:#5a3d00;border-radius:8px;padding:6px 10px;font-size:14px;margin:4px 0}
#shBox .shblk{width:100%;font-size:14px;font-weight:700;margin-top:4px}
.sh-th{display:block;position:relative;overflow:hidden;border-radius:6px;background:#fff;flex:none}
.sh-th iframe{position:absolute;left:0;top:0;width:1600px;height:900px;border:0;transform-origin:0 0;pointer-events:none}
#shBox .shf{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:14px}
#shBox .shf button{min-height:52px;border-radius:12px;border:0;font:700 17px Lexend,sans-serif;padding:6px 18px;cursor:pointer;display:inline-flex;align-items:center;gap:8px}
#shBox .shf .go{background:#2e7d32;color:#fff}#shBox .shf .rv{background:#B5561A;color:#fff}#shBox .shf .pr{background:#FFD23F;color:#1a1614}
#shBox .shf .lu{width:22px;height:22px}#shBox .shf small{color:#6b6157;font-size:14px}
#shView{position:fixed;inset:0;z-index:9900;background:#2b2b2b;display:none;flex-direction:column;font:16px Lexend,'Segoe UI',sans-serif}
#shView.open{display:flex}
#shView .vh{display:flex;align-items:center;gap:10px;background:#1c1a18;color:#fff;padding:8px 14px;min-height:60px}
#shView .vh .t{font-weight:700;font-size:18px}#shView .vh .t small{display:block;font-weight:400;font-size:14px;opacity:.85}
#shView .vh button{min-height:46px;min-width:46px;border-radius:10px;border:0;background:#3a3633;color:#fff;font:700 16px Lexend,sans-serif;padding:0 14px;cursor:pointer}
#shView .vh .sp{flex:1}#shView .vh .ans.on{background:#2e7d32}
#shView .vb{flex:1;display:flex;align-items:center;justify-content:center;overflow:hidden}
#shView .vb .sh-th{box-shadow:0 6px 30px rgba(0,0,0,.4);border-radius:0}
@media (max-width:1100px){#shBox .shopts{grid-template-columns:1fr 1fr}#shBox .shplan{grid-template-columns:1fr}}`;
  let box = null, view = null, built = false;
  function furniture() {
    if (built) return; built = true;
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    document.body.insertAdjacentHTML('beforeend', '<div id="shBox" role="dialog" aria-label="Short lesson"></div><div id="shView" role="dialog" aria-label="Review on the board"></div>');
    box = $('#shBox'); view = $('#shView');
    box.addEventListener('click', onBoxClick); box.addEventListener('change', onBoxChange);
    view.addEventListener('click', onViewClick);
    window.addEventListener('keydown', e => {
      if (view.classList.contains('open')) {
        if (e.key === 'Escape') { e.stopImmediatePropagation(); e.preventDefault(); closeView(); }
        else if (['ArrowRight', 'ArrowDown', 'PageDown', ' '].includes(e.key)) { e.stopImmediatePropagation(); e.preventDefault(); stepView(1); }
        else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(e.key)) { e.stopImmediatePropagation(); e.preventDefault(); stepView(-1); }
        return;
      }
      if (box.classList.contains('open') && e.key === 'Escape') { e.stopImmediatePropagation(); close(); }
    }, true);
    box.addEventListener('pointerdown', e => { if (e.target === box) close(); });
  }
  function chipHtml() {
    const s = segOf(P.nav.cur());
    return s ? `<span>${s.min} min<small>${esc(s.name)}</small></span>` : '<span>Short<small>lesson</small></span>';
  }
  function chip() {
    furniture();
    const host = $('#apNav') || null, np = $('#navPrint');
    if (host && !$('#shChip')) { host.insertAdjacentHTML('beforeend', '<button type="button" id="shChip" class="sh-chip" aria-label="Short lesson"></button>'); $('#shChip').onclick = () => open(); }
    else if (!host && np && !$('#shChipN')) { np.insertAdjacentHTML('beforebegin', '<button type="button" id="shChipN" class="sh-chip" aria-label="Short lesson"></button>'); $('#shChipN').onclick = () => open(); }
    $$('.sh-chip').forEach(b => { b.innerHTML = chipHtml(); });
  }

  /* ------------------------------------------------------------------ the panel: board, option, resources, today's plan */
  let PLAN = null, planFor = '';
  function optCard(k) {
    const O = OPTS[k], on = S.opt === k;
    const mins = O.res.filter(r => r[2]).map(r => r[1].replace(/ \(.*\)$/, '').replace(/^Get ready: .*/, 'Get ready') + ' ' + r[2]).join(' · ');
    return `<button type="button" class="sho${on ? ' on' : ''}" data-opt="${k}" aria-pressed="${on}"><span class="oh"><span class="l">${k}</span><b>${esc(O.name)}</b></span>${O.tag ? `<span class="tg">${O.tag}</span>` : ''}` +
      `<p>${esc(O.line)}</p><div class="mn">${k === 'D' ? 'Teach 20, then Practice: ' : 'Review: '}${esc(mins)}${k === 'D' ? '' : ' · then Teach 20'}</div>${O.note ? `<div class="nt">${esc(O.note)}</div>` : ''}</button>`;
  }
  function partHtml(part, opt) {
    if (!part) return '';
    if (part.kind === 'teach') {
      const segs = part.segs.map(s => s.name + ' ' + s.min).join(' · ');
      return `<div class="shpart teach" data-part="teach"><b>Teach · ${part.min} min</b><small>The teacher at the board · ${part.slides.length} slides · ${esc(segs)}</small><div class="shitems">` +
        part.slides.map((s, k) => `<button type="button" class="shit" data-go="${s.idx}">${thumb(s.html, s.M.url, 150)}<b>${k + 1} · ${esc(s.name)}</b><span>${s.seg ? esc(s.seg.name) + ' · ' + s.seg.min + ' min' : ''}</span></button>`).join('') + '</div></div>';
    }
    const who = part.kind === 'review' ? 'The instructional assistant at a table (folded pages), or the teacher' : 'Today\'s practice, after the teaching';
    let h = `<div class="shpart ${part.kind}" data-part="${part.kind}"><b>${esc(part.name)} · ${part.min} min</b><small>${who}</small>`;
    let n = 0;
    part.blocks.forEach(b => {
      h += `<div class="shblk">${esc(b.name)}${b.min ? ' · ' + b.min + ' min' : ''}${b.sub ? ' · <span style="font-weight:400">' + esc(b.sub) + '</span>' : ''}</div>`;
      if (b.note) h += `<div class="shnote">${esc(b.note)}</div>`;
      if (b.home) h += `<div class="shnote">Goes home: the student sheet's You Do problems not reached in class, and the Extra Practice pages.</div>`;
      if (b.pages.length) h += '<div class="shitems">' + b.pages.map(p => { const k = n++; const it = p.items.length > 1 ? p.items.length + ' boxes' : (p.items[0].label || ''); return `<button type="button" class="shit" data-rv="${k}">${thumb(p.html, p.lesson.url, 150)}<b>${esc(p.part)}</b><span>${esc(it)}</span></button>`; }).join('') + '</div>';
    });
    return h + '</div>';
  }
  async function render() {
    furniture();
    const total = P.slides.length;
    let h = `<div class="shp"><div class="shh">${LU('clock')}<b>Short lesson</b><span>${esc(L.title || '')} · two parts, 20 minutes each at most</span><button type="button" class="sx" data-x="1" aria-label="Close">${LU('x')} Close</button></div><div class="shb">`;
    h += `<h3>On the board</h3><div class="shsw" role="group" aria-label="On the board"><button type="button" data-on="1" class="${S.on ? 'on' : ''}">Short lesson<small>${KEEP.size} slides · ${SEGS.map(s => s.min).join(' + ')} minutes</small></button>` +
      `<button type="button" data-on="0" class="all${S.on ? '' : ' on'}">Show all<small>the full lesson · ${total} slides</small></button></div>`;
    h += `<h3>Review option · saved on this device</h3><div class="shopts" role="radiogroup" aria-label="Review option">${Object.keys(OPTS).map(optCard).join('')}</div>`;
    h += `<h3>In option ${S.opt} · switch off what you do not need</h3><div class="shres">${OPTS[S.opt].res.map(([k, t, m]) => `<label><input type="checkbox" data-res="${k}" ${resOn(S.opt, k) ? 'checked' : ''}><span>${esc(t)}${m ? ' · ' + m + ' min' : ''}</span></label>`).join('')}</div>`;
    h += `<h3>Today's plan</h3><div class="shplan" id="shPlan"><div class="shnote">Getting the slides ready…</div></div>`;
    h += `<div class="shf"><button type="button" class="go" data-start="1">${LU('play')} Start the short lesson</button><button type="button" class="rv" data-review="1">${LU('presentation')} Show the ${S.opt === 'D' ? 'practice' : 'review'} on the board</button>` +
      `<button type="button" class="pr" data-print="1">${LU('printer')} Print the short set</button><small>Saved on this device. Show all brings back the full lesson.</small></div></div></div>`;
    box.innerHTML = h;
    const key = S.opt + JSON.stringify(S.res[S.opt] || {});
    if (!PLAN || planFor !== key) { PLAN = await plan(); planFor = key; }
    const el = $('#shPlan'); if (!el) return;
    if (!PLAN) { el.innerHTML = '<div class="shnote">This lesson could not be read again. Check the connection and open Short lesson again.</div>'; return; }
    el.innerHTML = partHtml(PLAN.first) + partHtml(PLAN.second);
  }
  function open() { furniture(); compute(); box.classList.add('open'); render(); }
  function close() { if (box) box.classList.remove('open'); }
  function setOn(on) { S.on = !!on; save(); apply(); }
  function setOpt(k) { if (!OPTS[k]) return; S.opt = k; save(); apply(false); }
  function onBoxClick(e) {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.x) return close();
    if (b.dataset.on != null) { setOn(b.dataset.on === '1'); return render(); }
    if (b.dataset.opt) { setOpt(b.dataset.opt); return render(); }
    if (b.dataset.go != null) { close(); if (!S.on) setOn(true); if (P.nav.mode() !== 'slides') P.setMode('slides'); P.nav.go(+b.dataset.go); return; }
    if (b.dataset.rv != null) return openView(+b.dataset.rv);
    if (b.dataset.start) { close(); setOn(true); if (P.nav.mode() !== 'slides') P.setMode('slides'); P.nav.go(Math.min(...KEEP)); return; }
    if (b.dataset.review) return openView(0);
    if (b.dataset.print) return print();
  }
  function onBoxChange(e) {
    const c = e.target.closest('input[data-res]'); if (!c) return;
    (S.res[S.opt] = S.res[S.opt] || {})[c.dataset.res] = c.checked; save(); apply(false); render();
  }

  /* ------------------------------------------------------------------ the review on the board (the teacher runs it) */
  let VP = [], vi = 0, vans = false;
  async function openView(k) {
    furniture();
    const pl = PLAN || (PLAN = await plan()); if (!pl) return;
    VP = reviewOf(pl).blocks.flatMap(b => b.pages);
    if (!VP.length) { toast('Nothing to show: switch a review part on.'); return; }
    vi = Math.max(0, Math.min(VP.length - 1, k || 0)); vans = false; view.classList.add('open'); drawView();
  }
  function drawView() {
    const p = VP[vi]; if (!p) return;
    const W = Math.min(innerWidth - 40, (innerHeight - 90) * 16 / 9);
    const it = p.items.length > 1 ? p.items.length + ' boxes' : p.items[0].label;
    view.innerHTML = `<div class="vh"><div class="t">${esc(p.part)} · ${esc(it)}<small>${esc(p.lesson.title)}${p.lesson.slug !== SLUG ? ' (' + esc(p.lesson.grade) + ')' : ''} · ${vi + 1} of ${VP.length}</small></div><span class="sp"></span>` +
      `<button type="button" data-v="-1">${LU('chevron-left')} Back</button><button type="button" data-v="1">Next ${LU('chevron-right')}</button>` +
      `<button type="button" class="ans${vans ? ' on' : ''}" data-ans="1">${LU(vans ? 'eye-off' : 'eye')} ${vans ? 'Hide the answer' : 'Answer'}</button><button type="button" data-vx="1">${LU('x')} Close</button></div>` +
      `<div class="vb">${thumb(vans && p.ansHtml ? p.ansHtml : p.html, p.lesson.url, Math.round(W))}</div>`;
    if (vans && !p.ansHtml) { const f = $('.vb iframe', view); f.addEventListener('load', () => { try { $$('.answer', f.contentDocument).forEach(a => { a.hidden = false; }); } catch (e) { } }); }
  }
  function stepView(d) { vi = (vi + d + VP.length) % VP.length; vans = false; drawView(); }
  function closeView() { view.classList.remove('open'); view.innerHTML = ''; }
  function onViewClick(e) {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.v) stepView(+b.dataset.v);
    if (b.dataset.ans) { vans = !vans; drawView(); }
    if (b.dataset.vx) closeView();
  }

  /* ------------------------------------------------------------------ print: the short set */
  function printRows() {
    const r = (k, t, sub) => `<div class="pm-row${S.print[k] ? ' on' : ''}"><label><input type="checkbox" data-shortk="${k}" ${S.print[k] ? 'checked' : ''}><span class="ic">${LU(k === 'slides' ? 'presentation' : k === 'fold' ? 'book-open' : 'file-text')}</span><span><b>${t}</b><small>${sub}</small></span></label></div>`;
    const O = OPTS[S.opt], any = S.print.slides || S.print.fold || S.print.sheets;
    return `<div class="pm-dd on" style="cursor:default"><span class="ic">${LU('clock')}</span><span><b>Short lesson · ${S.opt} ${esc(O.name)}</b><small>The set for the short lesson, as chosen in Short lesson</small></span></div>` +
      r('slides', 'Teaching slides', `The ${KEEP.size} short slides, 2 on a page`) +
      r('fold', 'Assistant pages (folded)', S.opt === 'D' ? 'One stand-up page per practice problem: the slide faces the students' : 'One stand-up page per review problem: the slide faces the students') +
      r('sheets', 'Student sheets', S.opt === 'D' ? 'Today\'s sheet pages and the Extra Practice pages' : 'The sheet pages for each part' + (resOn(S.opt, 'home') ? ', and the homework pages' : '')) +
      `<button class="pp-go" data-shortgo="1" ${any ? '' : 'disabled'}>${LU('printer')} Print the short set<small>${any ? 'Opens in a new tab: print or save as PDF there' : 'Tick at least one row'}</small></button>` +
      `<button class="pm-build" data-shortset="1">${LU('settings')}<span><b>Change the short lesson</b><small>Option, parts, Show all</small></span></button>` +
      `<div class="pp-more" style="margin:8px 0 2px">The full lesson:</div>`;
  }
  function setPrint(k, v) { S.print[k] = !!v; save(); }

  // CSS of another document, kept inside one wrapper (sel): "body.g2 .x" -> ".w.g2 .x", ".x" -> ".w .x"
  function scopeCss(css, sel, fontBase) {
    const d = document.implementation.createHTMLDocument(''), s = d.createElement('style'); s.textContent = css; d.head.appendChild(s);
    const one = r => {
      if (r.type === 1) return r.selectorText.split(',').map(x => { x = x.trim();
        if (/^(html|body|:root)$/.test(x)) return sel; if (/^html\s+body\b/.test(x)) return x.replace(/^html\s+body/, sel);
        if (/^(html|body)\b/.test(x)) return x.replace(/^(html|body)/, sel); return sel + ' ' + x; }).join(',') + '{' + r.style.cssText + '}';
      if (r.type === 4) return '@media ' + r.media.mediaText + '{' + [...r.cssRules].map(one).join('\n') + '}';
      if (r.type === 6) return '';                                   // the page's own @page: the print document has its own
      let t = r.cssText; if (fontBase) t = t.replace(/url\((['"]?)(?!data:|https?:|\/)([^)'"]+)\1\)/g, (m, q, u) => `url(${q}${new URL(u, fontBase).href}${q})`); return t;
    };
    try { return [...s.sheet.cssRules].map(one).join('\n'); } catch (e) { return ''; }
  }
  // a slide for print: its own <style> tags scoped to .shs, the section shown
  function printSlide(html, styles) {
    const t = document.createElement('template'); t.innerHTML = html;
    $$('style', t.content).forEach(x => { const c = scopeCss(x.textContent, '.shs'); if (c && !styles.includes(c)) styles.push(c); x.remove(); });
    return t.innerHTML;
  }
  const slideBox = (html, styles, wpx) => { const k = wpx / 1600; return `<div class="shw" style="width:${wpx}px;height:${Math.round(900 * k)}px"><div class="shs" style="transform:scale(${k})">${printSlide(html, styles)}</div></div>`; };
  // the Class echo line: "*word*" bold, "[x]" bold green (an answer), " / " an echo chunk break
  const echoHtml = s => esc(s).replace(/\*([^*]+)\*/g, '<b>$1</b>').replace(/\[([^\]]+)\]/g, '<b class="g">$1</b>').replace(/\s+\/\s+/g, ' <i class="cb">/</i> ');
  function foldPage(p, blk, M0) {
    const many = p.items.length > 1;
    const items = p.items.map(it => `<div class="it"><div class="ith"><span class="bn">${esc(it.n || '•')}</span><span class="il">${esc(it.label)}</span>${it.answer ? `<span class="ia">${esc(it.answer)}</span>` : ''}</div>` +
      (it.say ? `<div class="ln"><span class="tg">Say</span><span>${echoHtml(it.say)}</span></div>` : '') +
      (it.then ? `<div class="ln"><span class="tg t2">Then</span><span>${echoHtml(it.then)}</span></div>` : '') +
      // KEY SKILL SLOT (Tim, 12 Dec: written later, lessons/_kit/assistant/<slug>.json "lines"): shows nothing when absent
      (it.ks ? `<div class="ks" data-slot="key-skill">${esc(it.ks)}</div>` : '') + '</div>').join('');
    const where = p.lesson.slug !== M0.slug ? ` · ${esc(p.lesson.title)} (${esc(p.lesson.grade)})` : '';
    return `<div class="fold"><div class="top"><div class="sth"><span>STUDENTS' SIDE · ${esc(p.part.toUpperCase())}</span><span>PRINTS UPSIDE DOWN</span></div>__SLIDE__</div>` +
      `<div class="fl"><span>fold here</span></div><div class="bot"><div class="bh"><span class="pp ${blk.cls}">${esc(p.part)}</span><b>Your side</b><span class="bs">${many ? p.items.length + ' boxes' : '1 problem'}${blk.min ? ' · ' + (many ? Math.max(1, Math.round(blk.min / p.items.length)) + ' minutes each' : 'about ' + Math.max(2, Math.round(blk.min / Math.max(1, blk.pages.length))) + ' minutes') : ''}${where}</span></div>` +
      `<div class="rt"><b>Every ${many ? 'box' : 'problem'}:</b> 1 Point to it. 2 Say each line; the group echoes. 3 Students write on their own paper.</div><div class="its${many ? ' g2' : ''}">${items}</div></div></div>`;
  }
  async function sheetPages(M, keys, extra, notes) {
    const N = window.AwsajNav || {};
    const LL = M.L, base = M.url;
    const src = extra ? (LL.extraHtml || '') : (LL.sheetHtml || (/\.html?$/i.test(LL.sheet || '') ? LL.sheet : ''));
    const pdf = extra ? (LL.extra || '') : (/\.pdf$/i.test(LL.sheet || '') ? LL.sheet : '');
    if (src && N.loadSheetPages) {
      try {
        const R = await N.loadSheetPages(new URL(src, base).href);
        const pages = extra ? R.pages : R.pages.filter(pg => keys.some(k => pg.querySelector(`[data-q="${k}"]`)));
        return { css: R.css, cls: R.bodyClass, level: R.level, pages: pages.map(x => x.outerHTML), base };
      } catch (e) { notes.push('A sheet could not be loaded (' + M.title + ').'); return null; }
    }
    if (pdf && N.pdfPages) {
      try {
        const imgs = await N.pdfPages(new URL(pdf, base).href), map = LL.sheetMap || [];
        const want = extra ? imgs.map((x, i) => i) : [...new Set(map.filter(m => keys.includes(m.q)).map(m => m.p))].sort((a, b) => a - b);
        return { img: true, pages: want.filter(i => imgs[i]).map(i => `<div class="imgpage"><img src="${imgs[i]}" alt=""></div>`) };
      } catch (e) { notes.push('A sheet PDF could not be loaded (' + M.title + ').'); return null; }
    }
    return null;
  }
  async function print() {
    const w = window.open('', '_blank');
    if (!w) { toast('Allow pop-ups for this site to open the print document.'); return; }
    w.document.write('<!doctype html><title>Preparing…</title><body style="font:20px Lexend,sans-serif;padding:40px;color:#333">Preparing the short lesson to print…</body>');
    const pl = PLAN && planFor === S.opt + JSON.stringify(S.res[S.opt] || {}) ? PLAN : (PLAN = await plan(), planFor = S.opt + JSON.stringify(S.res[S.opt] || {}), PLAN);
    if (!pl) { w.document.body.textContent = 'This lesson could not be read. Check the connection and try again.'; return; }
    const M0 = pl.lesson, styles = [], notes = [];
    let pcss = '';
    try { pcss = scopeCss(await (await fetch(DIR + 'player.css')).text(), '.shs', DIR); } catch (e) { notes.push('The slide styles could not be loaded.'); }
    const teach = pl.first.kind === 'teach' ? pl.first : pl.second, rev = reviewOf(pl);
    const order = pl.first.kind === 'teach' ? [teach, rev] : [rev, teach];
    let main = '';
    // 1 the teaching slides, 2 on a page
    if (S.print.slides) {
      const sl = teach.slides;
      for (let k = 0; k < sl.length; k += 2) {
        main += '<div class="tpage">' + (k === 0 ? `<div class="th"><b>${esc(M0.title)}</b> · Short lesson, option ${pl.opt} · Teach ${teach.min} minutes: ${esc(teach.segs.map(s => s.name + ' ' + s.min).join(', '))}</div>` : '') +
          sl.slice(k, k + 2).map((s, j) => `<div class="ts"><div class="tl"><span class="bn">${k + j + 1}</span>${esc(s.name)}${s.seg ? ' <small>· ' + esc(s.seg.name) + ' · ' + s.seg.min + ' min</small>' : ''}</div>${slideBox(s.html, styles, 700)}</div>`).join('') + '</div>';
      }
    }
    // 2 the folded assistant pages
    if (S.print.fold) {
      rev.blocks.filter(b => b.fold).forEach(b => b.pages.forEach(p => {
        main += foldPage(p, Object.assign({ cls: rev.kind }, b), M0).replace('__SLIDE__', slideBox(p.html, styles, 700));
      }));
    }
    // 3 the student sheets: each part's pages (once), then the homework
    let shCss = [], shMain = '';
    if (S.print.sheets) {
      const seen = new Set(), wraps = [];
      const add = async (M, keys, extra) => {
        const R = await sheetPages(M, keys || [], extra, notes); if (!R || !R.pages.length) return;
        if (R.img) { R.pages.forEach(x => { shMain += x; }); return; }
        const id = 'w' + wraps.length; wraps.push(id);
        const c = scopeCss(R.css, '.shsh', R.base); if (c && !shCss.includes(c)) shCss.push(c);
        const pages = R.pages.filter(x => { const k = M.slug + (extra ? ':x:' : ':s:') + x.length + x.slice(0, 400); if (seen.has(k)) return false; seen.add(k); return true; });
        if (pages.length) shMain += `<div class="shsh ${esc(R.cls)}"><div id="pages" data-level="${esc(R.level)}">${pages.join('')}</div></div>`;
      };
      for (const part of order) {
        const list = part.kind === 'teach' ? part.sheet : part.blocks.filter(b => !b.home).flatMap(b => b.sheet);
        for (const s of list) await add(s.M, s.keys, !!s.extra);
      }
      for (const b of rev.blocks.filter(b => b.home)) for (const s of b.sheet) await add(s.M, s.keys, true);
    }
    const head = `${M0.title} · Short lesson ${pl.opt}`;
    const parts = [S.print.slides && 'Teaching slides', S.print.fold && 'Assistant pages', S.print.sheets && 'Student sheets'].filter(Boolean).join(', ');
    const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="${esc(M0.url)}"><title>${esc(head)} · Print</title>
<style>${pcss}\n${styles.join('\n')}</style><style>${shCss.join('\n')}</style>
<style>
@page{size:A4 portrait;margin:0}
@font-face{font-family:Lexend;src:url(${DIR}fonts/lexend-400.woff) format('woff');font-weight:400}
@font-face{font-family:Lexend;src:url(${DIR}fonts/lexend-700.woff) format('woff');font-weight:700}
@font-face{font-family:Andika;src:url(${DIR}fonts/andika-400.woff) format('woff');font-weight:400}
@font-face{font-family:Andika;src:url(${DIR}fonts/andika-700.woff) format('woff');font-weight:700}
html,body{margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.shw{position:relative;overflow:hidden;margin:0 auto;border:1.5px solid #bbb;border-radius:4px;background:#fff}
.shs{position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0;background:#fff;overflow:hidden;font-family:Andika,'Segoe UI',sans-serif}
.shs section{display:block!important}
.tpage,.fold,.imgpage{width:210mm;height:297mm;box-sizing:border-box;background:#fff;break-after:page;page-break-after:always;overflow:hidden;position:relative}
.tpage{padding:10mm 12mm;font:13px Lexend,sans-serif;color:#1a1614}
.tpage .th{font-size:14px;margin-bottom:6mm}.ts{margin-bottom:8mm}.tl{font:700 17px Lexend,sans-serif;margin:0 0 3mm;display:flex;align-items:center;gap:8px}.tl small{font-weight:400;color:#555}
.bn{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:50%;background:#1F4E8C;color:#fff;font:700 18px Lexend,sans-serif;flex:none}
.fold{font:14px/1.35 Lexend,sans-serif;color:#1a1614}
.fold .top{position:absolute;left:0;top:0;width:210mm;height:148.5mm;transform:rotate(180deg);padding:8mm 10mm 6mm;box-sizing:border-box}
.fold .sth{display:flex;justify-content:space-between;font:700 11px Lexend,sans-serif;letter-spacing:.08em;color:#555;margin-bottom:4mm}
.fold .fl{position:absolute;left:0;right:0;top:148.5mm;border-top:1.5px dashed #888;text-align:center}.fold .fl span{position:relative;top:-9px;background:#fff;padding:0 8px;font-size:11px;color:#777}
.fold .bot{position:absolute;left:0;top:148.5mm;width:210mm;height:148.5mm;padding:7mm 10mm 7mm;box-sizing:border-box;display:flex;flex-direction:column}
.fold .bh{display:flex;align-items:center;gap:10px;font-size:15px}.fold .bh b{font-size:18px}.fold .bs{color:#555}
.fold .pp{color:#fff;border-radius:999px;padding:2px 12px;font-weight:700;font-size:13px}.pp.review{background:#B5561A}.pp.practice{background:#6A4C93}
.fold .rt{background:#fff6dc;border-radius:6px;padding:4px 10px;margin:3mm 0;font-size:13px}
.fold .its{flex:1;display:grid;grid-template-columns:1fr;gap:3mm;align-content:start;overflow:hidden}.fold .its.g2{grid-template-columns:1fr 1fr}
.fold .it{border:1.5px solid #d6cfc3;border-radius:8px;padding:3mm 4mm}
.fold .ith{display:flex;align-items:center;gap:8px;margin-bottom:2mm}.fold .ith .bn{width:46px;height:46px;font-size:24px}
.fold .il{font-weight:700;font-size:15px}.fold .ia{margin-left:auto;color:#1E7B34;font:700 20px Lexend,sans-serif;text-align:right}
.fold .ln{display:flex;gap:8px;align-items:flex-start;margin:1.5mm 0;font-size:20px}.fold .its.g2 .ln{font-size:15px}
.fold .its:not(.g2) .ia{font-size:28px}.fold .its:not(.g2) .il{font-size:18px}.fold .its:not(.g2) .tg{font-size:13px}
.fold .tg{flex:none;background:#1F4E8C;color:#fff;border-radius:5px;font-size:11.5px;font-weight:700;padding:2px 7px;margin-top:2px}.fold .tg.t2{background:#fff;color:#1F4E8C;border:1.5px solid #1F4E8C}
.fold b.g{color:#1E7B34}.fold .cb{color:#b0a898;font-style:normal;padding:0 2px}
.fold .ks{margin-top:2mm;font-size:13px;color:#4b2a85;background:#f3ecff;border-radius:6px;padding:3px 8px}
.imgpage img{width:100%;height:100%;object-fit:contain;display:block}
.shsh .page{break-after:page;page-break-after:always}
#ppbar{position:sticky;top:0;z-index:9;display:flex;gap:14px;align-items:center;background:#1d1d1d;color:#fff;padding:10px 16px;font:15px Lexend,sans-serif}
#ppbar button{font:700 17px Lexend,sans-serif;background:#ffd23f;border:0;border-radius:10px;padding:9px 18px;cursor:pointer}#ppbar small{color:#ccc}
@media screen{body{background:#666}.tpage,.fold,.imgpage,.shsh .page{margin:14px auto;box-shadow:0 4px 18px rgba(0,0,0,.4)}}
@media print{#ppbar{display:none}body{background:#fff}}
</style></head><body><div id="ppbar"><button onclick="print()">Print / Save as PDF</button><span><b>${esc(head)}</b> · ${esc(parts)}</span>${notes.length ? '<small>' + esc(notes.join(' ')) + '</small>' : ''}</div>
${main}${shMain}
<script>${FIT};shFit();
// the adult's half fits its space: the words get smaller until nothing is cut off
document.querySelectorAll('.fold .its').forEach(function (b) { var k = 1; while (b.scrollHeight > b.clientHeight + 2 && k > 0.6) { k -= 0.05; b.style.fontSize = (k * 100) + '%'; b.querySelectorAll('.ln').forEach(function (l) { l.style.fontSize = (k * (b.classList.contains('g2') ? 15 : 20)) + 'px'; }); } });
</script></body></html>`;
    try { w.document.open(); w.document.write(html); w.document.close(); } catch (e) { toast('The print document could not open: ' + e.message); }
  }

  /* ------------------------------------------------------------------ start */
  window.AwsajShort = { on: () => !!(S.on && KEEP.size > 1), open, close, setOn, setOpt, opt: () => S.opt, pos, plan: () => plan(), printRows, setPrint, print, keep: () => [...KEEP].sort((a, b) => a - b), segs: () => SEGS };
  compute();
  // the chip follows the slide; A+ builds its bar a moment later
  let tries = 0;
  (function wait() { if ($('#apNav') || $('#navPrint') || ++tries > 40) { apply(false); } else setTimeout(wait, 150); })();
  const mo = new MutationObserver(() => { if (S.on) chip(); });
  P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
  if (/(^#|&)short\b/.test(location.hash)) setTimeout(open, 600);
})();
