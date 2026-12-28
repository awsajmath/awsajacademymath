/* Short lesson (Tim, 12 Dec; mockups /mnt/project-files/large/L8/split/: PROPOSAL.md with its Update, short-lesson-split-
   options.png, assistant-pack.png, teacher-short-path.png). The full lesson is never changed: Short is a view of it.
   Groups (Tim, 13 Dec; /mnt/project-files/short-homework/PLAN.md and its mockups 1-5):
     - 2 groups: two parts, 20 minutes each at most, one after the other (one adult) or side by side (swap).
     - 3 groups (Tim, 25 Dec): three tables, 13 minutes each, so that three turns and the moving fit in 45 minutes: Review
       (the instructional assistant, folded pages), Teach (the teacher, 7 slides: Learn + I Do 7, We Do 6) and Practice (on
       their own: You Do 1, the exit ticket, then Extra Practice; a lesson with no Extra Practice: the practice sheet).
   The Group lesson (Tim, 25 Dec): the Group button on every lesson row opens the lesson at #slides&group=2 or &group=3 with
   the short lesson on; Slides opens the full lesson. The lesson parts row (partbar.js) has 2 groups, 3 groups, Who does
   what and All slides; More has "Group lesson"; this panel (the set-up) is in the Lesson menu.
   The parts:
     - REVIEW: run by the instructional assistant at a table with no board (folded stand-up pages), or by the teacher.
     - TEACHING: the teacher at the board, the same rule in every lesson: Title, Learn, I Do 1-2, We Do 1-3, You Do 1,
       Exit ticket (9 slides in most lessons), timed Learn + I Do 6, We Do 7, You Do 1 4, Exit 3 (3 groups: Learn + I Do 7, We Do 6; You Do 1 and Exit at the Practice table).
   Options (a saved setting on this device; A is the default):
     A Review + Teach: warm-up 8 + yesterday's practice 12 (3 groups: 5 + 8).
     B Get ready + Teach: warm-up 8 + this lesson's Check slides 6 + 1 or 2 problems from the ladder rung 2 grades below 6
       (3 groups: 5 + 4 + 4).
     C Mixed: warm-up 5 + yesterday's You Do 10 + one Get ready box 5 (3 groups: 4 + 6 + 3).
     D Teach + Practice: 2 groups: teaching first (with a 3 minute warm-up), then today's You Do 2-4, Extra Practice and the
       exit ticket. 3 groups: the Review / Teach / Practice rotation.
     My setup: a tick grid, rows = the lesson's parts, columns Review / Teach / Practice (3 groups) / Home; one tick per
       row, no tick = skip today; teaching parts (Check, Learn, I Do, We Do, Exit) are never ticked Home. Named and saved.
   Every option is one grid {row: part} (presets make it); the print labels, the homework box and the board all read it.
   Homework and practice (the green box): the You Do problems not reached (by label, "You Do 2, 3") + the homework paper;
   the rest the teacher says out loud; it comes back for the next day's Review. Only what was taught goes home: a cut
   teaching part moves to tomorrow's review. After class, "What did we reach?" (optional ticks, saved per lesson) only
   changes tomorrow's Review (the yesterday's practice block adds what was not reached), never today's print.
   Print (lessons/player/shortprint.js): one student packet (the long lesson's sheet pages with a label per problem, at
   print time only; papers) and one adult set (slides, folded pages, keys, the homework note).
   Folded assistant page (A4, one fold): the top half prints upside down and faces the students when the page stands on
   the table; the bottom half is the adult's. A key skill / why line per problem comes later: the optional file
   lessons/_kit/assistant/<slug>.json {"slug": ..., "lines": {"<problem key, e.g. youdo-3>": "Key skill: ... Why: ..."}}
   (listed in lessons/_kit/assistant/index.json, made by lessons/_kit/short_data.py). No file, no line: nothing shows.
   Data: lessons/player/shortprev.json (the lesson before, per pacing and for the pathway) and lessons/player/ladders.json
   (prerequisite rungs), both made by lessons/_kit/short_data.py. Pacing: awsajAssess:pace; pathway: ?pw= / #pw= or
   localStorage awsaj_pathway (as seqbar.js). Saved: localStorage awsajShort. Opened by the Lesson menu's "Short lesson"
   (aplus.js), by #short on the address (the old Group view, group.html, sends teachers here) and by the Short chip.
   API: window.AwsajShort = { on, open, close, setOn, setOpt, setGroups, groups, opt, pos, plan, grid, setCell, saveSetup,
     useSetup, setups, homework, setReached, printRows, setPrint, print, keep, segs } */
