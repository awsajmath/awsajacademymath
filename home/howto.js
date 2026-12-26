/* "How this works" (Tim, 19 Dec, help access 2): one shared panel for every page's header block.
   Cream panel, black heading bar, numbered gold circles, short plain sentences, Close + Esc.
   Use: any element with data-howto="<page key>" opens that page's panel (one click handler for the whole page), or
   window.AwsajHowto.open(key | {title, sub, steps: [[name, words], ...], next}). Loads its own howto.css (one script tag).
   Pages: home, grade, assess-home, assess-grade, assess-strand, teaching, strand, nf. */
(function () {
  'use strict';
  if (window.AwsajHowto) return;
  const me = document.currentScript && document.currentScript.src;
  if (me && !document.querySelector('link[href*="howto.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = me.replace(/howto\.js(\?.*)?$/, 'howto.css'); document.head.appendChild(l); }
  // the Guides (Tim 21 Dec): the three teacher guides and a guide on every section (home/guides.js, its own CSS)
  if (me && !window.AwsajGuides && !document.querySelector('script[src*="guides.js"]')) { const g = document.createElement('script'); g.src = me.replace(/howto\.js(\?.*)?$/, 'guides.js'); document.head.appendChild(g); }
  const GROUPING = 'Analyze your class for natural groupings, and take class dynamics into account. 1 to 3 groups is generally best. Groups and pathways can be changed any time.';
  const PAGES = {
    home: { title: 'Home', sub: 'Your class at a glance',
      steps: [['Your groups', 'Each group\u2019s lesson for today and its next assessment. Press Lesson for its PDF, Slides, practice and help. Press the group\u2019s name, or Open Your groups, for its full card.'],
        ['The two panels', 'Grade level pathway: pick a grade. Intervention pathway: pick a strand.'],
        ['Making groups', GROUPING],
        ['Which pathway', 'Intervention is for students more than 2 years behind AND who cannot access the grade level curriculum. Students who are low but can access it generally stay on grade level.'],
        ['Your path', 'Six steps for each unit. Open Your groups to see which step each group is on, and what to do next.']],
      next: 'New here? Press Start next to Set up my groups. It takes 4 short steps.' },
    grade: { title: 'The grade page', sub: 'One domain at a time',
      steps: [['The poster', 'The open domain, the school days left (Countdown) and your pacing: Standard, Priority or Essential.'],
        ['1 Domain', 'The domains across the year, with their dates and weeks. Press one to see its units.'],
        ['2 Unit', 'Press a unit to see its lessons and assessments below.'],
        ['3 Lessons', 'One line for each lesson: Teach, Practice and Help. The assessments sit where they are given: Required is for every student, Suggested is your choice. This week\u2019s lessons are big. Press any lesson\u2019s name to make it big or small.'],
        ['The tabs', 'Teach is the domain chart. Quarters, Units, Standards and Assessments show the whole year. Press a standard to see every lesson for it.']],
      next: 'Open this week\u2019s lesson and press Teach. Mark it Taught when you finish.' },
    'assess-home': { title: 'Assessments', sub: 'Every assessment, by pathway',
      steps: [['The names', 'Strand assessment, Unit pre/post assessment, Weekly quiz and Domain assessment. Each has its own colored chip.'],
        ['Grade level pathway', 'One page per grade, in teaching order. Pick the pacing your class follows.'],
        ['Intervention pathway', 'One page per strand: the Strand assessment, then a step check and pathway quizzes for each grade step.'],
        ['The three-part button', 'PRINT Paper (green), SHOW On the board (black), CHECK Key (purple).'],
        ['Skills tracker', 'Paper books and Excel sheets to record the skills each student can do on their own.']],
      next: 'Pick your grade or strand. Your Upcoming assessment also shows in My Teaching.' },
    'assess-grade': { title: 'Assessments for one grade', sub: 'In teaching order',
      steps: [['Pacing', 'Pick Standard, Priority or Essential: the pacing your class or group follows.'],
        ['Strand assessment', 'Before each strand\u2019s first unit. It shows where each student starts.'],
        ['Unit pre/post assessment', 'Pre on the unit\u2019s first day, post on its last day.'],
        ['Weekly quiz', 'One each week, on the review day. Click a week to open it.'],
        ['Domain assessment', 'At the end of the domain. Version A for everyone, Version B to retake.']],
      next: 'Print the paper for your Upcoming assessment, or show it on the board.' },
    'assess-strand': { title: 'Assessments for one strand', sub: 'Intervention pathway',
      steps: [['Strand assessment', 'Required: before the strand is first taught (often day 1 of a domain), Form A or Form B. It shows which step each student starts on. At the end of the domain, the strand retest (Form B) and the grade level domain assessment are both required. The rest are suggested.'],
        ['Step check Before', 'On the first day of a grade step.'],
        ['Pathway quiz', 'On each review day. It helps you catch gaps early.'],
        ['After A and After B', 'After A on the last day. After B only for students who missed skills.'],
        ['Skills tracker', 'One sheet per student for this strand.']],
      next: 'Give the Strand assessment, then make 1 to 3 groups. ' + 'Groups and pathways can be changed any time.' },
    teaching: { title: 'My Teaching', sub: 'Your groups, week by week',
      steps: [['Each group', 'A band in its pathway color, with its Your path line. Fold, open or pin it.'],
        ['Upcoming assessment', 'The next assessment for the group, with Paper, On the board and Key.'],
        ['This week', 'Today\u2019s lesson in the big tile, then the other days. Mark each lesson Taught or Skip.'],
        ['Lessons to the end', 'The milestones left in the unit, with the number of lessons left.'],
        ['Grouping', GROUPING]],
      next: 'Open today\u2019s lesson. Hover or click any lesson or assessment to see its options.' },
    strand: { title: 'The strand page', sub: 'Intervention pathway',
      steps: [['Strand assessment', 'Required: before the strand is first taught (often day 1 of a domain), Form A or Form B.'], ['Starting grade', 'Pick the grade where the group starts in 1 Grade.'],
        ['Step check Before', 'On the first day.'], ['The lessons', 'Pick a unit in 2 Unit, then teach its lessons in order. Press a lesson\u2019s name to fold it to one line. The Short path has the key lessons only.'],
        ['Step check After', 'At the end of each grade step, then keep going up. Stop when the grade level group finishes its domain, then give the strand retest (Form B) and the domain assessment. If every group is on Intervention, stop when the pathway schedule ends.']],
      next: 'Intervention is for students more than 2 years behind AND who cannot access the grade level curriculum.' },
    nf: { title: 'Number Fluency', sub: '2 minutes a day',
      steps: [['Grade and level', 'Pick the class\u2019s grade and level at the top. It is kept on this device only.'],
        ['Run a drill', '2 minutes on the board. Press the gold Start for today\u2019s choices, or choose step by step: which facts, which drill, how long, how many.'],
        ['Print practice', 'Practice sheets with answer keys, Number of the Day and recording paper. Each sheet has a code: type it in Mark a sheet to show the answers on the board.'],
        ['Follow the ladder', 'Each grade has 18 levels, about two school weeks each. It generally helps to move up when most of the class gets most facts right.'],
        ['In every lesson', 'The same drill is one tap away: the Fluency \u00b7 2 min button. Nothing about students is saved.']],
      next: 'Press the gold Start to run today\u2019s drill.' }
  };
  const esc = x => String(x == null ? '' : x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  let box = null, back = null;
  function close() {
    if (!box) return; box.remove(); box = null; document.removeEventListener('keydown', onKey, true);
    if (back && back.isConnected) { try { back.focus({ preventScroll: true }); } catch (e) { } } back = null;
  }
  function onKey(e) {
    if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); return; }
    if (e.key === 'Tab' && box) { const f = [...box.querySelectorAll('button')]; if (!f.length) return; const i = f.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); } }
  }
  function open(spec, from) {
    const key = typeof spec === 'string' ? spec : (spec && spec.key) || '';
    const P = typeof spec === 'string' ? PAGES[spec] : spec; if (!P) return null;
    close(); back = from || document.activeElement;
    box = document.createElement('div'); box.className = 'aw-hw'; box.dataset.howtoPanel = key;
    box.innerHTML = `<div class="aw-hwp" role="dialog" aria-modal="true" aria-labelledby="awHwT"><div class="aw-hwh"><span class="aw-hwq" aria-hidden="true">?</span>` +
      `<span class="aw-hwt" id="awHwT"><b>How this works</b><span>${esc(P.title)}${P.sub ? ' \u00b7 ' + esc(P.sub) : ''}</span></span>` +
      `<button type="button" class="aw-hwx" data-howto-close aria-label="Close How this works">\u00d7</button></div>` +
      `<ol class="aw-hws">${P.steps.map((s, i) => `<li><i>${i + 1}</i><div><b>${esc(s[0])}</b><span>${esc(s[1])}</span></div></li>`).join('')}</ol>` +
      `<div class="aw-hwf">${P.next ? `<p><b>What to do next</b>${esc(P.next)}</p>` : '<span></span>'}<button type="button" class="aw-hwc" data-howto-close>Close</button></div></div>`;
    box.addEventListener('click', e => { if (e.target === box || e.target.closest('[data-howto-close]')) close(); });
    document.body.appendChild(box); document.addEventListener('keydown', onKey, true);
    box.querySelector('.aw-hwc').focus();
    return box;
  }
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('[data-howto]');
    if (!b || !PAGES[b.dataset.howto]) return;
    e.preventDefault();
    // a guide on every section (Tim 21 Dec): light up each part of the page in turn; the list panel stays one click away
    if (window.AwsajGuides && !b.hasAttribute('data-howto-list')) window.AwsajGuides.tour(b.dataset.howto, b); else open(b.dataset.howto, b);
  });

  /* Hover tips (help access 1): buttons, chips and assessment names that had no tip get a title, so tips.js shows the
     site's black tip with a gold title (the words before ': ' are the gold title). Only elements with no title of their own;
     a title set here is kept up to date when the button's words change. Lesson and assessment items that already open a
     pop-up on hover (My Teaching) and the assessment name chips (their own tip) are left alone. */
  const lab = e => (e.innerText || e.textContent || '').trim().split('\n')[0].replace(/\s+/g, ' ').replace(/^[^A-Za-z0-9]+/, '').replace(/[\s\u203a\u25be\u25b4\u25b8>]+$/, '').trim();
  const sib = (e, sel) => { const r = e.parentElement && e.parentElement.querySelector(sel); return r ? lab(r) : ''; };
  const FOOT = { howto: 'How we teach: the teaching routines behind every lesson.', ccss: 'Common Core coverage: which lessons teach each standard.',
    fluency: 'Fluency Up!: Fluency Bee and the Fluency Boost decks, with slides, worksheets and answers.', boost: 'Power Up!: Flashback 4 decks, reasoning banks and stretch sheets for every block.',
    assess: 'Assessments: every assessment, by pathway.', track: 'My Teaching: your groups, week by week.' };
  const FORM = { 'Form A': 'Form A: one of two matching forms. Give either one.', 'Form B': 'Form B: the second form. Use it for the strand retest at the end of the domain.',
    Pre: 'Pre: give it on the unit\u2019s first day.', Post: 'Post: give it on the unit\u2019s last day.', 'Version A': 'Version A: for everyone, at the end of the domain.',
    'Version B': 'Version B: a retake for students who need one.', 'One form': 'One form: this assessment has one form.' };
  const LOOK = { light: 'Light: the usual look.', dark: 'Dark: a dark screen, easier on the eyes in a dim room.', lavender: 'Soft lavender: a calm, low-glare look.' };
  const NFDO = { steps: 'Choose step by step: which facts, which drill, how long, how many.', one: 'One student: a drill for one student at a time.',
    set: 'Settings: more choices for the drills.', sheets: 'Practice sheets: print a sheet with its answer key.', nod: 'Number of the Day: a printable page, levels 1 to 7.',
    how: 'How this works: a short guide to this page.', rec: 'Recording paper: for scores during board rounds. Nothing is saved on the site.', nextlv: 'Next level: move the class up one level.',
    today: 'Start today\u2019s round: today\u2019s choices on the board, ready to go.', playlv: 'Play this level: a drill of this ladder level on the board.' };
  const DRILL = { paper: 'One at a time: one fact on the screen at a time.', four: 'Four boxes: four facts at once, in four boxes.', chain: 'Chain: each answer starts the next fact.', say: 'Say it: the class says the answer out loud.' };
  const RULES = [
    // Home
    ['.hm2-slimt', e => 'Your path: ' + lab(e) + '. Click to see what this step is about and what to do.'],
    ['.hm2-lk', e => /show/i.test(lab(e)) ? 'Show steps: open all 6 steps of Your path.' : /fold/i.test(lab(e)) ? 'Fold the steps: back to one short line.' : ''],
    ['[data-act=mygroups]', () => 'Change my groups: names, pathways and starting places. You can change them any time.'],
    ['[data-act=setup]', () => 'More settings: your name, the grades you teach and the pacing.'],
    ['.hm2-at', e => 'Today\u2019s lesson: ' + lab(e) + '. PDF and Slides are beside it.'],
    ['.hm2-aup b', e => 'Upcoming assessment: ' + lab(e) + '. Paper prints it. The group\u2019s page in My Teaching has the key and slides.'],
    ['.hm2-afoot', e => 'This group in My Teaching: its week, lessons and assessments.'],
    ['[data-hm2-page]', e => FOOT[e.dataset.hm2Page] || ''],
    // breadcrumbs and top-level page parts
    ['.ma-crumbs [data-crumb]', e => 'Go back: ' + lab(e) + '.'],
    // grade page
    ['[data-grade-tab=teach]', () => 'Teach: this domain, week by week.'], ['[data-grade-tab=quarters]', () => 'Quarters: the whole year in four quarters.'], ['[data-grade-tab=units]', () => 'Units: every unit with its dates. Press one to open its lessons.'], ['[data-grade-tab=std]', () => 'Standards: press a standard to see every lesson for it.'], ['[data-grade-tab=assess]', () => 'Assessments: every assessment, unit by unit.'],
    ['a[data-gp-dl]', e => e.dataset.gpDl + ': open this PDF to read or print it.'],
    ['[data-plan-unit]', e => { const d = lab(e.querySelector('span') || e); return lab(e).replace(d, '').trim() + ': open its lessons. The first lesson is on ' + d + '.'; }],
    ['.pc-cd[data-std]', e => lab(e) + ': see every lesson for this standard.'],
    ['.gp-dl > summary', () => 'Downloads: this grade\u2019s plans and lists as PDF.'],
    ['.pc-cell[data-unit]', e => lab(e.querySelector('b') || e) + ': show this domain\u2019s units.'],
    ['.pc-cell[data-gp-exam]', () => 'Domain assessment: go to it, after the last unit.'],
    ['.pc-cell[data-gp-unit], .pc-cell[data-pw-unit]', e => lab(e.querySelector('b') || e) + ': show its lessons and assessments.'],
    ['.pc-cell[data-plan-std]', e => lab(e.querySelector('b') || e) + ': show its standards.'],
    ['.pc-cell[data-std-row]', e => e.dataset.stdRow + ': show every lesson for this standard.'],
    ['[data-units-row]', e => lab(e.querySelector('b') || e) + ': open or close its lessons.'],
    ['[data-pc-big]', e => e.getAttribute('aria-expanded') === 'true' ? 'Back to one line.' : 'Show this lesson big.'],
    ['[data-pc-more]', e => /less/i.test(lab(e)) ? 'Less: back to one line.' : 'More: the rest of this lesson\u2019s buttons.'],
    ['[data-fold-all=close]', () => 'Close all: fold every unit back to one line.'],
    ['.ll-strandchip', e => lab(e) + ': the Intervention strand that matches this unit.'],
    ['[data-gp-thisweek]', () => 'This week: jump to this week\u2019s lessons.'],
    ['.as-ck', () => 'Checklist: what to do before, during and after this assessment. Check marks are saved on this device.'],
    ['.ab3-f', e => FORM[lab(e)] || lab(e) + ': choose this form for Paper, On the board and Key.'],
    ['[data-ngroups]', e => (e.dataset.ngroups === '1' ? 'Whole class' : e.dataset.ngroups + ' groups') + ': plan the lesson for this many groups.'],
    ['[data-act=copyplan]', () => 'Copy the plan: copy the group plan to paste it in your notes.'],
    // Assessments
    ['.an-key > summary', () => 'Assessment names: what each name means and when to give it.'],
    ['.al-gc[data-al-grade]', e => lab(e.querySelector('.al-gnm') || e) + ': every assessment for this grade, in teaching order.'],
    ['.al-sc', e => lab(e.querySelector('.al-gnm') || e) + ': the Strand assessment, then the checks and quizzes for each step.'],
    ['.al-rt', e => { const s = sib(e, '.al-rs'); return lab(e) + (s ? ': ' + s + '.' : ''); }],
    ['.al-pace', e => lab(e.querySelector('b') || e).split(' ')[0] + ': the assessments for this pacing.'],
    ['.al-q > summary', e => lab(e) + ': open this weekly quiz.'],
    ['.as-b', e => /^print$/i.test(lab(e)) ? 'Print: print this PDF.' : /^week \d+/i.test(lab(e)) ? lab(e) + ': the quiz for that review week.' : lab(e) + ': open it.'],
    // My Teaching
    ['.mt-gchips', () => 'Your groups: each one has its band below.'],
    ['[data-mt-share], .pg-btn', e => /another computer/i.test(lab(e)) ? 'Use on another computer: a link that carries your groups and marks. Nothing is kept on the website.' : /my groups/i.test(lab(e)) ? 'My groups: names, pathways and starting places.' : ''],
    ['.mt-ob', e => /fold all/i.test(lab(e)) ? 'Fold all: every group folds to one short band. Pinned groups stay open.' : /open all/i.test(lab(e)) ? 'Open all: open every group.' : /^open/i.test(lab(e)) ? 'Open: show this group\u2019s week.' : /^fold/i.test(lab(e)) ? 'Fold: fold this group to one short band.' : ''],
    ['.mt-link', e => /how this works/i.test(lab(e)) ? 'How this works: grouping guidance.' : /date/i.test(lab(e)) ? 'Change the date: move this assessment for this group only.' : /^change/i.test(lab(e)) ? 'Change: this group\u2019s pathway and starting place.' : ''],
    ['.mt-pin', () => 'Pin open: this group stays open when you fold all.'],
    ['.mt-given', () => 'Mark given: check it off when the class has done this assessment.'],
    ['.mt-pastb', () => 'Past assessments: the ones already given or with a past date.'],
    ['.mt-fold', e => lab(e) + ': show or hide the rest of the week.'], ['.mt-allb', e => lab(e).replace(/\s*\(\d+\)$/, '') + ': the whole list, in order.'],
    // strand page
    ['.pw-views [data-view=catch]', () => 'Catch-up path: the most important lessons only, about 15 minutes each.'], ['.pw-views [data-view=crit]', () => 'Short path: the key lessons only.'], ['.pw-views [data-view=full]', () => 'Full path: every lesson in the strand.'],
    ['.pwp-how', () => 'How this works: the five steps and the countdown.'], ['.pwp-pace', () => 'Pacing with: what sets the stop day for the countdown. Saved on this device.'],
    ['[data-pw-step]', e => lab(e) ? (e.dataset.pwStep ? lab(e) + ': show this grade\u2019s step only.' : lab(e) + ': show every grade.') : ''],
    ['.as-more > summary', () => 'More assessments: the grade level rung assessments for this step, if you want them.'],
    ['details > summary', e => lab(e) ? lab(e).split(':')[0] + ': open to see more.' : ''],
    // Number Fluency
    ['[data-lk]', e => LOOK[e.dataset.lk] || ''], ['button.gp[data-g]', e => (e.getAttribute('aria-label') || lab(e)) + ': the class\u2019s grade. Kept on this device only.'],
    ['[data-drill]', e => DRILL[e.dataset.drill] || ''], ['[data-do]', e => NFDO[e.dataset.do] || ''],
    ['[data-do=older]', e => { const t = lab(e.querySelector('b') || e); return t + ': ' + lab(e).replace(t, '').trim(); }],
    ['.every .chip', e => ({ PDF: 'PDF: the student sheet.', Slides: 'Slides: the lesson on the board.', Print: 'Print: the sheets for the lesson.' }[lab(e)] || lab(e) + ': the 2-minute drill inside every lesson.')],
    ['#markF button', () => 'Mark it: type the sheet\u2019s code, then the answers show on the board.'],
    ['button:not([title])', e => lab(e) === 'All assessments' ? 'All assessments: back to every assessment, by pathway.' : '']
  ];
  function tipPass() {
    const done = new Set();
    RULES.forEach(([sel, fn]) => document.querySelectorAll(sel).forEach(e => {
      if (done.has(e) || e.dataset.awtip != null || e.closest('.an-chip,.aw-hw,#awTip')) return;
      const own = e.getAttribute('title'); if (own && !e.dataset.awtf) return;
      let t = ''; try { t = fn(e) || ''; } catch (er) { t = ''; }
      if (!t) return; done.add(e); if (t !== own) { e.setAttribute('title', t); e.dataset.awtf = '1'; }
    }));
  }
  let tq = 0; const later = () => { clearTimeout(tq); tq = setTimeout(tipPass, 120); };
  const startTips = () => { tipPass(); new MutationObserver(later).observe(document.body, { childList: true, subtree: true, characterData: true }); };
  if (document.body) startTips(); else document.addEventListener('DOMContentLoaded', startTips);
  window.AwsajHowto = { open, close, PAGES, tipPass, RULES };
})();
