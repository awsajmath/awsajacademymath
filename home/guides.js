/* Guides (Tim, 21 Dec: onboarding, answers 1-3): three teacher guides, each in four forms.
   The three guides: groups (maintaining groups), units (moving through units), assess (when to give assessments).
   - A pop-up, one step at a time (AwsajGuides.open(key, step)): big gold number, a small picture of the real site part,
     Go there, Back / Next, the 3 guides as tabs, Print PDF.
   - The Guides page (guides.html): all 6 steps of a guide at once (AwsajGuides.page(el, key)).
   - Two PDFs from guides.html?print=<key|all>: a landscape poster (6 panels with pictures) and a portrait checklist
     (Done boxes, where to find each step, note lines). Print to PDF from the browser.
   - Lighting up the parts of a page is Help (home/help.js).
   Rules in the words (home/when.js RULE, Tim 20 Dec): required = the strand assessment before a strand is first taught and the
   domain assessment at the end of each domain; Intervention groups also take the strand retest (Form B) then (Tim 25 Dec); the rest
   are suggested. Intervention = more than 2 years behind AND cannot
   access grade level. 1 to 3 groups. Tim 21 Dec: give the strand assessment BEFORE making groups (same order as Your path).
   No student data: nothing is saved. Loaded by home/howto.js (one script tag on each page). */
