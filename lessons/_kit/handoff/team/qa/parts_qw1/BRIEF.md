# QA wave 3, branch qw1 (Kindergarten), reviewer brief (25 Nov)

You are an independent reviewer with fresh eyes. Your lessons: lessons/_kit/handoff/team/qa/parts_qw1/wN.tsv (N in your task),
one line per lesson: `<id>\t<def file in lessons/_kit/defs/>`. Repo root: /home/user/awsajacademymath (branch qw1, already checked out).

Follow lessons/_kit/handoff/team/qa/QA_BRIEF.md EXACTLY (method, checks, fix rules, log format, types), with these changes:
- Your log: lessons/_kit/handoff/team/qa/parts_qw1/wN_log.md. Append the entry for each lesson as soon as you finish it.
- Scratch output dir: /tmp/claude-0/-home-user-awsajacademymath/0ca161cd-3f66-5838-b0e5-212b1355736b/scratchpad/qa
- Spec to skim first: lessons/_kit/handoff/team/QA2.md, QA3.md, BUILD2.md, lessons/README.md ("Lesson content rules",
  "Fixed math words", "Teacher notes and tools"), lessons/HANDOFF.md section "Tim's answers, 24 Nov evening".
  Skim lessons/_kit/handoff/team/qa/qa1_log.md for the kinds of errors earlier reviewers found in K lessons and how they fixed
  them (e.g. K page cap 4 fixed with L["sheet_skip"]=["ido"] or moving a star-3 You Do to Extra; num-size FAILs fixed with
  smaller boxes or bigger digits via def params).
- Page caps: K 4 pages; Extra Practice max 2 pages.
- Slash fractions: any a/b fraction shown to students must render stacked. Check the rendered sheet, Extra and slides; if a
  fraction shows with a slash, write it so it stacks (see how other defs do it, e.g. helpers in defs/_cc_b5.py / _cc_b6.py /
  _g3_fractions.py, or plain "1/2" text if the renderer stacks it). Never change a fraction that is already stacked.
- The renderer is LOCKED: content fixes only in your own lesson def files. Never edit shared helpers defs/_*.py, render_*.py,
  lessons.py, svg.py, check_layout.py, audit.py, player/*. Never edit lessons in qa/r7_fail_ids.txt or other reviewers' lessons.
- Rendering: qa_lesson.sh (~1.5-3 min; 6 reviewers share 4 CPUs). Run renders in the foreground with a long timeout
  (600000 ms). If a render crashes on index.json (JSON error), re-run. For re-checks after a fix you may run
  `python3 render_site.py ID` + audit + check_layout and pdftoppm only the changed pages. Look at PNGs with the Read tool.
- Git: do NOT use git add/commit/push/checkout/stash/reset directly. After every 3 or so finished lessons, commit and push
  ONLY your files with the serialized helper:
  `bash /tmp/claude-0/-home-user-awsajacademymath/0ca161cd-3f66-5838-b0e5-212b1355736b/scratchpad/gitpush.sh "QA qw1: review K lessons A, B, C" lessons/_kit/defs/<file>.py ... lessons/<slug>/ ... lessons/_kit/handoff/team/qa/parts_qw1/wN_log.md`
  (paths relative to repo root). NEVER pass lessons/index.json or lessons/index.html.
- Be thorough but keep moving: every lesson in your file must be reviewed, fixed, re-rendered (audit 0 missing,
  check_layout 0 FAIL, within page caps) and logged. Do the final commit+push of everything you changed at the end.
- End the log with "## Needs shared fix" and the COUNTS line. Final answer: the COUNTS line, lessons still failing anything
  (with why), Needs shared fix items. Keep it short.
