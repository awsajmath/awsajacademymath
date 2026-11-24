# QA reviewer brief (qa1)

You are an independent reviewer with fresh eyes. Your lesson ids: lessons/_kit/handoff/team/qa/parts/gN.ids (N given in your task).
Lesson id -> def file -> shared helpers: lessons/_kit/handoff/team/qa/parts/def_map.tsv.

Read first (skim, they are the spec): lessons/_kit/handoff/team/BUILD2.md (all rules, esp. SPED/ELL, fractions stacked,
Qatari money, never overflow, multi-step work=True, fill the cell, test formats), lessons/HANDOFF.md section
"Tim's answers, 24 Nov evening", lessons/README.md sections "Lesson content rules", "PK4 lessons", "Fixed math words",
"Teacher notes and tools". CCSS test types per lesson: lessons/_kit/handoff/team/tests/gaps_by_lesson.md (grep your ids;
a lesson is listed by id in a "### <id>" heading; add the listed types if missing).

## For EACH lesson
1. `bash lessons/_kit/handoff/team/qa/qa_lesson.sh ID $SCRATCH/qa` (renders the site folder, runs audit + check_layout,
   makes PNG contact sheets: pages.png = sheet pages then Extra Practice pages; slides_N.png = slides). ~40 s.
2. LOOK at pages.png and every slides_N.png (Read the PNGs). Read the def file too (lessons/_kit/defs/<file>.py).
3. Check: every answer mathematically correct (recompute); wording matches the picture; counts in pictures match the
   numbers/answers; the stem is answerable from what is shown; picture does not give the answer away; SPED/ELL wording
   (short sentences, one command verb from Count/Circle/Write/Draw/Match/Color/Find/Show/Complete/Compare/Order/Explain, digits,
   one question per box); teacher notes complete (intro= first, point, ell, tier2, watch on every problem; steps + tell on
   You Do) and the Point/Say says WHY (conceptual), not only steps; no omissions (warm4 = 4 boxes, never today's skill,
   check, learn, I Do, We Do, You Do, exit, student_intro, Extra Practice); fractions never with a slash anywhere
   (text, slides, answers, notes) - stacked; Qatari money only (dh up to G2, never $ ¢ cents dollars); no overflow; pictures
   fill cells; multi-step has work=True; no em dashes; US spelling (color, center, meter...; but keep lesson TITLES exactly as
   they are, the site links by title); no pig words; Tiny is "they"; no repeats between I Do / We Do / You Do / exit.
4. FIX every error in the lesson's own def file (lessons/_kit/defs/<file>.py). Re-run qa_lesson.sh until audit says
   "problems missing something: 0" and check_layout shows 0 FAIL, and look again at the changed pages.
   check_layout FAILs (overflow, pages cap PK4 2 / K 4 / others 5, Extra max 2, box-shape...) are fixed in the def:
   shorter text, smaller picture size params, moving a ★★★ You Do to Extra Practice, etc.

## Rules
- Edit ONLY lesson def files listed for your ids. NEVER edit shared helpers (defs/_*.py), render_*.py, lessons.py, svg.py,
  check_layout.py, player/*. If a helper or renderer bug causes an error, override in the lesson def if you can; otherwise
  record it under "Needs shared fix" in your log with the exact file/function and the proposed change.
- Other reviewers run renders at the same time. lessons/index.json is shared: if a render crashes on index.json (JSON error),
  just re-run. Never git add/commit/push/checkout/stash/reset; the lead commits.
- Don't rename lesson titles or ids or slugs.
- Log: write lessons/_kit/handoff/team/qa/parts/gN_log.md as you go (append per lesson), format:
  ```
  ## ID
  - [type] where: finding -> fix   (or "-> not fixed: reason")
  ```
  types (use exactly): math, picture-mismatch, count-mismatch, unanswerable, wording-sped-ell, teacher-notes, omission,
  fraction-slash, money, layout-overflow, layout-fill, layout-pages, work-area, ccss-test-type, spelling-style, repeat, other.
  A lesson with no findings: "## ID\n- clean". End the log with "## Needs shared fix" (or "none") and a counts line:
  `COUNTS reviewed=<n> found=<n> fixed=<n> by type: math=..,...`
- Final answer to the lead: the COUNTS line, the list of lessons still failing anything (with why), and the Needs shared fix items.
  Keep it short.
