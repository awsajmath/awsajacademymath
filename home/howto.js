/* The site's hover tips for buttons with no words of their own (help access 1), and the loader of Help and the Guides.
   The "How this works" panel that was here is now Help (home/help.js; its words are in home/help-words.js; Tim, 26 Dec). */
(function () {
  'use strict';
  if (window.AwsajHowto) return;
  const me = document.currentScript && document.currentScript.src;
  if (me && !document.querySelector('link[href*="howto.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = me.replace(/howto\.js(\?.*)?$/, 'howto.css'); document.head.appendChild(l); }
  // Help (Tim, 26 Dec): one Help button on every page; the pages that load this file get it too
  if (me && !window.AwsajHelp && !document.querySelector('script[src*="home/help.js"]')) { const s = document.createElement('script'); s.src = me.replace(/howto\.js(\?.*)?$/, 'help.js'); document.head.appendChild(s); }
  // the Guides (Tim 21 Dec): the three teacher guides and a guide on every section (home/guides.js, its own CSS)
  if (me && !window.AwsajGuides && !document.querySelector('script[src*="guides.js"]')) { const g = document.createElement('script'); g.src = me.replace(/howto\.js(\?.*)?$/, 'guides.js'); document.head.appendChild(g); }
  /* Hover tips (help access 1): buttons, chips and assessment names that had no tip get a title, so tips.js shows the
     site's black tip with a gold title (the words before ': ' are the gold title). Only elements with no title of their own;
     a title set here is kept up to date when the button's words change. Lesson and assessment items that already open a
     pop-up on hover (My Teaching) and the assessment name chips (their own tip) are left alone. */
  const lab = e => (e.innerText || e.textContent || '').trim().split('\n')[0].replace(/\s+/g, ' ').replace(/^[^A-Za-z0-9]+/, '').replace(/[\s\u203a\u25be\u25b4\u25b8>]+$/, '').trim();
  const sib = (e, sel) => { const r = e.parentElement && e.parentElement.querySelector(sel); return r ? lab(r) : ''; };
  const FOOT = { howto: 'How we teach: pacing, pathways, groups and the shape of every lesson.',
    extra: 'Extra files: more White Rose files by grade, and the Common Core mapping sheets.',
    assess: 'Assessments: every assessment, by pathway.', track: 'My Teaching: your groups, week by week.' };
  const FORM = { 'Form A': 'Form A: one of two matching forms. Give either one.', 'Form B': 'Form B: the second form. Use it for the strand retest at the end of the domain.',
    Pre: 'Pre: give it on the unit\u2019s first day.', Post: 'Post: give it on the unit\u2019s last day.', 'Version A': 'Version A: for everyone, at the end of the domain.',
    'Version B': 'Version B: a retake for students who need one.', 'One form': 'One form: this assessment has one form.' };
  const LOOK = { light: 'Light: the usual look.', dark: 'Dark: a dark screen, easier on the eyes in a dim room.', lavender: 'Soft lavender: a calm, low-glare look.' };
  const NFDO = { steps: 'Choose step by step: which facts, which drill, how long, how many.', one: 'One student: a drill for one student at a time.',
    set: 'Settings: more choices for the drills.', sheets: 'Practice sheets: print a sheet with its answer key.', nod: 'Number of the Day: a printable page, levels 1 to 7.',
    written: 'Written methods: 3 column problems a week, on the board or on paper. No timer.',
    rec: 'Recording paper: for scores during board rounds. Nothing is saved on the site.', nextlv: 'Next level: move the class up one level.',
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
    ['.mt-link', e => /how grouping works/i.test(lab(e)) ? 'How grouping works: when to make a new group.' : /date/i.test(lab(e)) ? 'Change the date: move this assessment for this group only.' : /^change/i.test(lab(e)) ? 'Change: this group\u2019s pathway and starting place.' : ''],
    ['.mt-pin', () => 'Pin open: this group stays open when you fold all.'],
    ['.mt-given', () => 'Mark given: check it off when the class has done this assessment.'],
    ['.mt-pastb', () => 'Past assessments: the ones already given or with a past date.'],
    ['.mt-fold', e => lab(e) + ': show or hide the rest of the week.'], ['.mt-allb', e => lab(e).replace(/\s*\(\d+\)$/, '') + ': the whole list, in order.'],
    // strand page
    ['.pw-views [data-view=catch]', () => 'Catch-up path: short version of each lesson, about 15 minutes. For 1 or 2 grades behind.'], ['.pw-views [data-view=crit]', () => 'Short path: whole lessons, key ones only. For 3 or more grades behind.'], ['.pw-views [data-view=full]', () => 'Full path: every lesson. After a step check that is not passed yet.'],
    ['.pwp-pace', () => 'Pacing with: what sets the stop day for the countdown. Saved on this device.'],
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
      if (done.has(e) || e.dataset.awtip != null || e.closest('.an-chip,.ah,#awTip')) return;
      const own = e.getAttribute('title'); if (own && !e.dataset.awtf) return;
      let t = ''; try { t = fn(e) || ''; } catch (er) { t = ''; }
      if (!t) return; done.add(e); if (t !== own) { e.setAttribute('title', t); e.dataset.awtf = '1'; }
    }));
  }
  let tq = 0; const later = () => { clearTimeout(tq); tq = setTimeout(tipPass, 120); };
  const startTips = () => { tipPass(); new MutationObserver(later).observe(document.body, { childList: true, subtree: true, characterData: true }); };
  if (document.body) startTips(); else document.addEventListener('DOMContentLoaded', startTips);
  window.AwsajHowto = { tipPass, RULES };
})();
