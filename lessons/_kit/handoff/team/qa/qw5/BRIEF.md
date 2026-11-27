# qw5 reviewer brief (content QA wave 3, G4, 25 Nov)

You are an independent reviewer with fresh eyes. Your lessons: lessons/_kit/handoff/team/qa/qw5/bNN.tsv (NN in your task),
one line per lesson: `<id>\t<def file in lessons/_kit/defs/>`.
Follow lessons/_kit/handoff/team/qa/QA_BRIEF.md (method, checks, fix rules, log format, types) and
lessons/_kit/handoff/team/QA2.md + QA3.md, with these changes:
- Your log: lessons/_kit/handoff/team/qa/qw5/bNN_log.md (append one entry per lesson as soon as you finish it).
- Scratch output dir: /tmp/claude-0/-home-user-awsajacademymath/4f5fa5aa-5bd8-5e9e-b9e1-f193958a874f/scratchpad/qa
- Spec to skim first: lessons/_kit/handoff/team/BUILD2.md, lessons/README.md ("Lesson content rules", "Fixed math words",
  "Teacher notes and tools"), lessons/HANDOFF.md section "Tim's answers, 24 Nov evening". Skim
  lessons/_kit/handoff/team/qa/qa2_log.md for the kinds of G4 errors earlier reviewers found and how they fixed them.
- CCSS test types: grep your id in lessons/_kit/handoff/team/tests/gaps_by_lesson.md ("### <id>"); add missing types.
- Page caps: G4 sheet 5 pages; Extra Practice max 2 pages.
- Slash fractions (QA3): any a/b fraction students or teachers SEE with a slash must become stacked. The renderer already
  stacks plain "3/4" and "1 1/4" in sheet/slide/notes text, so most text is fine. It does NOT stack: a blank numerator or
  denominator ("___/6", "[ ]/4"), "1/4s" (letter after), fractions inside SVG <text> drawn by a def's own helper, a single
  plain answer box for a fraction answer in some layouts. Fix those in the def: use the stacked helpers other defs use
  (frac_html / sf / mx and SFB stacked answer box in defs/_yb35.py, svg stacked-fraction helpers such as sfrac in
  defs/_yb34.py / _yb36.py, or write in words: "quarters"). Never change a fraction that is already stacked.
  Note: crawl hits "index.html: 1/4" are often only the hidden window.LESSON JSON (the "slide" data), not visible: check the
  rendered slide PNGs / slide HTML; only fix what actually shows with a slash.
- The renderer is LOCKED: content fixes only in your lesson def files. Never edit shared helpers defs/_*.py, render_*.py,
  lessons.py, svg.py, check_layout.py, audit.py, player/*. Record renderer/helper bugs under "Needs shared fix".
- Rendering ~50 s per lesson; 4 reviewers run at once on 4 CPUs. Use
  `bash lessons/_kit/handoff/team/qa/qa_lesson.sh ID $SCRATCH/qa` for the first look (run from the repo root
  /home/user/awsajacademymath). Run renders in the foreground with a long timeout (600000 ms). If a render crashes on
  index.json (JSON error), just re-run.
- Never git add/commit/push/checkout/stash/reset/restore. The lead commits.
- Be thorough but keep moving: every lesson in your file must be reviewed, fixed and logged; after your last fix every
  lesson must show audit "problems missing something: 0" and check_layout 0 FAIL.
- End the log with "## Needs shared fix" and the COUNTS line. Final answer: the COUNTS line, lessons still failing anything
  (with why), Needs shared fix items. Keep it short.

## Restart 27 Nov (supersedes the scratch dir above; adds the 26 Nov work)
- Scratch output dir: /tmp/claude-0/-home-user-awsajacademymath/e7757724-75de-5c31-8686-8b4fbafffe6e/scratchpad/qa
- No bNN_log.md entries were saved by the 25 Nov session, so review every lesson in your bNN.tsv fully.
- Also read lessons/_kit/handoff/team/QA3.md "Added 26 Nov" and do it for every lesson, exactly as described in
  lessons/_kit/handoff/team/qa/qw6/BRIEF.md section "26 Nov additions (every lesson, every problem)" (items 1 to 5;
  for G4, practice-level means operations practice that is not today's skill is at most G3 level, e.g. 3-digit + and -,
  times tables to 10 x 10, 2-digit x 1-digit, simple fractions; today's skill stays G4). Also read lessons/_kit/TOOLS_SPEC.md
  and lessons/HANDOFF.md "NEW REQUESTS from Tim" items 1, 2, 3, 9, 10.
- Log the additions per lesson (types support, practice-level, tools, added to the COUNTS line), as in qw6/BRIEF.md.
- After each lesson:  must still work; audit 0 missing; check_layout 0 FAIL.