(function () {
  'use strict';
  if (window.AwsajGuides) return;
  const me = document.currentScript && document.currentScript.src;
  const BASE = me ? me.replace(/home\/guides\.js(\?.*)?$/, '') : '';
  if (me && !document.querySelector('link[href*="guides.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = me.replace(/guides\.js(\?.*)?$/, 'guides.css'); document.head.appendChild(l); }
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // ---------- small pictures of the real site parts
  const GR = [['PK4', '#F2C8A0', '#1A1614'], ['K', '#F6C96A', '#1A1614'], ['1', '#E86A5C', '#1A1614'], ['2', '#9AB88B', '#0F1C10'], ['3', '#7A9AC2', '#1A1614'], ['4', '#C291B8', '#1A1614'], ['5', '#8B7FC0', '#1A1614']];
  const pills = sel => '<div class="awg-pills">' + GR.map(([g, c, t]) => `<span class="awg-pill${g === sel ? ' sel' : ''}" style="background:${c};color:${t}">${g}</span>`).join('') + '</div>';
  const rq = r => `<span class="aw-rq awg-rq ${r ? 'req' : 'sug'}">${r ? 'Required' : 'Suggested'}</span>`;
  const three = '<div class="awg-three"><span class="g"><small>PRINT</small>Paper</span><span class="k"><small>SHOW</small>On the board</span><span class="p"><small>CHECK</small>Key</span></div>';
  const band = (n, c, p, l) => `<div class="awg-band"><i style="background:${c}"></i><div><b>${n}</b><span>${p}</span></div><em>${l}</em></div>`;
  const chip = (cls, name, r, line) => `<div class="awg-arow"><span class="awg-chip ${cls}">${name}</span>${rq(r)}</div>` + (line ? `<div class="awg-small">${line}</div>` : '');
  const MINI = {
    name: '<div class="awg-fld">Ms Sara</div>' + pills('3'),
    groups: band('Group 1', '#7A9AC2', 'Grade level \u00b7 Grade 3', 'Lesson 6') + band('Group 2', '#7A9AC2', 'Grade level \u00b7 Grade 3', 'Lesson 6') + band('Group 3', '#F2C8A0', 'Intervention \u00b7 Addition and Subtraction', 'Lesson 4'),
    assess: chip('st', 'Strand assessment', 1, 'Before the strand is first taught') + three,
    pathway: '<div class="awg-seg"><span class="on">Grade level<small>Most groups</small></span><span>Intervention<small>More than 2 years behind</small></span></div>',
    follow: '<div class="awg-small awg-mono">Grade level</div><div class="awg-bar"><i style="width:55%"></i></div><div class="awg-small">Lesson 6 of 11 \u00b7 to the end of the unit</div>' +
      '<div class="awg-small awg-mono" style="margin-top:8px">Intervention</div><div class="awg-small">Until the grade level group finishes, then both tests.</div>',
    reassess: chip('st', 'Strand retest', 1) + chip('dm', 'Domain assessment', 1) + '<div class="awg-loop">Then check your groups</div>',
    today: '<div class="awg-tile"><span class="n" style="background:#7A9AC2">6</span><div><span class="awg-mono awg-small">Today \u00b7 Week 15</span><b>Unit fractions on a number line</b><span class="awg-tb"><i class="p">PDF</i><i class="s">Slides</i><i class="g">Group</i></span></div></div>',
    teach: '<div class="awg-player"><span class="sec">I Do</span><span class="circ">1</span><span class="q">What fraction is shaded?</span></div>',
    mark: '<div class="awg-arow"><span class="awg-k">Taught \u2713</span><span class="awg-w">Skip</span></div><div class="awg-small">The next lesson moves up to Today.</div>',
    quiz: chip('qz', 'Weekly quiz', 0, 'On the review day. Skipped in an assessment week.'),
    unitpre: chip('un', 'Unit pre assessment', 0, 'On the first day of the unit.'),
    unitend: chip('un', 'Unit post assessment', 0, 'On the last lesson day of the unit.'),
    domend: chip('dm', 'Domain assessment', 1, 'Version A for everyone. Version B to retake.') + '<div class="awg-small"><b>Then:</b> a new domain. Back to step 2 of Your path.</div>',
    again: chip('st', 'Strand retest', 1, 'Intervention groups: Form B, the day before the domain assessment.')
  };

  // ---------- the three guides (go: where Go there takes you; where: the words on the checklist)
  const HOME = null, TRACK = { p: 'track' }, ASSESS = { p: 'assess' };
  const GUIDES = {
    groups: { n: 1, title: 'Keep your groups working', tab: 'Maintaining groups', note: 'Groups and pathways can be changed any time. These are recommendations: use your judgment.', steps: [
      ['Write your name', 'Type your name and tap your grade or grades. Your name greets you on Home.', 'name', HOME, 'Home \u00b7 Set up my groups, step 1'],
      ['Give the assessment', 'Give the strand assessment before the strand is first taught. It is required. It shows where each student starts.', 'assess', ASSESS, 'Assessments'],
      ['Make your groups', 'Look at the results for natural groups. Think about class dynamics. 1 to 3 groups is best. Whole class is fine when it works.', 'groups', TRACK, 'My Teaching'],
      ['Choose their pathway', 'Grade level for most groups. Intervention only for students more than 2 years behind AND who cannot access grade level.', 'pathway', HOME, 'Home \u00b7 Set up my groups, step 4'],
      ['Follow to the end', 'Grade level: teach to the end of the unit. Intervention: teach until the grade level group finishes, then give both tests. If every group is on Intervention, teach until the Intervention schedule for that strand ends.', 'follow', TRACK, 'My Teaching'],
      ['Reassess', 'Give every group the domain assessment. Intervention groups also take the strand retest (Form B). Both are required. Then look at your groups again.', 'reassess', ASSESS, 'Assessments']] },
    units: { n: 2, title: 'Move through a unit', tab: 'Moving through units', note: 'Intervention groups: teach the lessons in order, first to last. Teach until the grade level group finishes, then give the strand retest (Form B) and the domain assessment. If every group is on Intervention, teach until the Intervention schedule ends.', steps: [
      ['Open today\u2019s lesson', 'My Teaching shows each group. Today\u2019s lesson is the big tile.', 'today', TRACK, 'My Teaching'],
      ['Teach it', 'Press Slides: the lesson opens on the board, part by part. Press PDF for the student sheet.', 'teach', TRACK, 'Lesson player'],
      ['Mark it Taught', 'When you finish, press Taught. Or press Skip. The next lesson moves up.', 'mark', TRACK, 'My Teaching'],
      ['Weekly quiz', 'On the review day. It catches gaps early. It is suggested.', 'quiz', TRACK, 'My Teaching \u00b7 Upcoming assessment'],
      ['End of the unit', 'Give the unit post assessment on the last lesson day. It is suggested.', 'unitend', TRACK, 'My Teaching \u00b7 Upcoming assessment'],
      ['End of the domain', 'Give the domain assessment. It is required. Intervention groups also take the strand retest (Form B). Then start the next domain at step 2 of Your path.', 'domend', TRACK, 'My Teaching \u00b7 Upcoming assessment']] },
    assess: { n: 3, title: 'When to give assessments', tab: 'When to take assessments', note: 'Your Upcoming assessment shows in My Teaching. Every assessment has Paper, On the board and Key.', req: [1, 0, 0, 0, 1, 1], steps: [
      ['Strand assessment', 'Before the strand is first taught. Often day 1 of a domain.', 'assess', ASSESS, 'Assessments'],
      ['Unit pre assessment', 'On the first day of the unit.', 'unitpre', ASSESS, 'Assessments'],
      ['Weekly quiz', 'On the review day. Skipped in an assessment week.', 'quiz', ASSESS, 'Assessments'],
      ['Unit post assessment', 'On the last lesson day of the unit.', 'unitend', ASSESS, 'Assessments'],
      ['Strand retest (Intervention)', 'Intervention groups: Form B, the day before the domain assessment. Suggested for other groups, to see growth.', 'again', ASSESS, 'Assessments'],
      ['Domain assessment', 'At the end of the domain. Version A for everyone, Version B to retake.', 'domend', ASSESS, 'Assessments']] }
  };
  const KEYS = Object.keys(GUIDES);
  // the ready-made PDFs (poster + checklist), made from guides.html?print=<key> (see pd/onboarding)
  const PDF = { groups: 'guide-1-maintaining-groups', units: 'guide-2-moving-through-units', assess: 'guide-3-when-to-give-assessments', all: 'onboarding-guides-all' };
  const tag = (k, i) => GUIDES[k].req ? ' ' + rq(GUIDES[k].req[i]) : '';

  // ---------- Go there: open a page of the home app (the app reads awsaj_route; awsajSeen keeps it on a same-tab visit)
  function go(r) {
    try { localStorage.setItem('awsaj_route', JSON.stringify(r)); sessionStorage.setItem('awsajSeen', '1'); } catch (e) { }
    location.href = BASE + 'index.html';
  }
  function printUrl(k) { return BASE + 'guides.html?print=' + (k || 'all'); }

  // ---------- A: the pop-up, one step at a time
  let box = null, back = null, cur = { k: 'groups', i: 0 };
  function close() {
    if (!box) return; box.remove(); box = null; document.removeEventListener('keydown', onKey, true);
    if (back && back.isConnected) { try { back.focus({ preventScroll: true }); } catch (e) { } } back = null;
  }
  function trap(e, root) {
    const f = [...root.querySelectorAll('button')]; if (!f.length) return; const i = f.indexOf(document.activeElement);
    if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
  }
  function onKey(e) {
    if (!box) return;
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); }
    else if (e.key === 'ArrowRight' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); step(1); }
    else if (e.key === 'ArrowLeft' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); step(-1); }
    else if (e.key === 'Tab') trap(e, box);
  }
  const tabs = k => '<div class="awg-tabs" role="tablist">' + KEYS.map(x => `<button type="button" role="tab" aria-selected="${x === k}" data-awg-tab="${x}" class="${x === k ? 'on' : ''}"><i>${GUIDES[x].n}</i>${GUIDES[x].tab}</button>`).join('') + '</div>';
  function draw() {
    const G = GUIDES[cur.k], i = cur.i, s = G.steps[i], last = i === G.steps.length - 1;
    box.querySelector('.awg-p').innerHTML =
      `<div class="awg-h"><span class="awg-q" aria-hidden="true">?</span><span class="awg-t" id="awgT"><b>${esc(G.title)}</b><span>Guide ${G.n} of 3 \u00b7 Step ${i + 1} of ${G.steps.length}</span></span>` +
      `<button type="button" class="awg-hb" data-awg-print>Print PDF</button><button type="button" class="awg-hb" data-awg-page>All steps</button><button type="button" class="awg-x" data-awg-close aria-label="Close the guide">\u00d7</button></div>` +
      tabs(cur.k) +
      `<div class="awg-b"><div class="awg-l"><span class="awg-big">${i + 1}</span><h2>${esc(s[0])}${tag(cur.k, i)}</h2><p>${esc(s[1])}</p>` +
      `<button type="button" class="awg-go" data-awg-go>Go there: ${esc(s[4].split(' \u00b7 ')[0])} \u203a</button></div>` +
      `<div class="awg-r"><div class="awg-cap">On the site</div><div class="awg-mini">${MINI[s[2]]}</div></div></div>` +
      `<ol class="awg-dots">${G.steps.map((t, j) => `<li class="${j < i ? 'done' : j === i ? 'now' : ''}"><button type="button" data-awg-dot="${j}" aria-label="Step ${j + 1}: ${esc(t[0])}"${j === i ? ' aria-current="step"' : ''}><i>${j < i ? '\u2713' : j + 1}</i><em>${esc(t[0])}</em></button></li>`).join('')}</ol>` +
      `<div class="awg-f"><span class="awg-note">${esc(G.note)}</span><button type="button" class="awg-w" data-awg-back${i ? '' : ' disabled'}>\u2039 Back</button>` +
      `<button type="button" class="awg-k" data-awg-next>${last ? (cur.k === KEYS[KEYS.length - 1] ? 'Done' : 'Next guide \u203a') : 'Next \u203a'}</button></div>`;
  }
  function step(d) {
    const G = GUIDES[cur.k], j = cur.i + d;
    if (j < 0) return;
    if (j >= G.steps.length) { const n = KEYS.indexOf(cur.k) + 1; if (n >= KEYS.length) { close(); return; } cur = { k: KEYS[n], i: 0 }; }
    else cur.i = j;
    draw(); const nb = box.querySelector('[data-awg-next]'); if (nb) nb.focus();
  }
  function open(k, i, from) {
    close();
    cur = { k: GUIDES[k] ? k : 'groups', i: Math.max(0, Math.min(5, i | 0)) };
    back = from || document.activeElement;
    box = document.createElement('div'); box.className = 'awg'; box.dataset.awgGuide = cur.k;
    box.innerHTML = '<div class="awg-p" role="dialog" aria-modal="true" aria-labelledby="awgT"></div>';
    box.addEventListener('click', e => {
      const t = e.target;
      if (t === box || t.closest('[data-awg-close]')) { close(); return; }
      const tb = t.closest('[data-awg-tab]'); if (tb) { cur = { k: tb.dataset.awgTab, i: 0 }; draw(); box.querySelector(`[data-awg-tab="${cur.k}"]`).focus(); return; }
      const dt = t.closest('[data-awg-dot]'); if (dt) { cur.i = +dt.dataset.awgDot; draw(); box.querySelector(`[data-awg-dot="${cur.i}"]`).focus(); return; }
      if (t.closest('[data-awg-next]')) step(1); else if (t.closest('[data-awg-back]')) step(-1);
      else if (t.closest('[data-awg-go]')) { const r = GUIDES[cur.k].steps[cur.i][3]; close(); go(r); }
      else if (t.closest('[data-awg-print]')) window.open(printUrl(cur.k), '_blank');
      else if (t.closest('[data-awg-page]')) location.href = BASE + 'guides.html#' + cur.k;
    });
    document.body.appendChild(box); draw(); document.addEventListener('keydown', onKey, true);
    box.querySelector('[data-awg-next]').focus();
    return box;
  }

  // ---------- B: the Guides page, all steps at once
  function page(el, k) {
    k = GUIDES[k] ? k : 'groups';
    const G = GUIDES[k];
    el.innerHTML = `<div class="awg-ph"><div><div class="awg-mono awg-kick">Guides \u00b7 ${G.n} of 3</div><h1>${esc(G.title)}</h1></div>` +
      `<div class="awg-pa"><button type="button" class="awg-w" data-awg-step1>Step by step</button><a class="awg-w awg-a" href="${BASE}pd/onboarding/${PDF[k]}.pdf" download>Download PDF</a><button type="button" class="awg-k" data-awg-print>Print PDF</button></div></div>` + tabs(k) +
      `<div class="awg-path">${G.steps.map((s, i) => `<section class="awg-row"><span class="awg-rn">${i + 1}</span><div class="awg-rt"><h2>${esc(s[0])}${tag(k, i)}</h2><p>${esc(s[1])}</p>` +
        `<button type="button" class="awg-go sm" data-awg-go="${i}">Go there: ${esc(s[4].split(' \u00b7 ')[0])} \u203a</button></div><div class="awg-rm"><div class="awg-mini">${MINI[s[2]]}</div></div></section>`).join('')}</div>` +
      `<p class="awg-foot">${esc(G.note)}</p>`;
    el.onclick = e => {
      const t = e.target, tb = t.closest('[data-awg-tab]');
      if (tb) { history.replaceState(null, '', '#' + tb.dataset.awgTab); page(el, tb.dataset.awgTab); return; }
      const g = t.closest('[data-awg-go]'); if (g) { go(G.steps[+g.dataset.awgGo][3]); return; }
      if (t.closest('[data-awg-print]')) window.open(printUrl(k), '_blank');
      else if (t.closest('[data-awg-step1]')) open(k, 0, t);
    };
  }

  // ---------- the PDFs: a landscape poster and a portrait checklist for each guide
  function poster(k) {
    const G = GUIDES[k];
    return `<section class="awg-sheet awg-land"><header class="awg-sh"><span class="awg-logo">E</span><div><span class="awg-mono">Elementary Math \u00b7 Guide ${G.n} of 3</span><b>${esc(G.title)}</b></div></header>` +
      `<div class="awg-grid">${G.steps.map((s, i) => `<div class="awg-cell"><div class="awg-ch"><span class="awg-cn">${i + 1}</span><b>${esc(s[0])}</b>${tag(k, i)}</div><div class="awg-cm"><div class="awg-mini">${MINI[s[2]]}</div></div><p>${esc(s[1])}</p></div>`).join('')}</div>` +
      `<p class="awg-pf"><span class="awg-rl">Note</span>${esc(G.note)}</p></section>`;
  }
  function checklist(k) {
    const G = GUIDES[k];
    return `<section class="awg-sheet awg-port"><header class="awg-sh"><span class="awg-logo">E</span><div><span class="awg-mono">Elementary Math \u00b7 Guide ${G.n} of 3 \u00b7 Checklist</span><b>${esc(G.title)}</b></div></header>` +
      G.steps.map((s, i) => `<div class="awg-wr"><span class="awg-cn">${i + 1}</span><div class="awg-wt"><b>${esc(s[0])}${tag(k, i)}</b><span>${esc(s[1])}</span><span class="awg-wh">Where: ${esc(s[4])}</span></div><span class="awg-tick"><i></i>Done</span></div>`).join('') +
      `<p class="awg-pf"><span class="awg-rl">Note</span>${esc(G.note)}</p><div class="awg-notes"><b>My notes</b><i></i><i></i><i></i></div></section>`;
  }
  function sheets(el, k) { const ks = GUIDES[k] ? [k] : KEYS; el.innerHTML = ks.map(x => poster(x) + checklist(x)).join(''); }

  window.AwsajGuides = { GUIDES, KEYS, PDF, MINI, open, close, page, sheets, go, printUrl };
})();