(function () {
  'use strict';
  if (window.AwsajShort) return;
  const P = window.AwsajPlayer;
  if (!P || !P.slides || !P.nav) return;
  const L = window.LESSON || {};
  const HERE = (document.currentScript && document.currentScript.src) || '';
  const DIR = HERE ? HERE.slice(0, HERE.lastIndexOf('/') + 1) : new URL('../player/', location.href).href;
  const LESSONS = new URL('../', DIR).href;                      // .../lessons/
  const SITE = new URL('../', LESSONS).href;                     // the site root
  const SLUG = (location.pathname.match(/\/lessons\/([^/]+)\/(?:index\.html)?$/) || [])[1] || '';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const LU = n => window.AwsajIcons ? window.AwsajIcons.svg(n, { cls: 'lu' }) : '';
  const toast = t => { try { P.nav.toast(t); } catch (e) { } };
  const fmtMin = m => { const r = Math.round(m * 10) / 10; return String(r); };

  /* ------------------------------------------------------------------ the saved setting */
  const KEY = 'awsajShort';
  // minutes of each review / practice piece, per option and number of groups (Tim's decision 2, 13 Dec)
  const REVMIN = {
    A: { 2: { warm: 8, yday: 12 }, 3: { warm: 5, yday: 8 } },
    B: { 2: { warm: 8, check: 6, ladder: 6 }, 3: { warm: 5, check: 4, ladder: 4 } },
    C: { 2: { warm: 5, yday: 10, ladder1: 5 }, 3: { warm: 4, yday: 6, ladder1: 3 } },
    D: { 2: { warm3: 3, youdo: 10, xp: 6, exit: 4 }, 3: { warm: 5, yday: 8 } }
  };
  const OPTS = {
    A: { name: 'Review + Teach', tag: 'Default', line: 'Review looks back: the warm-up, then yesterday\'s practice. Teach is today\'s short lesson.',
      res: g => [['warm', 'Warm-up', REVMIN.A[g].warm], ['yday', 'Yesterday\'s practice', REVMIN.A[g].yday], ['home', 'Homework: the homework paper + You Do not reached', 0]] },
    B: { name: 'Get ready + Teach', line: 'Review looks down the ladder: the warm-up, the Check slides and 2 problems from 2 grades below.',
      res: g => [['warm', 'Warm-up', REVMIN.B[g].warm], ['check', 'Check slides', REVMIN.B[g].check], ['ladder', 'Get ready: 2 problems from 2 grades below', REVMIN.B[g].ladder], ['home', 'Homework: the homework paper + You Do not reached', 0]] },
    C: { name: 'Mixed', line: 'Review does a bit of both: the warm-up, yesterday\'s practice and one Get ready box.',
      res: g => [['warm', 'Warm-up', REVMIN.C[g].warm], ['yday', 'Yesterday\'s practice', REVMIN.C[g].yday], ['ladder1', 'Get ready: 1 problem from 2 grades below', REVMIN.C[g].ladder1], ['home', 'Homework: the homework paper + You Do not reached', 0]] },
    D: { name: 'Teach + Practice', line: 'Teach first, then practice today\'s lesson: You Do 2-4, Extra Practice, the exit ticket.',
      line3: 'With 3 groups: the Review / Teach / Practice rotation. Practice is You Do 1, the exit ticket and Extra Practice.',
      note: 'Best one after the other, not as a swap: in a swap, one group would practice before it is taught.',
      res: g => g === 3 ? [['warm', 'Warm-up', REVMIN.D[3].warm], ['yday', 'Yesterday\'s practice', REVMIN.D[3].yday], ['home', 'Homework: the homework paper + You Do not reached', 0]]
        : [['warm3', 'Warm-up (3 min, at the start)', 3], ['youdo', 'You Do 2-4', 10], ['xp', 'Extra Practice', 6], ['exit', 'Exit ticket', 4]] },
    M: { name: 'My setup', line: 'Check which parts go in each group. Save it with a name.', res: () => [] }
  };
  const COLS = ['review', 'teach', 'practice', 'home'];
  const COLNAME = { review: 'Review', teach: 'Teach', practice: 'Practice', home: 'Home', skip: 'Not today' };
  const rd = () => { try { return JSON.parse(localStorage.getItem(KEY) || 'null') || {}; } catch (e) { return {}; } };
  // the short lesson is on in THIS tab only: Group turns it on (#group), Slides opens the full lesson; a reload keeps what the
  // teacher last picked, and so does the next lesson opened in the same tab from the unit list
  const ONK = 'awsajShortOn', HASH = location.hash.slice(1).split('&');
  const askGroup = (HASH.find(x => /^(group|short)(=\d)?$/.test(x)) || ''), askN = +(askGroup.split('=')[1] || 0);
  const reloaded = (() => { try { return performance.getEntriesByType('navigation')[0].type === 'reload'; } catch (e) { return false; } })();
  const wasOn = (() => { try { return sessionStorage.getItem(ONK); } catch (e) { return null; } })();
  const startOn = reloaded && wasOn != null ? wasOn === '1' : askGroup ? true : HASH.includes('slides') || HASH.includes('extra') || HASH.includes('mastery') ? false : wasOn === '1';
  let S = (() => { const s = rd(); return { on: startOn, opt: OPTS[s.opt] ? s.opt : 'A', res: s.res && typeof s.res === 'object' ? s.res : {},
    groups: !reloaded && (askN === 2 || askN === 3) ? askN : s.groups === 3 ? 3 : 2, lvl: s.lvl === 'support' ? 'support' : 'core', xpPages: !!s.xpPages, xpSheet: s.xpSheet !== false,
    my: s.my && typeof s.my === 'object' && s.my.grid ? s.my : null, setups: s.setups && typeof s.setups === 'object' ? s.setups : {},
    reached: s.reached && typeof s.reached === 'object' ? s.reached : {},
    print: Object.assign({ slides: true, foldR: true, foldT: true, foldP: true, keys: true, note: true, dbl: false }, s.print || {}) }; })();
  const save = () => { try { sessionStorage.setItem(ONK, S.on ? '1' : '0'); localStorage.setItem(KEY, JSON.stringify(Object.assign({}, S, { on: undefined }))); } catch (e) { } };
  const resOn = (o, k) => !(S.res[o] && S.res[o][k] === false);
  const G = () => S.groups;
  const GMIN = () => S.groups === 3 ? 13 : 20;

  // the Extra practice sheet (lessons/player/xpsheet.js): on when this lesson has taught problem types the problem maker can
  // make (its available() answers a promise: ensureXps keeps the answer)
  const XPS = () => window.AwsajXpSheet && typeof window.AwsajXpSheet.build === 'function' ? window.AwsajXpSheet : null;
  let xpsAvail = false;
  const xpsOn = () => !!XPS() && xpsAvail;
  function loadScript(src, test) {
    return new Promise(res => { if (test()) return res(true); const sc = document.createElement('script'); sc.src = src; sc.onload = () => res(test()); sc.onerror = () => res(false); document.head.appendChild(sc); });
  }
  let xpsP = null;
  const ensureXps = () => xpsP || (xpsP = loadScript(DIR + 'xpsheet.js', () => !!XPS())
    .then(ok => ok && XPS().available ? Promise.resolve(XPS().available()) : ok).then(v => (xpsAvail = !!v)).catch(() => (xpsAvail = false)));
  let printP = null;
  const ensurePrint = () => printP || (printP = loadScript(DIR + 'shortprint.js', () => !!window.AwsajShortPrint));
  const ensureFlu = () => loadScript(DIR + 'fluencypage.js', () => !!window.AwsajFluencyPage);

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
      exit3: list.filter(s => s.sec === 'I Do' && !isXp(s)).findIndex(s => s.el && s.el.hasAttribute('data-exit-skill')) === 2,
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
  const keysOf = (M, pfx, xp) => Object.keys(M.L.guideProblems || {}).filter(k => k.startsWith(pfx + '-') && (/^Extra Practice/i.test(M.L.guideProblems[k].label || '') === !!xp)).sort((a, b) => num(a) - num(b));
  const xpKeys = M => Object.keys(M.L.guideProblems || {}).filter(k => /^Extra Practice/i.test(M.L.guideProblems[k].label || '')).sort((a, b) => (+(M.L.guideProblems[a].label.match(/\d+/) || [0])[0]) - (+(M.L.guideProblems[b].label.match(/\d+/) || [0])[0]));
  // a problem's label without its stars ("You Do 2 ★★" -> "You Do 2"); its number ("2")
  const labelOf = (M, key, fb) => String(((M.L.guideProblems || {})[key] || {}).label || fb || '').replace(/\s*★+/g, '').trim();
  const numOf = s => (String(s).match(/(\d+)\s*$/) || [])[1] || '';
  const range = (a, b) => a === b ? String(a) : a + '-' + b;

  /* ------------------------------------------------------------------ the rows: a lesson's parts, for every option
     row = { id, name, kind ('sheet' | 'yday' | 'paper' | 'xp' | 'xps'), keys, teachOnly, min: {2, 3}, idx (slide indexes),
     youdo (You Do number), lesson (the lesson the keys belong to) } */
  const MIN = { warm: [8, 5], yday: [12, 8], check: [6, 4], learn: [2, 3], ido12: [4, 4], ido3: [4, 3], wedo13: [7, 6], wedo4: [4, 3],
    youdo1: [4, 3], youdo: [3, 3], exit: [3, 2], flu: [15, 8], xp: [6, 8], xps: [10, 10] };
  const mm = k => ({ 2: MIN[k][0], 3: MIN[k][1] });
  function rowsOf(M, PM) {
    const C = M.C, rows = [];
    const add = r => { rows.push(Object.assign({ kind: 'sheet', keys: [], idx: [], teachOnly: false, lesson: M }, r)); };
    const kk = pfx => keysOf(M, pfx, false);
    if (C.warm != null || kk('warm').length) add({ id: 'warm', name: 'Warm-up', sub: (kk('warm').length || 4) + ' boxes on the sheet', keys: kk('warm').length ? kk('warm') : ['warm'], min: mm('warm'), idx: C.warm != null ? [C.warm] : [] });
    if (PM) { const yk = keysOf(PM, 'youdo', false), n = yk.length || PM.C.youdo.length;
      add({ id: 'yday', name: 'Yesterday\'s practice', sub: (n ? 'You Do ' + range(1, n) + ' · ' : '') + PM.title, kind: 'yday', keys: yk, min: mm('yday'), idx: PM.C.youdo.slice(0, 1), lesson: PM }); }
    if (C.check != null || kk('pre').length) add({ id: 'check', name: 'Check', sub: 'Check slides', keys: kk('pre'), teachOnly: true, min: mm('check'), idx: C.check != null ? [C.check] : [] });
    if (C.learn.length || (M.L.guideProblems || {}).learn) add({ id: 'learn', name: 'Learn', keys: ['learn'], teachOnly: true, min: mm('learn'), idx: C.learn.slice(0, 1) });
    const ik = kk('ido'), ni = Math.max(ik.length, C.ido.length);
    // a lesson that teaches the exit skill in I Do 3 (its slide has data-exit-skill): the group lesson shows I Do 1 and 3
    const in3 = C.exit3 && ni > 2, two = a => a.filter((x, i) => i === 0 || i === (in3 ? 2 : 1)), more = a => a.filter((x, i) => i > 2 || i === (in3 ? 1 : 2));
    if (ni) add({ id: 'ido12', name: in3 ? 'I Do 1 and 3' : 'I Do ' + range(1, Math.min(2, ni)), keys: two(ik), teachOnly: true, min: mm('ido12'), idx: two(C.ido) });
    if (ni > 2) add({ id: 'ido3', name: in3 ? 'I Do 2' + (ni > 3 ? ', ' + range(4, ni) : '') : 'I Do ' + range(3, ni), keys: more(ik), teachOnly: true, min: mm('ido3'), idx: more(C.ido) });
    const wk = kk('wedo'), nw = Math.max(wk.length, C.wedo.length);
    if (nw) add({ id: 'wedo13', name: 'We Do ' + range(1, Math.min(3, nw)), keys: wk.slice(0, 3), teachOnly: true, min: mm('wedo13'), idx: C.wedo.slice(0, 3) });
    if (nw > 3) add({ id: 'wedo4', name: 'We Do ' + range(4, nw), keys: wk.slice(3), teachOnly: true, min: mm('wedo4'), idx: C.wedo.slice(3) });
    const yk = kk('youdo'), ny = Math.max(yk.length, C.youdo.length);
    for (let k = 1; k <= ny; k++) {
      const key = yk[k - 1], g = (M.L.guideProblems || {})[key] || {};
      add({ id: 'youdo:' + k, name: labelOf(M, key, 'You Do ' + k), stars: (String(g.label || '').match(/★+/) || [''])[0], youdo: k, keys: key ? [key] : [], min: mm(k === 1 ? 'youdo1' : 'youdo'), idx: C.youdo[k - 1] != null ? [C.youdo[k - 1]] : [] });
    }
    if (C.exit.length || kk('exit').length) add({ id: 'exit', name: 'Exit ticket', keys: kk('exit').length ? kk('exit') : ['exit-0'], teachOnly: true, min: mm('exit'), idx: C.exit.slice(0, 1) });
    add({ id: 'flu', name: 'Fluency page', sub: 'Practice sheet: the warm-up paper on the front', kind: 'paper', min: mm('flu') });
    if (C.xp.length || xpKeys(M).length || M.L.extraHtml || M.L.extra) add({ id: 'xp', name: 'Extra Practice', sub: (xpKeys(M).length ? xpKeys(M).length + ' problems · ' : '') + 'the Extra Practice pages', kind: 'xp', keys: xpKeys(M), min: mm('xp'), idx: C.xp.slice(0, 1) });
    add({ id: 'xps', name: 'Extra practice sheet', sub: 'for homework or independent work', kind: 'xps', min: mm('xps') });
    return rows;
  }
  const rowMin = r => r.min[G()] || 0;

  /* ------------------------------------------------------------------ an option -> the grid {row id: part}
     part: review | teach | practice | home | '' (not today) */
  function preset(opt, g, rows) {
    const out = {}, has = id => rows.some(r => r.id === id), on = k => resOn(opt, k);
    rows.forEach(r => { out[r.id] = ''; });
    ['learn', 'ido12', 'wedo13', 'youdo:1', 'exit'].forEach(id => { if (has(id)) out[id] = 'teach'; });
    const look = opt === 'A' || opt === 'C' || (opt === 'D' && g === 3);
    if (opt !== 'D' || g === 3) {
      if (on('warm')) out.warm = 'review';
      if (look && on('yday') && has('yday')) out.yday = 'review';
      if (opt === 'B' && on('check')) out.check = 'review';
      if (on('home')) rows.filter(r => r.youdo > 1).forEach(r => { out[r.id] = 'home'; });
      // 3 groups: the teacher keeps Learn, I Do 1-2 and We Do 1-3; You Do 1, the exit ticket and Extra Practice are done at
      // the Practice table (no Extra Practice in this lesson: the practice sheet)
      if (g === 3) { ['youdo:1', 'exit', 'xp'].forEach(id => { if (has(id)) out[id] = 'practice'; }); if (!has('xp')) out.flu = 'practice'; }
      if (g !== 3 && has('xp') && S.xpPages && on('home')) out.xp = 'home';
      if (S.xpSheet && on('home')) out.xps = 'home';
    } else {                                          // D, 2 groups: teach (with the warm-up), then practice
      if (on('warm3')) out.warm = 'teach';
      rows.filter(r => r.youdo > 1).forEach(r => { out[r.id] = r.youdo <= 4 ? (on('youdo') ? 'practice' : '') : 'home'; });
      if (has('exit')) out.exit = on('exit') ? 'practice' : '';
      if (has('xp')) out.xp = on('xp') ? 'practice' : '';
      if (S.xpSheet) out.xps = 'home';
    }
    if (!xpsOn()) out.xps = '';
    return out;
  }
  // a saved setup is kept by position (warm, ido12, youdo:3...), so it works in every lesson; a You Do it has no tick
  // for (a lesson with more You Do problems) takes the tick of the last You Do it has
  function fromSetup(grid, rows) {
    const out = {}, lastY = Object.keys(grid || {}).filter(k => /^youdo:\d+$/.test(k)).sort((a, b) => num(a.replace(':', '-')) - num(b.replace(':', '-'))).pop();
    rows.forEach(r => { let v = (grid || {})[r.id]; if (v == null && r.youdo && lastY) v = grid[lastY]; out[r.id] = COLS.includes(v) ? v : ''; });
    rows.forEach(r => { if (r.teachOnly && out[r.id] === 'home') out[r.id] = ''; });
    if (G() === 2) rows.forEach(r => { if (out[r.id] === 'practice') out[r.id] = ''; });
    if (!xpsOn()) out.xps = '';
    return out;
  }
  const gridFor = rows => S.opt === 'M' ? fromSetup((S.my || {}).grid || preset('A', G(), rows), rows) : preset(S.opt, G(), rows);

  // the teaching part on the board: Title + the rows ticked Teach (D, 2 groups: the 3 minute warm-up first)
  function teachPlan(M, rows, grid) {
    const C = M.C, T = id => grid[id] === 'teach', R = id => rows.find(r => r.id === id), segs = [];
    if (T('warm') && C.warm != null) segs.push({ name: 'Warm-up', min: S.opt === 'D' && G() === 2 ? 3 : rowMin(R('warm')), idx: [C.warm] });
    if (T('check') && C.check != null) segs.push({ name: 'Check', min: rowMin(R('check')), idx: [C.check] });
    const lead = [C.title].concat(...['learn', 'ido12', 'ido3'].filter(T).map(id => R(id).idx)).filter(x => x != null);
    const leadMin = ['learn', 'ido12', 'ido3'].filter(T).reduce((a, id) => a + rowMin(R(id)), 0);
    segs.push({ name: 'Learn + I Do', min: leadMin, idx: lead });
    const we = ['wedo13', 'wedo4'].filter(T);
    if (we.length) segs.push({ name: 'We Do', min: we.reduce((a, id) => a + rowMin(R(id)), 0), idx: [].concat(...we.map(id => R(id).idx)) });
    const yd = rows.filter(r => r.youdo && T(r.id));
    if (yd.length) segs.push({ name: yd.length === 1 && yd[0].youdo === 1 ? 'You Do 1' : 'You Do ' + yd.map(r => r.youdo).join(', '), min: yd.reduce((a, r) => a + rowMin(r), 0), idx: [].concat(...yd.map(r => r.idx)) });
    if (T('exit') && C.exit.length) segs.push({ name: 'Exit ticket', min: rowMin(R('exit')), idx: [C.exit[0]] });
    if (T('xp') && C.xp.length) segs.push({ name: 'Extra Practice', min: rowMin(R('xp')), idx: C.xp.slice() });
    const idx = [...new Set(segs.flatMap(s => s.idx))].sort((a, b) => a - b);
    return { segs: segs.filter(s => s.idx.length), idx };
  }

  /* ------------------------------------------------------------------ the live deck: the short path on the board */
  const live = () => P.slides.map(el => ({ sec: el.dataset.sec || '', bar: barOf(el), el }));
  let LIVE = null, KEEP = new Set(), SEGS = [];
  function compute() {
    LIVE = classify(live());
    const M = { slug: SLUG, L, list: live(), C: LIVE, lines: {} }, rows = rowsOf(M, null);
    const t = teachPlan(M, rows, gridFor(rows)); KEEP = new Set(t.idx); SEGS = t.segs;
  }
  // Tim, 25 Dec: with 2 or 3 groups every part stays in the lesson parts, gray when it is outside the plan, and opens with a
  // tap (extra time: the warm-up, the homework). There Next and Back walk that part; past its end they go back to the plan,
  // to the slide the teacher left (in a part the plan has begun, such as You Do 2: to the next slide of the plan)
  let left = -1;
  const partIdx = c => { const pt = (window.AwsajParts && window.AwsajParts.plan ? window.AwsajParts.plan() : []).find(p => p.idx.includes(c)); return pt ? pt.idx : [c]; };
  function outside(d) {
    const c = P.nav.cur(); if (KEEP.has(c)) { left = c; return null; }
    const pt = partIdx(c), j = pt[pt.indexOf(c) + d]; if (j != null && !KEEP.has(j)) return j;
    if (pt.some(i => KEEP.has(i))) return null;
    return KEEP.has(left) ? left : Math.min(...KEEP);   // no slide of this plan yet (3 groups picked on the exit ticket): its first one
  }
  function apply(jump) {
    compute();
    const on = S.on && KEEP.size > 1;
    if (!on) left = -1;
    if (!(window.AwsajCatch && window.AwsajCatch.on)) P.skip(on ? (i => !KEEP.has(i)) : null, on ? outside : null);   // catchup.js: its own order
    document.documentElement.classList.toggle('short-on', on);
    if (on && jump !== false && P.nav.mode() === 'slides' && !KEEP.has(P.nav.cur())) P.nav.go(Math.min(...KEEP));
    chip();
    try { window.AwsajAplus && window.AwsajAplus.renderPos && window.AwsajAplus.renderPos(); } catch (e) { }
    try { window.AwsajNav && window.AwsajNav.render && window.AwsajNav.render(); } catch (e) { }
    try { window.AwsajParts && window.AwsajParts.render && window.AwsajParts.render(); } catch (e) { }
  }
  const pos = () => { const k = [...KEEP].sort((a, b) => a - b), i = k.indexOf(P.nav.cur()); return i >= 0 ? 'slide ' + (i + 1) + ' / ' + k.length : 'extra slide'; };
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
    return (window.awsajLessonOf && window.awsajLessonOf(text)) || {};   // databundles.js: packed on the live site, plain in the repo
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
  // the lesson's "I can" line (on its sheet) and its papers (lessons/papers/<slug>/parts.json)
  const icanCache = {}, partsCache = {};
  function icanOf(M) {
    if (icanCache[M.slug]) return icanCache[M.slug];
    const src = M.L.sheetHtml || (/\.html?$/i.test(M.L.sheet || '') ? M.L.sheet : '');
    return (icanCache[M.slug] = !src ? Promise.resolve('') : fetch(new URL(src, M.url).href).then(r => r.ok ? r.text() : '').then(t => {
      const m = t.match(/<div class="ican">([\s\S]*?)<\/div>/); return m ? m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim() : ''; }).catch(() => ''));
  }
  function papersOf(slug) {
    if (partsCache[slug]) return partsCache[slug];
    return (partsCache[slug] = json(LESSONS + 'papers/' + encodeURIComponent(slug) + '/parts.json').then(pj => {
      const out = {}; ((pj && pj.parts) || []).forEach(p => { out[p.key] = p.levels || {}; }); return out; }));
  }
  // a paper's file at the chosen level (Core / Support; Core when the lesson has no Support paper)
  const paperSrc = (pp, key) => { const l = (pp || {})[key] || {}; return l[S.lvl] || l.core || ''; };
  const paperUrl = (src, key) => LESSONS + 'paper/?src=' + encodeURIComponent(src) + (key ? '&view=key' : '') + '&print=sheet.html';

  /* ------------------------------------------------------------------ problems: pages with their adult lines */
  // the Class echo script of a problem: "idea / chunks | answer line [x]" (lessons/_kit/students_say.py)
  function echo(M, key) {
    const g = (M.L.guideProblems || {})[key]; if (!g) return null;
    const h = g.html || '';
    const m = h.match(/Students say:\s*[“"]([^”"]*)[”"]/);
    if (m) { const [a, b] = m[1].split('|'); return { say: (a || '').trim(), then: (b || '').trim() }; }
    const t = h.match(/<h4>(?:Tell students|Teacher words|Say)<\/h4>\s*<p>([\s\S]*?)<\/p>/i);
    return t ? { say: t[1].replace(/<[^>]+>/g, '').trim(), then: '' } : null;
  }
  function item(M, key, n, answer, fallback) {
    const g = (M.L.guideProblems || {})[key] || {};
    const e = echo(M, key) || {};
    return { key, n: String(n || '').trim(), label: g.label || fallback || '', answer: String(answer || '').replace(/^\s*(Answer:|=)\s*/i, '').trim(), say: e.say || '', then: e.then || '', ks: M.lines[key] || '' };
  }
  // an answer's text on one line: a stacked fraction is "1/3", never "13"; a mixed number keeps its space ("2 1/3")
  function flat(el) {
    const t = el.cloneNode(true);
    $$('.sfrac', t).forEach(f => { const n = $('.fn', f), d = $('.fd', f), p = f.previousSibling; if (n && d) f.replaceWith((p && /\d$/.test(p.textContent) ? ' ' : '') + n.textContent.trim() + '/' + d.textContent.trim()); });
    return t.textContent;
  }
  const flatHtml = h => { if (!/sfrac/.test(h)) return h; const d = document.createElement('div'); d.innerHTML = h; return flat(d); };
  // a slide with one problem (I Do, We Do, You Do, Extra Practice)
  function onePage(M, i, key, part) {
    const s = M.list[i]; if (!s) return null;
    const b = $('.badge', s.el), a = $('.answer', s.el);
    return { lesson: M, idx: i, html: s.el.outerHTML, ansHtml: null, part, items: [item(M, key, b ? b.textContent : '', a ? flat(a) : '')], keys: key ? [key] : [] };
  }
  // a grid slide (Warm-up: 4 boxes; Check: 3 boxes); the answers slide for Show answer
  function gridPage(M, i, iA, pfx, cellSel, part) {
    const s = M.list[i]; if (!s) return null;
    const cells = $$(cellSel, s.el), aCells = iA != null ? $$('.acell, .ccell', M.list[iA].el) : [];
    const items = cells.map((c, k) => {
      const key = pfx + '-' + k, b = $('.badge', c);
      let ans = pfx === 'warm' && M.L.warm4 && M.L.warm4[k] ? flatHtml(M.L.warm4[k].a) : '';
      const ac = aCells[k];
      if (!ans && ac) { const av = $('.aval', ac); ans = av ? flat(av) : $$('[data-an]', ac).map(x => x.dataset.an).join(', '); }
      if (!ans) ans = $$('[data-an]', c).map(x => x.dataset.an).join(', ');
      return item(M, key, b ? b.textContent : k + 1, ans, (pfx === 'warm' ? 'Warm-up ' : 'Check ') + (b ? b.textContent : k + 1));
    });
    return { lesson: M, idx: i, html: s.el.outerHTML, ansHtml: iA != null ? M.list[iA].el.outerHTML : null, part, items, keys: items.map(x => x.key) };
  }
  function exitPage(M, part) {
    const i = M.C.exit[0]; if (i == null) return null;
    const s = M.list[i], c = $('.ecell', s.el) || s.el, b = $('.badge', c), a = $('.answer', s.el);
    const key = keysOf(M, 'exit', false)[0] || 'exit-0';
    return { lesson: M, idx: i, html: s.el.outerHTML, ansHtml: null, part, items: [item(M, key, b ? b.textContent : '1', a ? flat(a) : '', 'Exit ticket')], keys: [key] };
  }
  const youdoPages = (M, from, to, part) => { const ks = keysOf(M, 'youdo', false); return M.C.youdo.slice(from, to).map((i, k) => onePage(M, i, ks[from + k], part)).filter(Boolean); };
  const warmPage = (M, part) => M.C.warm != null ? gridPage(M, M.C.warm, M.C.warmA, 'warm', '.wcell', part) : null;
  const checkPage = (M, part) => M.C.check != null ? gridPage(M, M.C.check, M.C.checkA, 'pre', '.ccell', part) : null;
  // the slide pages of a row (one per problem; a grid slide for the warm-up and the Check)
  function rowPages(r, part) {
    const M = r.lesson;
    if (r.id === 'warm') { const p = warmPage(M, part); return p ? [p] : []; }
    if (r.id === 'check') { const p = checkPage(M, part); return p ? [p] : []; }
    if (r.id === 'yday') return youdoPages(M, 0, 4, part);
    if (r.id === 'exit') { const p = exitPage(M, part); return p ? [p] : []; }
    if (r.id === 'learn') return r.idx.map(i => onePage(M, i, 'learn', part)).filter(Boolean);
    if (r.id === 'xp') { const ks = xpKeys(M); return M.C.xp.map((i, k) => onePage(M, i, ks[k], part)).filter(Boolean); }
    return r.idx.map((i, k) => onePage(M, i, r.keys[k], part)).filter(Boolean);
  }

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

  /* ------------------------------------------------------------------ the plan: the grid, its parts, the homework
     part = { kind: review | teach | practice, name, min, blocks: [block] (teach: segs + slides) }
     block = { id, name, sub, min, pages: [page], fold, sheet: [{M, keys}], paper, note }
     map = { slug: { key: part } } (part: review | teach | practice | home | skip): the print labels */
  const PARTKIND = { review: 'Review', teach: 'Teach', practice: 'Practice' };
  const planKey = () => [S.opt, S.groups, S.lvl, S.xpPages, S.xpSheet, xpsOn(), JSON.stringify(S.res[S.opt] || {}), S.opt === 'M' ? JSON.stringify(S.my || {}) : ''].join('|');
  async function plan() {
    const opt = S.opt, g = G(), O = OPTS[opt];
    const M = await loadLesson(SLUG); if (!M) return null;
    const ps = await prevSlug(), PM0 = await loadLesson(ps);
    const PM = PM0;
    const rows = rowsOf(M, PM), grid = gridFor(rows), R = id => rows.find(r => r.id === id);
    const T = teachPlan(M, rows, grid);
    const rm = REVMIN[opt] && REVMIN[opt][g] || {};
    const minFor = r => opt !== 'M' && rm[r.id] != null ? rm[r.id] : rowMin(r);
    const teach = { kind: 'teach', name: 'Teach', min: T.segs.reduce((a, s) => a + s.min, 0), segs: T.segs,
      slides: T.idx.map(i => ({ M, idx: i, html: M.list[i].el.outerHTML, bar: M.list[i].bar, name: slideName(M.list[i]), seg: T.segs.find(s => s.idx.includes(i)) })),
      sheet: [{ M, keys: rows.filter(r => grid[r.id] === 'teach' && r.lesson === M).flatMap(r => r.keys) }], blocks: [] };
    // tomorrow's review: what was not reached yesterday (the after-class ticks) joins yesterday's practice
    const missed = PM && Array.isArray(S.reached[PM.slug]) ? S.reached[PM.slug].filter(k => k === 'learn' || keysOf(PM, k.replace(/-\d+$/, ''), false).indexOf(k) >= 0) : [];
    const block = (r, part) => {
      const b = { id: r.id, name: r.id === 'yday' ? 'Yesterday\'s practice' : r.id === 'check' ? 'Check slides' : r.name, sub: r.id === 'yday' ? PM.title : r.sub || '', min: minFor(r), pages: [], fold: true, sheet: [], row: r };
      if (r.kind === 'paper') return Object.assign(b, { name: 'Practice sheet', sub: 'Front: the warm-up paper. Back: the fluency page.', paper: 'flu', fold: false });
      if (r.kind === 'xps') return Object.assign(b, { paper: 'xps', fold: false });
      b.pages = rowPages(r, b.name);
      b.sheet = r.kind === 'xp' ? [{ M, extra: true }] : [{ M: r.lesson, keys: r.keys }];
      if (r.kind === 'xp') b.fold = false;
      if (r.id === 'yday' && missed.length) {
        const add = [];
        missed.forEach(k => { if (r.keys.includes(k)) return; const pf = k.replace(/-\d+$/, ''), list = PM.C[pf === 'pre' ? 'check' : pf] || [];
          const ks = keysOf(PM, pf, false), i = Array.isArray(list) ? list[ks.indexOf(k)] : null;
          const p = i != null ? onePage(PM, i, k, 'Not reached yesterday') : null; if (p) add.push(p); });
        b.pages = add.concat(b.pages); b.sheet.push({ M: PM, keys: missed });
        b.note = 'Not reached yesterday, added first: ' + missed.map(k => labelOf(PM, k, k)).join(', ') + '.';
      }
      return b;
    };
    const ORDER = ['warm', 'yday', 'check'];
    const rank = r => ORDER.indexOf(r.id) >= 0 ? ORDER.indexOf(r.id) : r.id === 'exit' ? 99 : 9;
    const sorted = col => rows.map((r, i) => [r, i]).filter(x => grid[x[0].id] === col).sort((a, b) => rank(a[0]) - rank(b[0]) || a[1] - b[1]).map(x => x[0]);
    const parts = [];
    // Review
    const rev = { kind: 'review', name: 'Review', blocks: sorted('review').map(r => block(r, 'review')) };
    if (opt === 'A' || opt === 'C' || (opt === 'D' && g === 3)) {
      if (!PM && resOn(opt, 'yday')) rev.blocks.push({ id: 'yday', name: 'Yesterday\'s practice', min: rm.yday || 0, pages: [], fold: true, sheet: [], note: 'There is no lesson before this one in the pacing. Use the warm-up and the Check slides.' });
    }
    const lk = opt === 'B' ? 'ladder' : opt === 'C' ? 'ladder1' : null;
    let ladder = [];
    if (lk && resOn(opt, lk)) {
      const want = lk === 'ladder' ? 2 : 1, rs = await rungs(2), pages = [], sheet = [];
      const Ms = (await Promise.all(rs.map(loadLesson))).filter(Boolean);
      Ms.forEach(Rr => { youdoPages(Rr, 0, Ms.length === 1 ? want : 1, 'Get ready').forEach(p => pages.push(p)); });
      const use = pages.slice(0, want);
      Ms.forEach(Rr => { const ks = use.filter(p => p.lesson === Rr).flatMap(p => p.keys); if (ks.length) sheet.push({ M: Rr, keys: ks }); });
      ladder = sheet;
      rev.blocks.push({ id: lk, name: 'Get ready', sub: [...new Set(use.map(p => p.lesson.title))].join(', '), min: rm[lk] || 0, pages: use, fold: true, sheet,
        note: use.length ? '' : (gradeOf(SLUG) <= 0 ? 'PK4 has no rung below it.' : 'No ladder rung was found for this lesson.') });
    }
    rev.min = rev.blocks.reduce((a, b) => a + b.min, 0);
    // Practice
    // with 3 groups the exit ticket comes before Extra Practice: a group that has less time still does it
    const inOrder = g => { const a = sorted(g); return G() === 3 ? a.sort((p, q) => (p.id === 'xp') - (q.id === 'xp')) : a; };
    const prac = { kind: 'practice', name: 'Practice', blocks: inOrder('practice').map(r => block(r, 'practice')) };
    if (opt === 'D' && g === 2) prac.blocks.forEach(b => { if (b.row && b.row.youdo) b.min = 0; });
    if (opt === 'D' && g === 2) { const yd = prac.blocks.filter(b => b.row && b.row.youdo); if (yd.length) { const first = prac.blocks.indexOf(yd[0]);
      const merged = { id: 'youdo', name: 'You Do ' + range(yd[0].row.youdo, yd[yd.length - 1].row.youdo), min: rm.youdo || 10, pages: yd.flatMap(b => b.pages), fold: true, sheet: [{ M, keys: yd.flatMap(b => b.row.keys) }] };
      prac.blocks = prac.blocks.filter(b => !yd.includes(b)); prac.blocks.splice(first, 0, merged); } }
    prac.min = prac.blocks.reduce((a, b) => a + b.min, 0);
    // the order of the parts on screen (and in the rotation)
    if (opt === 'D' && g === 2) parts.push(teach, prac);
    else { parts.push(rev, teach); if (g === 3) parts.push(prac); else if (prac.blocks.length) parts.push(prac); }
    if (opt === 'M' && !rev.blocks.length) parts.splice(parts.indexOf(rev), 1);
    // Home
    const home = rows.filter(r => grid[r.id] === 'home');
    // the print labels
    const map = {}, put = (slug, k, v) => { (map[slug] = map[slug] || {})[k] = v; };
    rows.forEach(r => { if (r.kind === 'paper' || r.kind === 'xps') return; r.keys.forEach(k => put(r.kind === 'xp' ? M.slug + ':x' : r.lesson.slug, k, grid[r.id] || 'skip')); });
    if (PM && grid.yday) missed.forEach(k => put(PM.slug, k, grid.yday));
    ladder.forEach(s => s.keys.forEach(k => put(s.M.slug, k, 'review')));
    const pp = await papersOf(SLUG), ican = await icanOf(M);
    const hwOn = opt === 'M' || (opt === 'D' && g === 2) || resOn(opt, 'home');
    return { opt, groups: g, lesson: M, prev: PM, rows, grid, parts, map, home, teach, rev, prac, ican, papers: pp, homework: hwOn && paperSrc(pp, 'homework') ? paperSrc(pp, 'homework') : '',
      warmup: paperSrc(pp, 'warmup'), first: parts[0], second: parts[1], name: opt === 'M' ? ((S.my && S.my.name) || 'My setup') : OPTS[opt].name, O };
  }
  const reviewOf = pl => pl.rev && pl.rev.blocks.length ? pl.rev : pl.prac;

  /* ------------------------------------------------------------------ the homework box: what goes home, what moves
     home: the homework paper + the problems ticked Home (labels, never keys); skipped teaching parts move to tomorrow */
  function homework(pl) {
    const rows = pl.rows, grid = pl.grid, home = rows.filter(r => grid[r.id] === 'home');
    const yd = home.filter(r => r.youdo), other = home.filter(r => !r.youdo);
    const notReached = rows.filter(r => r.youdo && grid[r.id] !== 'teach' && grid[r.id] !== 'practice' && grid[r.id] !== 'review');
    const cut = rows.filter(r => r.teachOnly && !grid[r.id] && r.id !== 'check');
    const skipped = rows.filter(r => !grid[r.id] && !['yday', 'flu', 'xp', 'xps'].includes(r.id));
    const mins = home.reduce((a, r) => a + rowMin(r), 0) + (pl.homework ? 10 : 0);
    return { home, youdo: yd, other, notReached, cut, skipped, paper: pl.homework, level: S.lvl, mins,
      nums: yd.map(r => numOf(r.name)), labels: yd.map(r => r.name), say: sayHome(pl, yd, other) };
  }
  // row names for people: "You Do 2, 3" (never keys)
  const namesOf = rows => { const out = [], yd = rows.filter(r => r.youdo); rows.forEach(r => { if (r.youdo) { if (r === yd[0]) out.push(yd.length === 1 ? r.name : 'You Do ' + yd.map(x => x.youdo).join(', ')); } else out.push(r.name); }); return out.join(', '); };
  const joinAnd = a => a.length <= 1 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];
  function sayHome(pl, yd, other) {
    const bits = [];
    if (pl.homework) bits.push('the homework paper');
    if (yd.length) bits.push('on your sheet, ' + (yd.length === 1 ? yd[0].name : 'You Do ' + joinAnd(yd.map(r => numOf(r.name)))));
    other.forEach(r => bits.push(r.id === 'xp' ? 'the Extra Practice pages' : r.id === 'xps' ? 'the Extra practice sheet' : r.id === 'flu' ? 'the practice sheet' : r.name));
    return bits.length ? 'For homework: ' + joinAnd(bits) + '. Bring it back tomorrow.' : '';
  }

  /* ------------------------------------------------------------------ a slide picture (on screen: an iframe, nothing leaks) */
  function frameDoc(html, base) {
    return `<!doctype html><html><head><meta charset="utf-8"><base href="${esc(base)}"><link rel="stylesheet" href="${esc(DIR)}player.css">` +
      `<style>html,body{margin:0!important;width:1600px!important;height:900px!important;overflow:hidden!important;background:#fff!important;position:relative}section{display:block!important}</style></head><body>${html}<script>${FIT};addEventListener('load',function(){shFit()});</script></body></html>`;
  }
  const thumb = (html, base, w, attrs = '') => `<span class="sh-th" style="width:${w}px;height:${Math.round(w * 9 / 16)}px" ${attrs}><iframe tabindex="-1" aria-hidden="true" loading="lazy" style="transform:scale(${w / 1600})" srcdoc="${esc(frameDoc(html, base))}"></iframe></span>`;
  // a paper (no slide): a small drawn card with an icon and its name
  const icard = (ic, t, w) => `<span class="sh-th sh-ic" style="width:${w}px;height:${Math.round(w * 9 / 16)}px">${LU(ic)}<b>${esc(t)}</b></span>`;
  function rowThumb(r, w) {
    if (r.kind === 'paper') return icard('file-text', 'Warm-up paper + fluency', w);
    if (r.kind === 'xps') return icard('sparkles', 'Extra practice sheet', w);
    const M = r.lesson, i = r.idx[0];
    return i != null && M.list[i] ? thumb(M.list[i].el.outerHTML, M.url, w) : icard('file-text', r.name, w);
  }

  /* ------------------------------------------------------------------ the chip (bottom bar in A+, top bar in classic) */
  const CSS = `
.sh-chip{display:none;align-items:center;gap:8px;min-height:44px;padding:3px 10px;border-radius:10px;border:2px solid #b38600;background:#FFD23F;color:#1a1614;font:700 14px/1.15 Lexend,'Segoe UI',sans-serif;cursor:pointer;text-align:center;white-space:nowrap}
html.short-on .sh-chip{display:inline-flex}.sh-chip small{display:block;font-weight:400;font-size:12.5px}html.aplus #apNav .sh-chip{max-width:88px;padding:3px 6px}.sh-chip span{overflow:hidden;max-width:100%}.sh-chip small{overflow:hidden;text-overflow:ellipsis;font-size:12px}.sh-chip .lu{width:20px;height:20px;flex:none}
html.aplus #apNav .sh-chip{margin-top:12px;margin-left:6px}
#navbar .sh-chip{margin-right:10px}
#shBox{position:fixed;inset:0;z-index:9800;display:none;align-items:flex-start;justify-content:center;background:rgba(20,18,16,.55);padding:16px;overflow:auto;font:16px/1.35 Lexend,'Segoe UI',sans-serif;color:#1a1614}
#shBox.open{display:flex}
#shBox .shp{background:#fbf8f2;border-radius:16px;width:min(1260px,100%);box-shadow:0 18px 60px rgba(0,0,0,.5);overflow:hidden}
#shBox .shh{display:flex;align-items:center;gap:12px;background:#1c1a18;color:#fff;padding:12px 16px}
#shBox .shh b{font-size:22px}#shBox .shh span{opacity:.85;font-size:15px}#shBox .shh .sx{margin-left:auto;min-width:44px;height:44px;border-radius:10px;border:0;background:#3a3633;color:#fff;font:700 16px Lexend,sans-serif;cursor:pointer;padding:0 12px}
#shBox .shb{padding:12px 18px 18px}
#shBox h3{font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:#6b6157;margin:14px 0 8px}
#shBox .shtop{display:flex;gap:28px;flex-wrap:wrap;align-items:flex-end}
#shBox .shsw{display:flex;gap:10px;flex-wrap:wrap}
#shBox .shsw button{min-height:52px;border-radius:12px;border:3px solid #cfc6b8;background:#fff;font:700 17px Lexend,sans-serif;padding:6px 18px;cursor:pointer;color:#1a1614}
#shBox .shsw button small{display:block;font-weight:400;font-size:13px;color:#6b6157}
#shBox .shsw button.on{border-color:#1a1614;background:#FFD23F}#shBox .shsw button.on.all{background:#e8eef8}
#shBox .shopts{display:grid;grid-template-columns:repeat(5,1fr);gap:10px}
#shBox .sho{position:relative;display:flex;flex-direction:column;align-items:stretch;justify-content:flex-start;text-align:left;border:3px solid #ddd3c4;border-radius:14px;background:#fff;padding:10px 12px 12px;cursor:pointer;font:15px/1.3 Lexend,sans-serif;color:#1a1614;min-height:120px}
#shBox .sho.on{border-color:#2e7d32;box-shadow:0 0 0 3px rgba(46,125,50,.18)}
#shBox .sho .l{display:inline-flex;width:34px;height:34px;border-radius:50%;background:#1F4E8C;color:#fff;align-items:center;justify-content:center;font-weight:800;margin-right:6px;flex:none}
#shBox .sho .l .lu{width:20px;height:20px}
#shBox .sho b{font-size:17px}#shBox .sho .oh{display:flex;align-items:center;padding-right:58px}#shBox .sho .tg{position:absolute;right:10px;top:10px;background:#2e7d32;color:#fff;border-radius:999px;font-size:12px;font-weight:700;padding:2px 8px}
#shBox .sho p{margin:6px 0 0;color:#4a4038;font-size:14px}#shBox .sho .mn{margin-top:6px;font-size:13.5px;font-weight:700;color:#7a4a12}
#shBox .sho .nt{margin-top:6px;font-size:13px;background:#f3ecff;border-radius:8px;padding:4px 7px;color:#4b2a85}
#shBox .shres{display:flex;flex-wrap:wrap;gap:8px}
#shBox .shres label{display:inline-flex;align-items:center;gap:8px;min-height:44px;border:2px solid #cfd6e3;background:#fff;border-radius:10px;padding:4px 12px;font-size:15px;cursor:pointer}
#shBox .shres input{width:22px;height:22px}
#shBox .shplan{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:6px}#shBox .shplan.g3{grid-template-columns:1fr 1fr 1fr}
#shBox .shpart{border-radius:14px;padding:10px 12px 12px;color:#fff}
#shBox .shpart.review{background:#B5561A}#shBox .shpart.teach{background:#1F5FA8}#shBox .shpart.practice{background:#6B4FBB}
#shBox .shpart>b{font-size:19px}#shBox .shpart>small{display:block;font-size:14px;opacity:.95;margin:2px 0 8px}
#shBox .shitems{display:flex;flex-wrap:wrap;gap:8px}
#shBox .shit{display:flex;flex-direction:column;gap:4px;background:rgba(255,255,255,.14);border-radius:10px;padding:6px;border:0;color:#fff;font:13px/1.2 Lexend,sans-serif;text-align:left;cursor:pointer;max-width:200px}
#shBox .shit b{font-size:13.5px}#shBox .shit:hover{background:rgba(255,255,255,.26)}
#shBox .shnote{background:#fff6e0;color:#5a3d00;border-radius:8px;padding:6px 10px;font-size:14px;margin:4px 0}
#shBox .shblk{width:100%;font-size:14px;font-weight:700;margin-top:4px}
.sh-th{display:block;position:relative;overflow:hidden;border-radius:6px;background:#fff;flex:none}
.sh-th iframe{position:absolute;left:0;top:0;width:1600px;height:900px;border:0;transform-origin:0 0;pointer-events:none}
.sh-th.sh-ic{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;color:#4b3a8c;background:#f1edfb;font:700 12px/1.15 Lexend,sans-serif;text-align:center;padding:4px;box-sizing:border-box}.sh-th.sh-ic .lu{width:22px;height:22px}
#shBox .shhw{margin-top:14px;border:3px solid #2e7d32;border-radius:14px;background:#eef7ee;padding:10px 14px}
#shBox .shhw h4{margin:0 0 6px;font-size:20px;color:#1b5e20;display:flex;align-items:center;gap:8px}#shBox .shhw h4 .lu{width:24px;height:24px}
#shBox .shhw dl{display:grid;grid-template-columns:150px 1fr;gap:6px 14px;margin:0;align-items:center}
#shBox .shhw dt{font-weight:700;color:#1b5e20}#shBox .shhw dd{margin:0}
#shBox .shhw .rule{margin-top:8px;background:#fff;border-radius:8px;padding:6px 10px;font-size:14px;color:#33402f}
.sh-cn{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;background:#1F4E8C;color:#fff;font:800 17px Lexend,sans-serif;margin-right:4px;vertical-align:middle}
#shBox .shreach{margin-top:8px;font-size:14px;color:#4a4038;display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}
#shBox .shreach label{display:inline-flex;align-items:center;gap:5px;border:1.5px solid #cfd6e3;background:#fff;border-radius:8px;padding:2px 8px;min-height:34px;cursor:pointer}
#shBox .shreach input{width:18px;height:18px}#shBox .shreach small{flex-basis:100%;color:#6b6157}
#shBox .shpap{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
#shBox .shseg{display:inline-flex;border:2px solid #9aa0ac;border-radius:10px;overflow:hidden}
#shBox .shseg button{min-height:44px;min-width:80px;border:0;border-left:2px solid #9aa0ac;background:#fff;font:700 15px Lexend,sans-serif;cursor:pointer;padding:0 12px;color:#1a1614}
#shBox .shseg button:first-child{border-left:0}#shBox .shseg button.on{background:#1a1614;color:#fff}
#shBox .shgrid{width:100%;border-collapse:collapse;background:#fff;border-radius:10px;overflow:hidden;font-size:15px}
#shBox .shgrid th{background:#1a1614;color:#fff;padding:7px 8px;text-align:center;font-size:15px}#shBox .shgrid th:first-child{text-align:left}
#shBox .shgrid th.c-review{background:#B5561A}#shBox .shgrid th.c-teach{background:#1F5FA8}#shBox .shgrid th.c-practice{background:#6B4FBB}#shBox .shgrid th.c-home{background:#2e7d32}
#shBox .shgrid td{border-top:1px solid #eee5d8;padding:4px 8px;text-align:center}
#shBox .shgrid td.rp{text-align:left;display:flex;align-items:center;gap:10px}#shBox .shgrid td.rp b{display:block}#shBox .shgrid td.rp small{color:#6b6157;font-size:12.5px}
#shBox .shgrid input{width:24px;height:24px;cursor:pointer}#shBox .shgrid td.no{color:#b6aa98;font-size:20px}
#shBox .shgrid tfoot td{font-weight:700;background:#f6f1e8}#shBox .shgrid td.over{color:#fff;background:#B3261E}
#shBox .shgrid tr.skip td.rp b{color:#8a8076}
#shBox .shgl{font-size:13px;color:#6b6157;margin:4px 0 8px}
#shBox .shsave{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
#shBox .shsave input[type=text]{min-height:42px;border:2px solid #cfd6e3;border-radius:10px;padding:0 10px;font:15px Lexend,sans-serif;width:240px}
#shBox .shsave button,#shBox .shsave select{min-height:44px;border-radius:10px;font:700 15px Lexend,sans-serif;padding:0 14px;cursor:pointer}
#shBox .shsave button{background:#2e7d32;color:#fff;border:0}#shBox .shsave select{border:2px solid #cfd6e3;background:#fff}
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
@media (max-width:1100px){#shBox .shopts{grid-template-columns:1fr 1fr 1fr}#shBox .shplan,#shBox .shplan.g3{grid-template-columns:1fr}}`;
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
      if (box.classList.contains('open') && e.key === 'Escape' && !(e.target && e.target.matches && e.target.matches('input[type=text]'))) { e.stopImmediatePropagation(); close(); }
    }, true);
    box.addEventListener('pointerdown', e => { if (e.target === box) close(); });
  }
  function chipHtml() {
    const s = segOf(P.nav.cur());
    return s ? `<span>${s.min} min<small>${esc(s.name)}</small></span>` : '<span>Group<small>lesson</small></span>';
  }
  function chip() {
    furniture();
    const host = $('#apNav') || null, np = $('#navPrint');
    if (host && !$('#shChip')) { host.insertAdjacentHTML('beforeend', '<button type="button" id="shChip" class="sh-chip" aria-label="Short lesson"></button>'); $('#shChip').onclick = () => open(); }
    else if (!host && np && !$('#shChipN')) { np.insertAdjacentHTML('beforebegin', '<button type="button" id="shChipN" class="sh-chip" aria-label="Short lesson"></button>'); $('#shChipN').onclick = () => open(); }
    $$('.sh-chip').forEach(b => { b.innerHTML = chipHtml(); });
  }

  /* ------------------------------------------------------------------ the panel: board, groups, option, plan, homework */
  let PLAN = null, planFor = '';
  async function getPlan() { const k = planKey(); if (!PLAN || planFor !== k) { PLAN = await plan(); planFor = k; } return PLAN; }
  function optCard(k) {
    const O = OPTS[k], on = S.opt === k, g = G();
    let mins = '';
    if (k === 'M') mins = S.my && S.my.name ? 'Now: ' + S.my.name : 'Your own grid';
    else if (k === 'D' && g === 2) mins = 'Teach 20, then Practice: ' + O.res(2).filter(r => r[2]).map(r => r[1].replace(/ \(.*\)$/, '') + ' ' + r[2]).join(' · ');
    else mins = 'Review: ' + O.res(g).filter(r => r[2]).map(r => r[1].replace(/ \(.*\)$/, '').replace(/^Get ready: .*/, 'Get ready') + ' ' + r[2]).join(' · ') + ' · then Teach ' + GMIN() + (g === 3 ? ' · Practice ' + GMIN() : '');
    return `<button type="button" class="sho${on ? ' on' : ''}" data-opt="${k}" aria-pressed="${on}"><span class="oh"><span class="l">${k === 'M' ? LU('check') : k}</span><b>${esc(O.name)}</b></span>${O.tag ? `<span class="tg">${O.tag}</span>` : ''}` +
      `<p>${esc(k === 'D' && g === 3 ? O.line3 : O.line)}</p><div class="mn">${esc(mins)}</div>${O.note && !(k === 'D' && g === 3) ? `<div class="nt">${esc(O.note)}</div>` : ''}</button>`;
  }
  function partHtml(part, pl) {
    if (!part) return '';
    if (part.kind === 'teach') {
      const segs = part.segs.map(s => s.name + ' ' + s.min).join(' · ');
      return `<div class="shpart teach" data-part="teach"><b>Teach · ${part.min} min</b><small>The teacher at the board · ${part.slides.length} slides · ${esc(segs)}</small><div class="shitems">` +
        part.slides.map((s, k) => `<button type="button" class="shit" data-go="${s.idx}">${thumb(s.html, s.M.url, 150)}<b>${k + 1} · ${esc(s.name)}</b><span>${s.seg ? esc(s.seg.name) + ' · ' + s.seg.min + ' min' : ''}</span></button>`).join('') + '</div></div>';
    }
    const who = part.kind === 'review' ? 'The instructional assistant at a table (folded pages), or the teacher'
      : pl.groups === 3 ? (part.blocks.some(b => !b.paper) ? 'On their own, after the teaching. A group not taught yet does yesterday\'s Advanced Practice.' : 'On their own: Get it, Answer, Check. Nothing new here.') : 'Today\'s practice, after the teaching';
    let h = `<div class="shpart ${part.kind}" data-part="${part.kind}"><b>${esc(part.name)} · ${part.min} min</b><small>${who}</small>`;
    part.blocks.forEach(b => {
      h += `<div class="shblk">${esc(b.name)}${b.min ? ' · ' + b.min + ' min' : ''}${b.sub ? ' · <span style="font-weight:400">' + esc(b.sub) + '</span>' : ''}</div>`;
      if (b.note) h += `<div class="shnote">${esc(b.note)}</div>`;
      if (b.paper === 'flu') h += `<div class="shitems"><span class="shit">${icard('file-text', 'Warm-up paper', 150)}<b>Front</b><span>Warm-up paper (${S.lvl === 'support' ? 'Support' : 'Core'})</span></span><span class="shit">${icard('list', 'Fluency page', 150)}<b>Back</b><span>Fluency page, 40 facts</span></span></div>`;
      else if (b.paper === 'xps') h += `<div class="shitems"><span class="shit">${icard('sparkles', 'Extra practice sheet', 150)}<b>Extra practice sheet</b></span></div>`;
      else if (b.pages.length) h += '<div class="shitems">' + b.pages.map(p => { const k = VPI.push(p) - 1; const it = p.items.length > 1 ? p.items.length + ' boxes' : (p.items[0].label || ''); return `<button type="button" class="shit" data-rv="${k}">${thumb(p.html, p.lesson.url, 150)}<b>${esc(p.part)}</b><span>${esc(it)}</span></button>`; }).join('') + '</div>';
    });
    return h + '</div>';
  }
  // the green box: what was not reached, what goes home, what to practice
  function homeHtml(pl) {
    const H = homework(pl);
    const lvl = S.lvl === 'support' ? 'Support' : 'Core';
    const hw = [];
    if (H.youdo.length) hw.push(`${H.nums.map(n => `<span class="sh-cn">${esc(n)}</span>`).join('')} ${esc(H.youdo.length === 1 ? H.youdo[0].name : 'You Do ' + H.nums.join(', '))} <small>(on the lesson sheet)</small>`);
    if (H.paper) hw.push(`the homework paper (${lvl})`);
    H.other.forEach(r => hw.push(esc(r.id === 'xp' ? 'Extra Practice pages' : r.id === 'xps' ? 'Extra practice sheet' : r.id === 'flu' ? 'the practice sheet' : r.name)));
    const nr = namesOf(H.notReached);
    const cut = namesOf(H.skipped.filter(r => r.teachOnly || r.id === 'warm'));
    let h = `<div class="shhw" data-home="1"><h4>${LU('house')} Homework and practice: what was not reached</h4><dl>`;
    h += `<dt>Not reached</dt><dd data-hw="notreached">${nr ? esc(nr) : 'Nothing: every You Do problem is done in class.'}</dd>`;
    h += `<dt>Homework</dt><dd data-hw="homework">${hw.length ? hw.join(' + ') + (H.mins ? ` <small>(about ${Math.round(H.mins)} min)</small>` : '') : 'No homework today.'}</dd>`;
    if (H.say) h += `<dt>Say out loud</dt><dd data-hw="say">"${esc(H.say)}"</dd>`;
    h += `<dt>Next lesson</dt><dd>Students bring it back: it is tomorrow's Review.</dd>`;
    if (pl.ican) h += `<dt>Practice this</dt><dd data-hw="ican">${esc(pl.ican.replace(/^I can:?\s*/i, 'I can '))}</dd>`;
    if (cut) h += `<dt>Skipped</dt><dd data-hw="skipped">${esc(cut)}: tomorrow's review (suggested).</dd>`;
    h += `</dl><div class="rule">Only what was taught goes home. If a teaching part is cut (Check, Learn, I Do, We Do, Exit), it is not sent home: it moves to tomorrow's review.</div></div>`;
    // after class: what did we reach? (only tomorrow's Review)
    const inClass = pl.rows.filter(r => r.lesson === pl.lesson && r.keys.length && ['teach', 'practice', 'review'].includes(pl.grid[r.id]) && r.id !== 'warm' && r.id !== 'check');
    const miss = new Set(S.reached[SLUG] || []);
    if (inClass.length) h += `<div class="shreach" data-reach="1"><b>What did we reach?</b> ${inClass.map(r => `<label><input type="checkbox" data-reach="${esc(r.id)}" ${r.keys.every(k => !miss.has(k)) ? 'checked' : ''}><span>${esc(r.name)}</span></label>`).join('')}` +
      `<small>After class, optional: uncheck what you did not reach. It changes only tomorrow's Review suggestion (saved on this device), never today's print.</small></div>`;
    return h;
  }
  // My setup: the tick grid
  function gridHtml(pl) {
    const g = pl.groups, cols = COLS.filter(c => c !== 'practice' || g === 3), grid = pl.grid;
    const sum = {}; cols.forEach(c => { sum[c] = 0; });
    let h = `<h3>My setup · check one group for each part · no check mark = skip today</h3><table class="shgrid" data-grid="1"><thead><tr><th>Lesson part</th>${cols.map(c => `<th class="c-${c}">${c === 'home' ? LU('house') + ' ' : ''}${COLNAME[c]}</th>`).join('')}<th>Min</th></tr></thead><tbody>`;
    pl.rows.forEach(r => {
      const v = grid[r.id] || '', dis = r.kind === 'xps' && !xpsOn();
      if (v && sum[v] != null) sum[v] += rowMin(r);
      h += `<tr data-row="${esc(r.id)}" class="${v ? '' : 'skip'}"><td class="rp">${rowThumb(r, 96)}<span><b>${esc(r.name)}${r.stars ? ' ' + r.stars : ''}</b>${r.sub ? `<small>${esc(r.sub)}</small>` : ''}${dis ? '<small> · this lesson has no problems for it</small>' : ''}</span></td>` +
        cols.map(c => r.teachOnly && c === 'home' ? `<td class="no" title="Teaching parts never go home">·</td>`
          : `<td><input type="checkbox" data-cell="${esc(r.id)}:${c}" aria-label="${esc(r.name)}: ${COLNAME[c]}" ${v === c ? 'checked' : ''} ${dis ? 'disabled' : ''}></td>`).join('') +
        `<td>${v === 'home' ? 'home' : v ? fmtMin(rowMin(r)) : '-'}</td></tr>`;
    });
    const lim = GMIN();
    h += `</tbody><tfoot><tr><td style="text-align:left">Minutes</td>${cols.map(c => `<td data-sum="${c}" class="${c !== 'home' && sum[c] > lim + 0.01 ? 'over' : ''}">${c === 'home' ? '~' : ''}${Math.round(sum[c])}</td>`).join('')}<td></td></tr></tfoot></table>`;
    h += `<div class="shgl">· = cannot go home: teaching parts (Check, Learn, I Do, We Do, Exit) are never sent home. A group over its ${lim} minutes turns red.</div>`;
    const names = Object.keys(S.setups);
    h += `<div class="shsave"><label>Name <input type="text" id="shName" value="${esc((S.my && S.my.name) || '')}" placeholder="Thursday groups" maxlength="40"></label><button type="button" data-savesetup="1">Save my setup</button>` +
      `<select id="shSetups" aria-label="My setups"><option value="">My setups${names.length ? '' : ' (none saved yet)'}</option>${names.map(n => `<option value="${esc(n)}" ${S.my && S.my.name === n ? 'selected' : ''}>${esc(n)}</option>`).join('')}</select></div>`;
    return h;
  }
  let VPI = [];
  async function render() {
    furniture();
    const total = P.slides.length, g = G();
    const sub = S.opt === 'M' ? `My setup: "${(S.my && S.my.name) || 'not saved yet'}" · ${g} groups` : `${g} groups, ${GMIN()} minutes each`;
    let h = `<div class="shp"><div class="shh">${LU('clock')}<b>Short lesson</b><span>${esc(L.title || '')} · ${esc(sub)}</span><button type="button" class="sx" data-x="1" aria-label="Close">${LU('x')} Close</button></div><div class="shb">`;
    h += `<div class="shtop"><div><h3>On the board</h3><div class="shsw" role="group" aria-label="On the board"><button type="button" data-on="1" class="${S.on ? 'on' : ''}">Short lesson<small>${KEEP.size} slides · ${SEGS.map(s => s.min).join(' + ')} minutes</small></button>` +
      `<button type="button" data-on="0" class="all${S.on ? '' : ' on'}">Show all<small>the full lesson · ${total} slides</small></button></div></div>` +
      `<div><h3>Groups</h3><div class="shsw" role="group" aria-label="Groups"><button type="button" data-groups="2" class="${g === 2 ? 'on' : ''}" aria-pressed="${g === 2}">2 groups<small>2 parts · 20 min each</small></button>` +
      `<button type="button" data-groups="3" class="${g === 3 ? 'on' : ''}" aria-pressed="${g === 3}">3 groups<small>3 parts · 13 min each</small></button></div></div></div>`;
    h += `<h3>Setup · saved on this device</h3><div class="shopts" role="radiogroup" aria-label="Setup">${Object.keys(OPTS).map(optCard).join('')}</div>`;
    const res = OPTS[S.opt].res(g);
    if (res.length) h += `<h3>In option ${S.opt} · switch off what you do not need</h3><div class="shres">${res.map(([k, t, m]) => `<label><input type="checkbox" data-res="${k}" ${resOn(S.opt, k) ? 'checked' : ''}><span>${esc(t)}${m ? ' · ' + m + ' min' : ''}</span></label>`).join('')}</div>`;
    h += `<div id="shDyn"><div class="shnote">Getting the slides ready…</div></div>`;
    h += `<h3>Papers</h3><div class="shpap"><span class="shseg" role="group" aria-label="Paper level"><button type="button" data-lvl="core" class="${S.lvl === 'core' ? 'on' : ''}" aria-pressed="${S.lvl === 'core'}">Core</button><button type="button" data-lvl="support" class="${S.lvl === 'support' ? 'on' : ''}" aria-pressed="${S.lvl === 'support'}">Support</button></span>` +
      `<small>The warm-up and homework papers${xpsOn() ? ' and the Extra practice sheet' : ''}.</small>` +
      (S.opt !== 'M' && !(S.opt === 'D' && g === 2) ? `<span class="shres">${g === 3 ? '' : `<label><input type="checkbox" data-xpp="1" ${S.xpPages ? 'checked' : ''}><span>Extra Practice pages go home</span></label>`}` +
        (xpsOn() ? `<label><input type="checkbox" data-xps="1" ${S.xpSheet ? 'checked' : ''}><span>Extra practice sheet goes home</span></label>` : '') + '</span>' : '') + '</div>';
    h += `<div class="shf"><button type="button" class="go" data-start="1">${LU('play')} Start the short lesson</button><button type="button" class="rv" data-review="1">${LU('presentation')} Show the ${S.opt === 'D' && g === 2 ? 'practice' : 'review'} on the board</button>` +
      `<button type="button" class="pr" data-print="1">${LU('printer')} Print the short set + homework</button><small>Saved on this device. Show all brings back the full lesson.</small></div></div></div>`;
    const keepScroll = box.scrollTop;
    box.innerHTML = h; box.scrollTop = keepScroll;
    const pl = await getPlan();
    const el = $('#shDyn'); if (!el) return;
    if (!pl) { el.innerHTML = '<div class="shnote">This lesson could not be read again. Check the connection and open Short lesson again.</div>'; return; }
    VPI = [];
    el.innerHTML = (S.opt === 'M' ? gridHtml(pl) : '') +
      `<h3>Today's plan${pl.groups === 3 ? ' · rotate every 13 minutes' : ''}</h3><div class="shplan${pl.parts.length > 2 ? ' g3' : ''}" id="shPlan">${pl.parts.map(p => partHtml(p, pl)).join('')}</div>` + homeHtml(pl);
    box.scrollTop = keepScroll;
  }
  function open() { furniture(); compute(); box.classList.add('open'); render(); ensureXps().then(ok => { if (ok && box.classList.contains('open')) { apply(false); render(); } }); }
  function close() { if (box) box.classList.remove('open'); }
  function setOn(on) { S.on = !!on; save(); whoClose(); apply(); }
  // slides students do at the Practice table (3 groups: You Do 1, the exit ticket), for the parts row's "Working alone"
  function alone() { const rows = rowsOf({ slug: SLUG, L, list: live(), C: LIVE, lines: {} }, null), g = gridFor(rows); return rows.filter(r => g[r.id] === 'practice').flatMap(r => r.idx); }
  // Who does what: the 45 minutes, turn by turn, for the number of groups that is picked. Teach + Practice and My setup have a
  // plan of their own: the set-up page shows it
  function whoHtml() {
    const g = G(), xp = LIVE.xp.length > 0, more = xp ? 'Extra Practice' : 'the practice sheet', you = S => `<td class="w-you"><b>With you</b>${S}</td>`, own = (b, s) => `<td class="w-own"><b>${b}</b>${s}</td>`;
    const teach = segs => segs.map(s => esc(s.name.replace('Exit ticket', 'Exit'))).join(', '), T = SEGS.filter(s => s.name !== 'Exit ticket'), youDo2 = LIVE.youdo.length > 1;
    const rev = { B: 'Warm-up, Check, then 2 Get ready problems', C: 'Warm-up, yesterday\'s You Do, 1 Get ready problem' }[S.opt] || 'Warm-up, then yesterday\'s You Do';
    const row = (n, who, cells) => `<tr><th scope="row">Group ${n}<small>${who}</small></th>${cells}</tr>`;
    const body = g === 2
      ? `<tr><th></th><th>5 min</th><th>17 min</th><th>20 min</th></tr>` +
        row(1, 'needs more help', `<td class="w-all" rowspan="2"><b>All together</b>Warm-up</td>` + you(teach(T)) + own('On their own', `Exit ticket, ${youDo2 ? 'You Do 2, ' : ''}then ${more}`)) +
        row(2, 'works well alone', own('On their own', 'Yesterday\'s Advanced Practice, back page') + you(teach(T) + ', then the exit ticket'))
      : `<tr><th></th><th>13 min</th><th>13 min</th><th>13 min</th></tr>` +
        row(1, 'needs the most help', you(teach(T)) + own('Practice today', `You Do 1, exit ticket, then ${more}`) + own('Review', rev)) +
        row(2, '', own('Review', rev) + you(teach(T)) + own('Practice today', `You Do 1, exit ticket, then ${more}`)) +
        row(3, 'works well alone', own('Review', rev) + own('Advanced', 'Yesterday\'s Advanced Practice, back page') + you(teach(T) + '. Exit ticket at the end'));
    return `<div class="wh-h"><b>Who does what: ${g} groups</b><button type="button" class="wh-x" data-whx="1">Close</button></div><table>${body}</table>` +
      `<p><span class="wh-k"><i class="y"></i>With you</span><span class="wh-k"><i></i>On their own, or with the instructional assistant</span></p>` +
      `<p>${g === 2 ? 'Fits in 45 minutes, with 3 minutes for moving.' : 'Fits in 45 minutes, with 2 minutes for moving each time. No whole-class start. Group 3 does You Do 1 the next day.'} Minutes are a guide.</p>`;
  }
  let whoAt = null;
  function whoClose() { const w = $('#shWho'); if (w) w.remove(); if (whoAt) whoAt.removeAttribute('aria-expanded'); whoAt = null; const b = $('#partbar [data-who]'); if (b) b.removeAttribute('aria-expanded'); }
  function who(btn) {
    if ($('#shWho')) return whoClose();
    if (S.opt === 'D' || S.opt === 'M') return open();
    const w = document.createElement('div'); w.id = 'shWho'; w.setAttribute('role', 'dialog'); w.setAttribute('aria-label', 'Who does what'); w.innerHTML = whoHtml(); document.body.appendChild(w);
    const r = btn.getBoundingClientRect(), z = w.getBoundingClientRect().width / w.offsetWidth || 1;
    w.style.left = Math.max(8, Math.min(innerWidth - w.offsetWidth * z - 12, r.right - w.offsetWidth * z)) / z + 'px'; w.style.top = (r.bottom + 8) / z + 'px';
    whoAt = btn; btn.setAttribute('aria-expanded', 'true'); $('[data-whx]', w).focus({ preventScroll: true });
  }
  addEventListener('pointerdown', e => { const w = $('#shWho'); if (w && !w.contains(e.target) && !e.target.closest('[data-who]')) whoClose(); }, true);
  addEventListener('click', e => { if (e.target.closest && e.target.closest('[data-whx]')) whoClose(); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && $('#shWho')) { e.stopPropagation(); whoClose(); } }, true);
  // the Group lesson, from its button: the short lesson on the board, from its first slide
  // (pressed inside the lesson, the teacher stays on the slide they are on when the plan has it)
  function start(n) {
    const was = S.on, c = P.nav.cur(); if (n) setGroups(n); close(); S.on = true; save(); whoClose(); apply(false); if (P.nav.mode() !== 'slides') P.setMode('slides');
    if (KEEP.has(c)) left = c; else if (!was && KEEP.size) P.nav.go(Math.min(...KEEP));
  }
  /* The end of a group's turn (second audit, 26 Dec: Next did nothing there, and the next group opened on the exit ticket).
     endlesson.js shows the card; here: which group it is, its last slide, and the next group from slide 1. The number of turns
     done is kept for this tab and lesson, so a lesson opened again for the next group knows its name. */
  const TURNK = 'awsajShortTurn:' + SLUG, GN = i => 'Group ' + (i + 1);      // the same names as on the Stations timer
  const turnsDone = () => { try { const t = JSON.parse(sessionStorage.getItem(TURNK) || 'null'); return t && t.g === G() && t.d < G() ? t.d : 0; } catch (e) { return 0; } };
  const setTurns = d => { try { sessionStorage.setItem(TURNK, JSON.stringify({ g: G(), d })); } catch (e) { } };
  let turn = 0;
  const atEnd = () => !!(S.on && KEEP.size > 1) && P.nav.cur() === Math.max(...KEEP);
  function turnInfo() {
    const last = turn >= G() - 1, more = LIVE.xp.length ? 'Extra Practice' : 'the practice sheet', me = GN(turn);
    return { name: me, next: last ? '' : GN(turn + 1), n: G(),
      say: last ? (G() === 2 ? 'Both groups are done.' : 'All 3 groups are done.') : (S.opt === 'D' || S.opt === 'M' ? '' : me + ' now works alone: ' + (G() === 3 ? 'You Do 1, the exit ticket, then ' + more : more) + '.\n') + GN(turn + 1) + ' comes to you.' };
  }
  // the turn is over: remembered now, so that opening the lesson again starts the next group
  const turnOver = () => setTurns(turn + 1);
  function nextTurn(again) {
    turn = again ? 0 : Math.min(turn + 1, G() - 1); setTurns(turn); if (P.nav.mode() !== 'slides') P.setMode('slides'); P.nav.go(Math.min(...KEEP));
    const C = window.AwsajCoach; if (C && C.restartClock) C.restartClock();
  }
  function setOpt(k) {
    if (!OPTS[k]) return;
    if (k === 'M' && !S.my) S.my = { name: '', grid: preset(S.opt === 'M' ? 'A' : S.opt, G(), liveRows()) };
    S.opt = k; save(); apply(false);
  }
  // this lesson's rows (with a yesterday's practice row, so a setup made here keeps its tick)
  const liveRows = () => rowsOf({ slug: SLUG, L, list: live(), C: classify(live()), lines: {} }, { slug: '', L: {}, C: { youdo: [] }, title: '' });
  // 2 or 3 groups; the Stations timer follows when it is not running (its groups and minutes)
  function setGroups(n) {
    n = n === 3 ? 3 : 2; if (n !== S.groups) turn = 0; S.groups = n; save(); apply(false);
    const T = window.AwsajStationTimer;
    try { if (T && !T.state().run) { const o = T.opts(), want = n === 3 ? 13 : 20; if (o.groups !== n) T.setOpt('groups', n); if (T.opts().min !== want) T.setOpt('min', want); } } catch (e) { }
  }
  // My setup: one tick per row; a teaching part never goes home; no tick = skip today
  function setCell(id, col) {
    if (S.opt !== 'M') setOpt('M');
    const rows = liveRows(), r = rows.find(x => x.id === id);
    if (!r || (col && !COLS.includes(col))) return false;
    if (col === 'home' && r.teachOnly) return false;
    if (col === 'practice' && G() !== 3) return false;
    const grid = Object.assign({}, (S.my && S.my.grid) || {});
    grid[id] = col || '';
    S.my = { name: (S.my && S.my.name) || '', grid }; save(); apply(false); return true;
  }
  function saveSetup(name) {
    name = String(name || '').trim().slice(0, 40); if (!name || !S.my) return false;
    S.my = { name, grid: Object.assign({}, S.my.grid) }; S.setups[name] = Object.assign({}, S.my.grid); save(); return true;
  }
  function useSetup(name) { if (!S.setups[name]) return false; S.my = { name, grid: Object.assign({}, S.setups[name]) }; S.opt = 'M'; save(); apply(false); return true; }
  function setReached(id, reached) {
    const pl = PLAN; if (!pl) return;
    const r = pl.rows.find(x => x.id === id); if (!r) return;
    const s = new Set(S.reached[SLUG] || []); r.keys.forEach(k => { if (reached) s.delete(k); else s.add(k); });
    if (s.size) S.reached[SLUG] = [...s]; else delete S.reached[SLUG];
    save();
  }
  function onBoxClick(e) {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.x) return close();
    if (b.dataset.on != null) { setOn(b.dataset.on === '1'); return render(); }
    if (b.dataset.groups) { setGroups(+b.dataset.groups); return render(); }
    if (b.dataset.opt) { setOpt(b.dataset.opt); return render(); }
    if (b.dataset.lvl) { S.lvl = b.dataset.lvl === 'support' ? 'support' : 'core'; save(); return render(); }
    if (b.dataset.savesetup) { const n = ($('#shName') || {}).value; if (saveSetup(n)) { toast('Saved: ' + n.trim()); render(); } else toast('Write a name first.'); return; }
    if (b.dataset.go != null) { close(); if (!S.on) setOn(true); if (P.nav.mode() !== 'slides') P.setMode('slides'); P.nav.go(+b.dataset.go); return; }
    if (b.dataset.rv != null) return openView(VPI[+b.dataset.rv]);
    if (b.dataset.start) return start();
    if (b.dataset.review) return openView(null);
    if (b.dataset.print) { close(); menuFlag = 1; try { window.AwsajNav && window.AwsajNav.openPrint ? window.AwsajNav.openPrint() : print('stu'); } catch (er) { print('stu'); } return; }
  }
  function onBoxChange(e) {
    const t = e.target;
    if (t.matches('input[data-res]')) { (S.res[S.opt] = S.res[S.opt] || {})[t.dataset.res] = t.checked; save(); apply(false); return render(); }
    if (t.matches('input[data-cell]')) { const c = t.dataset.cell, i = c.lastIndexOf(':'); setCell(c.slice(0, i), t.checked ? c.slice(i + 1) : ''); return render(); }
    if (t.matches('input[data-xpp]')) { S.xpPages = t.checked; save(); return render(); }
    if (t.matches('input[data-xps]')) { S.xpSheet = t.checked; save(); return render(); }
    if (t.matches('input[data-reach]')) { setReached(t.dataset.reach, t.checked); return; }
    if (t.matches('#shSetups') && t.value) { useSetup(t.value); return render(); }
  }

  /* ------------------------------------------------------------------ the review on the board (the teacher runs it) */
  let VP = [], vi = 0, vans = false;
  async function openView(page) {
    furniture();
    const pl = await getPlan(); if (!pl) return;
    const part = reviewOf(pl);
    VP = part ? part.blocks.flatMap(b => b.pages) : [];
    if (!VP.length) { toast('Nothing to show: switch a review part on.'); return; }
    vi = Math.max(0, page ? VP.findIndex(p => p.html === page.html && p.keys.join() === page.keys.join()) : 0); vans = false; view.classList.add('open'); drawView();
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

  /* ------------------------------------------------------------------ print: the student packet and the adult set
     (the print menu, nav.js, shows these rows first when the Short lesson is on or was opened from the panel) */
  let menuFlag = false;
  function menu() { if (!menuFlag) return false; const o = !!document.querySelector('#navPrintBox.open'); if (o) menuFlag = 2; else if (menuFlag === 2) { menuFlag = false; return false; } return true; }
  function printRows() {
    const r = (k, ic, t, sub, on) => `<div class="pm-row${on ? ' on' : ''}"><label><input type="checkbox" data-shortk="${k}" ${on ? 'checked' : ''}><span class="ic">${LU(ic)}</span><span><b>${t}</b><small>${sub}</small></span></label></div>`;
    const g = G(), name = S.opt === 'M' ? 'My setup' + (S.my && S.my.name ? ': ' + S.my.name : '') : S.opt + ' ' + OPTS[S.opt].name;
    const pl = PLAN && planFor === planKey() ? PLAN : null;
    const usesYday = pl ? !!(pl.grid.yday && pl.prev) : (S.opt === 'A' || S.opt === 'C' || (S.opt === 'D' && g === 3));
    const prac = pl ? !!pl.prac.blocks.length && g === 3 : g === 3, flu = pl ? !!pl.grid.flu : false, xpIn = pl ? !!pl.grid.xp : g === 3 || S.xpPages;
    const stu = ['Lesson sheet (labeled)', usesYday && 'yesterday\'s practice page', flu && 'practice sheet', 'homework paper', xpIn && 'Extra Practice pages', xpsOn() && S.xpSheet && 'Extra practice sheet'].filter(Boolean).join(', ');
    return `<div class="pm-dd on" style="cursor:default"><span class="ic">${LU('clock')}</span><span><b>Short lesson · ${esc(name)} · ${g} groups</b><small>One packet: the lesson's own pages, each problem labeled Review, Teach, Practice or Homework</small></span></div>` +
      `<button class="pp-go" data-shortgo="stu">${LU('printer')} Student packet · 1 per student<small>${esc(stu)}</small></button>` +
      (S.opt !== 'M' && g !== 3 && S.opt !== 'D' ? r('xpPages', 'plus', 'Extra Practice pages', 'In the packet, labeled Homework', S.xpPages) : '') +
      (xpsOn() && S.opt !== 'M' ? r('xpSheet', 'sparkles', 'Extra practice sheet', 'In the packet, labeled Homework', S.xpSheet) : '') +
      r('dbl', 'copy', 'Double-sided', 'Each paper starts on a new sheet', S.print.dbl) +
      `<button class="pp-go" data-shortgo="adult">${LU('printer')} Adult set · 1 copy<small>Teaching slides, small group instruction pages, answer cards and keys, the homework note</small></button>` +
      r('slides', 'presentation', 'Teaching slides', `The ${KEEP.size} short slides, 2 on a page`, S.print.slides) +
      r('foldR', 'book-open', 'Small group instruction pages: Review', 'Fold once: the problems face the group, your words face you', S.print.foldR) +
      r('foldT', 'book-open', 'Small group instruction pages: Teach', 'For a lesson without the board: 3 pages in teaching order', S.print.foldT) +
      (prac ? r('foldP', 'book-open', 'Small group instruction card: Practice', 'How to run the Practice table', S.print.foldP) : '') +
      r('keys', 'check', 'Answer cards and keys', flu ? 'Warm-up key, fluency answer card, homework key' : 'The homework key', S.print.keys) +
      r('note', 'house', 'Homework note', 'Half a page: what goes home, what to say, what comes back', S.print.note) +
      `<button class="pm-build" data-shortset="1">${LU('settings')}<span><b>Change the short lesson</b><small>Groups, option, My setup, Show all</small></span></button>` +
      `<div class="pp-more" style="margin:8px 0 2px">The full lesson:</div>`;
  }
  function setPrint(k, v) {
    if (k === 'xpPages') S.xpPages = !!v; else if (k === 'xpSheet') S.xpSheet = !!v; else S.print[k] = !!v;
    save();
  }
  // which: 'stu' (the student packet) or 'adult' (the adult set). to = { win, print } writes it in a window of the caller's, with
  // the caller's own parts, and saves nothing (home/weekpack.js)
  async function print(which, to) {
    which = which === 'adult' ? 'adult' : 'stu';
    const w = to ? to.win : window.open('', '_blank');
    if (!w) { toast('Allow pop-ups for this site to open the print document.'); return; }
    w.document.write('<!doctype html><title>Preparing…</title><body style="font:20px Lexend,sans-serif;padding:40px;color:#333">Preparing the short lesson to print…</body>');
    await Promise.all([ensurePrint(), ensureFlu(), ensureXps()]);
    const pl = await getPlan();
    if (!pl || !window.AwsajShortPrint) { w.document.body.textContent = 'This lesson could not be read. Check the connection and try again.'; return; }
    return window.AwsajShortPrint.build(w, which, pl, {
      S: to ? Object.assign({}, S, { print: Object.assign({}, S.print, to.print) }) : S, DIR, LESSONS, SITE, SLUG, FIT, esc, keysOf, labelOf, numOf, echo, item, rowPages, homework, paperSrc, paperUrl, loadLesson, xps: XPS, xpsOn, toast, OPTS, COLNAME
    });
  }

  /* ------------------------------------------------------------------ start */
  window.AwsajShort = { flat, on: () => !!(S.on && KEEP.size > 1), open, close, setOn, start, who, alone, atEnd, turnInfo, turnOver, nextTurn, groupMin: GMIN, min: MIN, setOpt, setGroups, groups: G, opt: () => S.opt, pos, plan: () => getPlan(),
    grid: () => getPlan().then(p => p && p.grid), setCell, saveSetup, useSetup, setups: () => Object.keys(S.setups), setReached,
    homework: () => getPlan().then(p => p && homework(p)), printRows, setPrint, print, menu, keep: () => [...KEEP].sort((a, b) => a - b), segs: () => SEGS,
    // the Extra practice sheet (xpsheet.js): loads it and finds out if this lesson has one
    xpsheet: () => ensureXps() };
  compute();
  // the chip follows the slide; A+ builds its bar a moment later
  let tries = 0;
  (function wait() { if ($('#apNav') || $('#navPrint') || ++tries > 40) { apply(false); } else setTimeout(wait, 150); })();
  const mo = new MutationObserver(() => { if (S.on) { const c = P.nav.cur(); if (KEEP.has(c)) left = c; chip(); } });
  P.slides.forEach(s => mo.observe(s, { attributes: true, attributeFilter: ['class'] }));
  if (askGroup && startOn) { save(); setTimeout(() => { if (P.nav.mode() !== 'slides') P.setMode('slides'); if (askN) setGroups(askN);
    // a Group link always starts on slide 1 (the lesson remembers its last slide: where the group before ended); a reload stays
    if (!reloaded && KEEP.size > 1) { turn = turnsDone(); P.nav.go(Math.min(...KEEP)); } }, 0); }   // #slides&group=3; an old group.html link comes in as #short
})();
