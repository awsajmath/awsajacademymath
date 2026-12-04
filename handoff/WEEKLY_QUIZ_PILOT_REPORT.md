# Weekly quiz pilot: Counting and Place Value (both pathways)

Branch `weekly-quiz-pilot`. Spec: `handoff/SPED_ELL_DECISIONS.md`, "Weekly assessment quizzes". Nothing existing was edited: no change to existing assessments, `assess.js`, `index.html`, `lessons/tests/index.json` or `forms-manifest.json`.

## What was made
- **228 weekly quizzes, 1,512 questions, 0 gate FAIL.**
  - Grade level: 16 units, each in Standard, Priority and Essential pacing, one quiz per calendar week. That is 162 quizzes in 16 folders.
  - Intervention: the PK to G5 rungs, 66 quizzes in 7 folders.
- **Each quiz has:**
  - the paper (`<pacing>-wNN.pdf/.html`);
  - the key (`-key.pdf/.html`): red answers, a table (answers, accepted forms, CCSS, source lesson, read-aloud line), a **teacher page** and a class record;
  - in `items.json` (Google Forms format, like the unit assessments): `read_aloud`, `section` ("week" or "review"), `review_of`, `paper` (prompt, picture, work and answer HTML for the player), `teacher` wording, and `image` (the paper cut-out).
- **Folders:** `lessons/tests/quiz-cpv-<unit slug>/` (for example `quiz-cpv-g2-place-value`) and `lessons/tests/quiz-cpv-rung-<grade>/`.
  - A review page and list: `lessons/tests/quiz-cpv-list/index.html` and `index.json`.
- **Renderer:** `lessons/_kit/render_weekly_quiz.py`. It reuses `render_unit_test.py`, `tests/lesson_items.py`, the layout checker and `paper_cutouts.py`.
- **Size:** about 2,450 new files, 148 MB. The checkout had 15,863 files; deploy stops at 19,000.

## How the weeks are chosen
- **Grade level:**
  - Weeks come from the pacing calendar (`index.html` PACING). A lesson belongs to the strand when its owner unit (`intervention_units.json` lesson_unit) is a Counting and Place Value unit.
  - The week it is first taught in a pacing is its quiz week. Each pacing gets its own quizzes, from what that pacing teaches that week (Tim, 4 Dec).
- **Rungs:** there is no rung calendar. I used the rung's core steps in ladder order, 2 new lessons a week (the rung assessment's pace). **Tim to confirm.**
- **Questions:**
  - PK4 quizzes have 6 questions; K to G5 have 7.
  - Review: 2 questions, or 3 when the week has fewer than 3 lessons.
  - Review uses lessons the same pacing taught about 1, 2 and 4 weeks before. A rung's first week reviews the end of the rung below.
- **Thin weeks:** 2 weeks had too few problems to make a quiz of their own, so each joined the week before. They are K Place Value within 50 Essential W21 and rung K week 15.

## Reused vs new questions (1,512)
- 1,031 questions are on this week's lessons and 481 are review.
- Every question is a real lesson problem (You Do or exit ticket), drawn with the lesson's own picture helper. Every answer was checked by the gate: number sentences keep their truth, there is an answer, and the CCSS codes are valid.
- **Source of the questions:**
  - 1,170 use a lesson problem that no assessment uses (new to assessments);
  - 282 use the same lesson problem as a unit or rung assessment question: 192 of these with new numbers, 90 as the lesson has it;
  - 60 are identical to an existing assessment question (the lesson had nothing else left).
- **Known issue, for Tim:** only 293 questions have new numbers. 1,219 are the lesson's own problem exactly as printed.
  - The number changer cannot change numbers that are drawn in pictures. The unit assessments already used up the few problems that it can change.
  - So students have seen most quiz problems in the lesson. Fixing this needs the Regenerate work: new-number generators per picture type.
- **No hand-written questions:** every lesson had a usable problem.

## Design rules applied (`handoff/DESIGN_RULES.md`)
- **Joined digit boxes (Option 2)** on papers and keys:
  - a 2.5 px border with dashed gray dividers and commas on the dividers;
  - digit spaces at the grade size, shrinking only to stay on the line;
  - keys show the digits in red.
- **Circle-in-place choices:** large, side by side, no box.
- **Wording:** "Weekly quiz", "assessment", "instructional assistant"; the scan finds no "test", no "TA" and no em dash.
- **Not done:**
  - the choice list style (Option 5) for worked-out answers;
  - "focus picture largest". This needs the shared renderer (`render_sheet2`).

## Teacher wording (the key's teacher page)
- The page uses the lessons' guide format: short headed sections, with lines to say in quotes. The sections are:
  - **Before**;
  - **Teacher words (launch)**;
  - **Reading aloud**;
  - **Point, say or write**;
  - **Record scores**;
  - **If stuck**;
  - **What to do next**: for each lesson, which questions, what to do if a few students miss them, and what to do if most of the class misses them.
- The same words are in `items.json` (`teacher`) for the player.
- **Not done:** the player options (Additional supports, ELL access, Tier 2-3, Concrete/visual, No-writing, Show steps, Show answer). Each question keeps `source_lesson` (url and problem), so the player can reuse that problem's existing guide panels.

## Screenshots (`handoff/weekly-quiz-pilot/`)
1. G2 Place Value, Standard, W01 (the Week 1 sample): `1-g2-standard-w01-paper-*.png`, `1-g2-standard-w01-key-*.png` (key page 4 is the teacher page). It is the first week of the strand in G2, so it has no review.
2. PK4 Numbers 1, 2 & 3, Essential, W05: `2-pk-essential-w05-*.png`. It has 4 questions on this week and 2 review.
3. Kindergarten rung, Week 3: `3-rung-k-week3-*.png`.

## Show them in the assessment strip later ("Weekly quiz", teal)
1. `assess.js`:
   - load `lessons/tests/quiz-cpv-list/index.json`, or copy its `quizzes` into `lessons/tests/index.json` as `weekly_quizzes`;
   - add `weeklyQuiz(T, {unit or rung, version, week})`, returning that quiz's paper and key;
   - add a step `{kind: 'quiz', when: 'Last day of W05', what: 'Weekly quiz', html: btn('Weekly quiz', paper) + keys([['Key', key]])}`.
2. `assess.css`: `.as-step.as-quiz { border-left-color: var(--as-t); background: var(--as-t-bg); }` (teal, like unit and rung).
3. Grade level (`index.html`, the pacing timeline where weeks are built):
   - after each week's last lesson row, push a quiz card for `version === pace && week === W.wk` and `unit === r.id`;
   - each pacing tab shows only its own quiz.
4. Rungs (`pathway.js`): list the rung's weeks (2 lessons each), with a quiz card after each week.
5. Checklist: add "Weekly quiz WNN" items, kind `quiz`.
6. Run `menus_test` (182 passed).

## Add them to `forms-manifest.json` later
1. Add one Form per quiz folder and pacing:
   - `type: "quiz"`, `items_json`, `path: "versions.<pacing>.forms.<wNN>.items"`;
   - one section per week: `sections: ["w04", "w05", ...]`;
   - `paper`: the first week's PDF.
2. Or add one Form per quiz, to graph each week. Tim to choose.
3. Update `counts`. Keep `section` and `review_of` so the record can score this week and review apart.

## Questions for Tim
1. Rung pace: 2 lessons a week, core steps only?
2. The first week of a grade's strand has no review. Should it review last year's strand instead?
3. Most questions are the lesson's own problems. Is that OK for now, or wait for Regenerate?
4. One Form per quiz, or one per unit and pacing with weeks as sections?
