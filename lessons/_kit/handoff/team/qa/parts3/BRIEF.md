# QA3 reviewer brief (wave 2, K and G1, 25 Nov)

You are an independent reviewer with fresh eyes. Your lessons: lessons/_kit/handoff/team/qa/parts3/qN.tsv (N in your task):
one line per lesson: `<id>\t<def file in lessons/_kit/defs/>`.
Follow lessons/_kit/handoff/team/qa/QA_BRIEF.md EXACTLY (method, checks, fix rules, log format, types), with these changes:
- Your log file: lessons/_kit/handoff/team/qa/parts3/qN_log.md (not parts/gN_log.md).
- Scratch output dir: /tmp/claude-0/-home-user-awsajacademymath/caade163-0150-5eb6-aca4-22f5b61a6f54/scratchpad/qa
- Spec to skim first: lessons/_kit/handoff/team/QA2.md, BUILD2.md, lessons/README.md ("Lesson content rules",
  "Fixed math words", "Teacher notes and tools"), lessons/HANDOFF.md section "Tim's answers, 24 Nov evening".
  Look at lessons/_kit/handoff/team/qa/qa1_log.md for the kinds of errors earlier reviewers found and how they fixed them
  (e.g. K page cap 4 fixed with L["sheet_skip"]=["ido"] or moving a star-3 You Do to Extra; num-size FAILs fixed with
  smaller boxes or bigger digits via def params).
- Page caps: K 4 pages, G1 5 pages; Extra Practice max 2 pages.
- The renderer is LOCKED: content fixes only in your lesson def files. Never edit shared helpers defs/_*.py, render_*.py,
  lessons.py, svg.py, check_layout.py, audit.py. If a def file is shared by several lessons, only change the parts for your ids.
- Rendering is slow (~2-3 min per lesson, other reviewers run at once on 4 CPUs). Use qa_lesson.sh for the first look;
  for re-checks after a fix you may run just `python3 render_site.py ID` + audit + check_layout and pdftoppm the changed pages.
  Run renders in the foreground with a long timeout (600000 ms). If a render crashes on index.json, re-run.
- Never git add/commit/push/checkout/stash/reset. The lead commits.
- Be thorough but keep moving: every lesson in your file must be reviewed and logged. Write the log entry for each lesson
  as soon as you finish it (so work survives if you are interrupted).
- End the log with "## Needs shared fix" and the COUNTS line. Final answer: the COUNTS line, lessons still failing anything
  (with why), Needs shared fix items. Keep it short.
