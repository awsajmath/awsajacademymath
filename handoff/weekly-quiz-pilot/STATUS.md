# Weekly quiz pilot: status (handoff)

Full report: `handoff/WEEKLY_QUIZ_PILOT_REPORT.md`.

## Done
- 228 Counting and Place Value weekly quizzes, 1,512 questions:
  - grade level, per pacing (Standard, Priority, Essential): 16 units;
  - Intervention: 7 rungs.
- Each quiz has a paper, a key with a teacher page, `items.json` with read-aloud, structured paper parts and teacher wording, and the paper cut-outs (1,512 cut, 0 problems).
- Gate: 0 FAIL. Wording scan: clean.
- Joined digit boxes and circle-in-place choices are applied.
- Screenshots of 3 samples are in this folder.

## How to run
1. Serve the repo: `python3 -m http.server 8983` from the repo root.
2. Run these from `lessons/_kit`:
   - `python3 render_weekly_quiz.py --plan`: the week plan, about 20 s.
   - `python3 render_weekly_quiz.py --check-only`: questions and gate, about 80 s.
   - `python3 render_weekly_quiz.py --only quiz-cpv-g2-place-value ...`: render folders, about 3 to 5 s per quiz plus 80 s setup.
     - All 228 take about 40 min. Run them in 2 batches: one background job is stopped at 30 min.
   - `python3 render_weekly_quiz.py --structured`: after any render, adds `paper` and `teacher` to `items.json`.
   - `python3 render_weekly_quiz.py --page`: `quiz-cpv-list/`.
3. Cut-outs: `python3 lessons/_kit/paper_cutouts.py 8983 quiz-cpv-...`. Always name the folders; with no names it re-cuts every assessment.

## Left (in order)
1. Wire the "Weekly quiz" teal step into `assess.js`, `index.html` and `pathway.js`. The steps are in the report.
2. Add the quizzes to `forms-manifest.json`. The steps are in the report.
3. Match `handoff/assessment-player/PAPER_ITEM_FORMAT.md` (branch assessment-player) once it is pushed; the per-question `paper` and `teacher` fields are ready.
4. Player options (supports, ELL, Tier 2-3, No-writing, Show steps), reusing the source lesson problem's guide panels.
5. Design rules still open: the Option 5 choice list for worked-out answers, and "focus picture centered and largest". Both need `render_sheet2`.
6. The other 6 strands, after Tim approves.

## Known issues
- **Numbers:** 1,219 of 1,512 questions are the lesson's own problem as printed. Numbers drawn in pictures cannot be changed yet; this needs Regenerate.
- **Repeats:** 60 questions are the same as an existing unit or rung assessment question.
- **No review in a strand's first week:** the first week of each grade's strand, and PK rung week 1, have no review.
- **Late weeks:** a few weeks are far from the unit (K W18 and W19 "Understand 10 to 20", G1 Priority W38, G2 W13, G4 Essential W32), because that is where the calendar puts those lessons.
- **Hand picture:** the PK hand picture in "Count the fingers" is the known unclear hand (README to-do 3).
- **Answer notes:** the key's "Answer:" note sometimes overlaps the corner of a box.
- **Layout report lost:** for the first 144 quizzes, the run was stopped at the 30-minute limit after its PDFs were written. Their gate passed (0 FAIL); the earlier G2 and G5 runs had 0 layout FAIL. Re-run `--only` to get their layout report.
- **Commit by mistake:** commit b40ee602 on branch audit-reports-4dec came from an earlier weekly quiz helper. It is not part of this branch.

## Questions for Tim
See the end of the report: rung pace, review in a strand's first week, lesson problems as printed, and Form grouping.
