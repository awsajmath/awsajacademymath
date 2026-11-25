# qw4 reviewer brief (content QA wave 3, Grade 3)

Repo root: /home/user/awsajacademymath. Your lesson ids: lessons/_kit/handoff/team/qa/qw4/gN.ids (N in your task).
id -> def file -> site folder: lessons/_kit/handoff/team/qa/qw4/map.tsv.

READ FIRST: lessons/_kit/handoff/team/qa/QA_BRIEF.md (the full method, checks, rules and log format; follow it exactly),
lessons/_kit/handoff/team/QA2.md and QA3.md. Spec: lessons/_kit/handoff/team/BUILD2.md, lessons/README.md sections
"Lesson content rules", "Fixed math words", "Teacher notes and tools". CCSS test types: lessons/_kit/handoff/team/tests/gaps_by_lesson.md.

Per lesson:
1. `bash lessons/_kit/handoff/team/qa/qa_lesson.sh ID $SCRATCH/qa` (from the repo root; $SCRATCH = your own scratch dir,
   e.g. /tmp/claude-0/-home-user-awsajacademymath/659fb277-88bf-5373-8710-0fe4fe241461/scratchpad/gN). ~75 s.
   LOOK at pages.png and every slides_N.png (Read them). If something is too small to read, render that page bigger:
   `pdftoppm -r 110 -png -f P -l P lessons/<slug>/sheet.pdf $SCRATCH/x`.
2. `node lessons/_kit/handoff/team/qa/qw4/slashcheck.js lessons/<slug>` lists every slash fraction (and $, cents, NaN...)
   a viewer sees on the slides, the whole guide, teacher wording cards and sheet/extra html. Target: TOTAL 0.
3. Read the def file, recompute every answer, check everything in QA_BRIEF step 3.
4. Fix in the lesson's own def file only. Slash fractions (QA3): every a/b fraction shown to students or teachers becomes
   stacked in the def: use `frac_html(n, d)` / `frac_html(n, d, whole)` from render_html (many defs import it, or the
   helpers sf()/mx() in defs/_yb35.py do the same); a blank over a number ("___/6") becomes a stacked box fraction:
   `<span class="sfrac fbox"><span class="fn">{SBOX}</span><span class="fd">6</span></span>` (see defs/_yb20.py SFB, _yb23 FBOX).
   Never change a fraction that is already stacked. Time like 3:15, dates, ratios-in-words are not fractions.
   Re-run qa_lesson.sh + slashcheck until: audit "problems missing something: 0", check_layout 0 FAIL, slashcheck 0
   (or the only hits are not fractions; log why). Look again at changed pages.

Hard rules:
- Edit ONLY the def files of YOUR ids (listed in map.tsv). Never edit defs/_*.py helpers, render_*.py, lessons.py, svg.py,
  check_layout.py, player/*, audit.py. Never run git (no add/commit/checkout/stash/reset/restore); the lead commits.
- Other reviewers render at the same time; if a render crashes on index.json, just re-run.
- Do not rename titles, ids or slugs. Do not touch lessons outside your list.
- Log as you go: lessons/_kit/handoff/team/qa/qw4/gN_log.md in the QA_BRIEF format (## ID, - [type] where: finding -> fix),
  ending with "## Needs shared fix" and the COUNTS line.
- Work through all your ids. Final answer (short): COUNTS line, ids still failing anything and why, Needs shared fix items.
