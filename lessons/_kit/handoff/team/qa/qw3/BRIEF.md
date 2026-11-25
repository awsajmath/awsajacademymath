# QA wave 3 reviewer brief (G2, branch qw3, 25 Nov)

You are an independent reviewer with fresh eyes. Your lessons: lessons/_kit/handoff/team/qa/qw3/qN.tsv (N in your task):
one line per lesson: `<id>\t<def file in lessons/_kit/defs/>`.
Follow lessons/_kit/handoff/team/qa/QA_BRIEF.md EXACTLY (method, checks, fix rules, log format, types), with these changes:
- Your log file: lessons/_kit/handoff/team/qa/qw3/qN_log.md (not parts/gN_log.md).
- Scratch output dir: /tmp/claude-0/-home-user-awsajacademymath/fe806174-c124-58dc-95a6-739e7fa05205/scratchpad/qa
- Spec to skim first: lessons/_kit/handoff/team/QA2.md, QA3.md, BUILD2.md, lessons/README.md ("Lesson content rules",
  "Fixed math words", "Teacher notes and tools"), lessons/HANDOFF.md section "Tim's answers, 24 Nov evening".
  Look at lessons/_kit/handoff/team/qa/qa1_log.md (G2 section) for the kinds of errors earlier reviewers found and how
  they fixed them (page cap via L["sheet_skip"] or moving a star-3 You Do to Extra; num-size FAILs fixed via def params).
- Page caps: G2 5 pages; Extra Practice max 2 pages.
- Qatari money only (dh/dirham up to G2; never $, cents, dollars, pounds, pence in student/teacher text). Keep lesson
  TITLES and ids exactly as they are even if they say pounds/pence/metres (the site links by title); fix the content.
- SLASH FRACTIONS (QA3.md): any a/b fraction a student can SEE as a slash must become stacked. The renderer already
  stacks plain "3/4" in HTML text (sheets, slides, notes), so look at the rendered output: slides PNGs, pages.png,
  and grep the visible text of lessons/<slug>/sheet.html and index.html. Typical leftovers: a blank over a number
  ("___/6", "{B}/6"), fractions drawn as SVG <text> "3/4", tool/answer strings that print raw. Fix in the def using the
  kit's stacked helpers (see render_html.frac_html / frac_box, the UNIT_BOX pattern in defs/_yb18.py fr(), svg.py
  fraction helpers, or how other defs build `<span class="sfrac">...`). Never change a fraction that is already stacked.
- The renderer is LOCKED: content fixes only in your lesson def files. Never edit shared helpers defs/_*.py, render_*.py,
  lessons.py, svg.py, check_layout.py, audit.py, player files. If a def file is shared by several lessons, only change
  the parts for your ids. Do NOT touch any lesson in qa/r7_fail_ids.txt (another session owns them).
- Rendering is slow (other reviewers run at once on 4 CPUs). Use qa_lesson.sh for the first look; for re-checks after a
  fix you may run just `python3 render_site.py ID` + audit + check_layout and pdftoppm the changed pages.
  Run renders in the foreground with a long timeout (600000 ms). If a render crashes on index.json, re-run.
- Never git add/commit/push/checkout/stash/reset. The lead commits (it commits as lessons appear in your log).
- Be thorough but keep moving: every lesson in your file must be reviewed and logged. Write the log entry for each lesson
  as soon as you finish it, AFTER its final re-render passes (so the lead can commit it).
- End the log with "## Needs shared fix" and the COUNTS line. Final answer: the COUNTS line, lessons still failing
  anything (with why), Needs shared fix items. Keep it short.
