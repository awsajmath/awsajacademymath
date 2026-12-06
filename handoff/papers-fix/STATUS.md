# papers-fix: fraction answer boxes, packing, warm-up answers (part 1); one corner button per problem (part 2)

Branch `papers-fix`, cut from origin/main and merged with the latest origin/main before the tests.
Part 2 (one corner button per problem) is below part 1.

## What changed (fixed at the generators)

1. **A missing fraction in a number sentence is a fraction slot in place.** `lessons/_kit/warmup/slots.py` (new) turns
   the picture's answer box into a fraction slot (numerator box, bar, denominator box, one dashed space per digit), lined
   up with the other fractions' bars. `render.py` marks such items `inline_answer` and drops the separate answer box;
   a work item with an empty sentence and a fraction answer becomes a fraction answer box. `render_html.exit_paper`
   (`mark_inline`) does the same for exit tickets whose picture already has the boxes students write in.
2. **Fraction answer boxes are vertical everywhere** (paper, slides view, PDF view, the picture pop-up): top box, bar,
   bottom box (`paper.js` card, `paper.css` / print CSS `.pp-fbox`). A quick fact's fraction boxes are a little smaller
   so the facts row stays low.
3. **The key writes the answer in the slot** (red digits in the numerator and denominator boxes); no second box.
4. **Packing** (`paper.js` fitPrint): quick facts fill their rows (the last fact of a row takes the rest of it: no empty
   cell beside a short fact); a picture that holds its answer boxes is at least tall enough for 7 mm boxes (at most
   32 mm for it; the key 6 mm), and goes back to its own smallest size only as the last step before a second page.
5. **Warm-up answers one problem at a time.** The lesson's Warm-up slide: Show answer reads "Answer 1 of 4" and shows
   that problem's answer in its own box, then the next (`lessons/player/warmans.js`). Warm-up papers (slides view):
   each question's slide has its own Show answer (also in the student view), right after that problem.
6. 140 warm-up / homework papers re-rendered and landed (item by item merge kept the 15 papers changed after their
   render as they were).

## Counts (all 4,452 papers: warm-up, homework, exit; core and support)

| Check | Before (main) | After |
|---|---|---|
| Fraction answer: inline box in the picture AND a separate answer box | 369 | **0** |
| Fraction answer drawn as a single box | 105 | **0** |
| Paper over one page | 19 | **18** |
| Short row (an empty grid cell beside a short item) | 2,045 | **0** |
| Blank area over 15% of the page body | 1,132 | 821 |

Audits: `python3 lessons/_kit/warmup/audit_answers.py` (39,439 items) and
`node lessons/_kit/warmup/pack_audit.js PORT LIST [out.json]` (the real print layout).

### Left, with reasons

- **18 papers still on two pages**, all of them two pages before too (none new): every one is already at its
  smallest (drawings at their minimum size, text at 85%, never under 11 pt) and still 0 to 24 mm over. The items
  would have to change (not done without Tim):
  g1-quarter-past-and-quarter-to/homework-support, g1-temperature/homework-core,
  g2-collect-and-represent-data/homework-support, g2-measure-in-centimetres-and-millimetres/homework-core (a tall ruler),
  g2-record-the-measurement-data-in-a-table/homework-core, g4-add-tenths-and-hundredths-rename-tenths-as-hundredths/homework-support (24 mm),
  g4-add-whole-numbers-with-more-than-four-digits/homework-core, g4-draw-lines-and-angles-accurately/homework-support,
  g4-measure-angles-up-to-180/homework-core and homework-support (protractors), k-count-objects-from-a-larger-group/homework-core,
  k-count-objects/homework-core, k-part-whole-model/homework-core and homework-support, pk-copy-and-continue-simple-patterns/homework-core,
  pk-create-own-maps-from-familiar-places/homework-core, pk-explore-height/homework-core, pk-give-instructions-to-build/homework-core
  (PK and K: 20 mm boxes and big pictures).
- **821 papers with more than 15% blank**: 685 are exit tickets (3 or 4 questions on a page with the answer strip:
  the blank is below the last card by design); the rest are short warm-ups and homework whose drawings are already at
  full size (they do not grow past it). No empty cells remain.

## Screenshots (deviceScaleFactor 2, `shots/`)

- `before-` / `after-g3-homework-page.png`: G3 Understand the whole, Core homework: item 9 now has the fraction slot in
  the sum (no separate box), item 10's boxes are vertical, facts rows filled, one page.
- `before-` / `after-g3-warmup-page.png`: the warm-up paper.
- `before-` / `after-g3-homework-pdf-view.png`: the paper player's PDF view.
- `before-` / `after-g3-homework-slide-q9.png`, `-q10.png`: the slides view (slot in the picture; vertical boxes).
- `before-` / `after-g3-warmup-slide-answer.png`: a warm-up paper question with Show answer.
- `before-` / `after-g3-lesson-warmup-answer1.png`: the lesson's Warm-up slide after one press of Show answer (only
  problem 1's answer).

## Tests (part 1, on the merge with origin/main)

| Test | Result |
|---|---|
| menus | 110 passed, 0 failed |
| lessonlist | 3,057 passed, 0 failed |
| paper_player | 153 passed, 0 failed |
| papers_land | 8,156 passed, 0 failed |
| home | 167 passed, 0 failed |
| guide_tabs | 660 passed, 0 failed |
| probsteps | 242 passed, 0 failed |
| fullscreen_link | 77 passed, 0 failed |
| station_timer | 87 passed, 0 failed |
| regen_buttons | 110 passed, 0 failed |
| intervention_look | 88 passed, 0 failed |
| check_guide3.py | 935 lessons, 21,352 slides, 0 failures |
| escape_scan_test.py | 4,229 pages, 0 failed |
| publish.py --check | passed |

`paper_player_test.js` now also checks the G3 homework item 9 slot (no separate box, stacked,
bar lined up, boxes 7 mm or more, the key writes 3 over 8), item 10 vertical, one page (paper and key), facts rows with
no holes, and the warm-up paper's per-question Show answer.

# Part 2: one corner button per problem

Every problem now has ONE small square corner button ("Options", at least 44 px on screen at any zoom). A touch opens a
row of small square icon buttons: Steps, Answer (warm-ups), Easier, Same, Harder, Practice, Feedback, only the ones the
problem has. A tap outside it (or Esc) closes it. Never printed; More > Problem buttons still hides or shows them.

## What changed

1. **One shared component**, `lessons/player/probmenu.js` and `probmenu.css` (`window.AwsajProbMenu`). All the
   placement code is in it: a one-problem slide (under the title bar, at the right; the problem keeps clear of it), a
   box on a Warm-up, Check or Exit slide (the box's top-right corner), a You Do list row (its right end), the PDF view
   (the problem's top-right corner on its page, or beside the page at the problem's top, named "Q 9", where the corner
   would touch the problem). The open row picks the first side that fits inside the slide or page (left, down, up,
   right).
2. **Used everywhere:** lesson slides (Warm-up, Check, I Do, We Do, You Do, Exit, Extra Practice), the lesson's PDF
   view (sheet) and its Checks, papers (warm-up, homework, exit) in their slides view and their PDF view.
   `regenbtns.js` (Easier, Same, Harder, Practice), `probsteps.js` (Steps), `warmans.js` (Answer on a warm-up box) and
   the player (Feedback) put their items in it; the old button clusters, the separate Steps buttons and the sheet's
   feedback marks are gone.
3. **Papers get the same buttons as lessons.** `paper.js` gives each paper question its own steps and answer (keys and
   warm-up, homework and exit papers only, so an assessment's student view shows no answers).
   `lessons/player/build_paper_matches.py` sorts every paper question with the Regenerate engine's coverage scripts:
   16,286 of 39,439 questions in 3,978 papers get Easier / Same / Harder / Practice (`lessons/player/paper_matches/`,
   one small file per lesson, 1.6 MB; the engine made all of them, 0 left out for errors). The rest have Steps and
   Feedback only (no engine type, or a choice or drawing question).
4. **Tests click through the corner button:** `regen_buttons_test.js` (also: one button per problem, opens, a tap
   outside closes it), `probsteps_test.js`, `probsteps2_test.js`, `slide_fit3_audit.js` and `paper_player_test.js`
   (paper slides and the PDF view: one button per question, Steps plays question 9's own steps, Same shows a new
   version over the sheet).

## Screenshots (deviceScaleFactor 2, `shots/p2-*`)

- `p2-before-` / `p2-after-lesson-slide-closed.png`, `p2-after-lesson-slide-open.png`: a lesson slide (G3 Understand
  the whole, I Do 1): the old cluster, then the corner button closed and open.
- `p2-before-` / `p2-after-paper-slide-closed.png`, `p2-after-paper-slide-open.png`: the homework paper's question 9
  in the slides view (before: papers had no problem buttons).
- `p2-before-` / `p2-after-paper-pdf-closed.png`, `p2-after-paper-pdf-closed-q9.png`, `p2-after-paper-pdf-open.png`:
  the paper's PDF view (a corner button on every question).
- `p2-after-paper-steps-run.png`: Steps from question 9's corner button (step 2 of 3).
- `p2-after-paper-regenerate-same.png`: Same from question 9's corner button.

## Tests (part 1 and part 2, on the merge with origin/main 626bb1bc9)

| Test | Result |
|---|---|
| menus | 110 passed, 0 failed |
| lessonlist | 3,057 passed, 0 failed |
| paper_player | 161 passed, 0 failed |
| papers_land | 8,156 passed, 0 failed |
| home | 167 passed, 0 failed |
| guide_tabs | 693 passed, 0 failed |
| probsteps | 242 passed, 0 failed |
| fullscreen_link | 77 passed, 0 failed |
| station_timer | 87 passed, 0 failed |
| regen_buttons | 122 passed, 0 failed |
| intervention_look | 88 passed, 0 failed |
| probsteps2 | 74 passed, 0 failed |
| probsteps3 | 64 passed, 0 failed |
| slide_fit3 | 113 passed, 0 failed |
| check_guide3.py | 935 lessons, 21,352 slides, 0 failures |
| escape_scan_test.py | 4,229 pages, 0 failed |
| publish.py --check | passed |

## Open questions for Tim

- In the PDF view, a corner button that would touch the problem's words, picture or answer boxes sits beside the page
  at the problem's top, labelled "Q 9". Is that clear enough, or should it always sit on the page?
- Papers: 23,153 questions have Steps and Feedback only (no engine type for 18,156; 4,997 are choice or drawing
  questions). Should Easier / Same / Harder reach more of them (new engine types)?
- The 18 papers still on two pages need item changes (list above).

# Part 3: the 18 two-page papers (branch papers-fix-3, from batch-6dec)

Tim (6 Dec): move the last question or questions to an optional "Page 2: extra", so the main paper is ONE page. The
extra page is clearly labelled optional and has its own key; the main paper and key say nothing is missing.

## What changed

1. **Paper JSON:** the moved questions sit in sections marked `"extra": true` at the end, under their own section
   title (for example "Before"). Their numbers carry on (13, 14), so nothing on the main paper is skipped.
2. **Print view and PDF view** (`paper.js`):
   - The main paper scores only its own questions ("Score / 11").
   - Its answer strip lists only those questions, and its footer reads "Page 1 of 1".
   - The extra page has its own header: Name, Class, Date and "Score / 3", the title "Page 2: extra (optional)",
     and the line "Do this page if you have time".
   - It also has its own answer strip and the footer "Page 2: extra (optional)".
   - The key view prints the same two pages, each marked ANSWER KEY, with the answers in red.
3. **Slides view:**
   - The title slide reads "11 questions · about 15 minutes · extra page (optional): 3 more".
   - The main questions count "n of 11"; the extra questions read "Homework · extra page (optional) · 1 of 3".
   - The guide's Introduce line names the extra page.
4. **Kept on a re-render:**
   - `lessons/_kit/warmup/render.py` has `extra_page()`, and `lessons/_kit/warmup/extra_page.json` lists how many
     questions each paper moves.
   - `pack_audit.js` reports the extra page apart: its `pages` and `blank` count the main paper only.
5. **The key's quick facts:** these are now measured without their red digits. Before, a fact with a 5-digit box
   was a quick fact on the paper but not in the key, so the key went to two Facts columns and ran longer. This fix
   applies to every key.

## Questions moved (the fewest that make both the paper and the key one page)

| Moved | Papers |
|---|---|
| 1 | k-part-whole-model homework-core |
| 2 | g1-quarter-past-and-quarter-to homework-support, g2-collect-and-represent-data homework-support, g2-record-the-measurement-data-in-a-table homework-core, g4-add-tenths-and-hundredths-rename-tenths-as-hundredths homework-support, g4-draw-lines-and-angles-accurately homework-support, g4-measure-angles-up-to-180 homework-support, k-count-objects-from-a-larger-group homework-core, k-count-objects homework-core, k-part-whole-model homework-support, pk-copy-and-continue-simple-patterns homework-core, pk-create-own-maps-from-familiar-places homework-core, pk-explore-height homework-core, pk-give-instructions-to-build homework-core |
| 3 | g1-temperature homework-core, g2-measure-in-centimetres-and-millimetres homework-core, g4-add-whole-numbers-with-more-than-four-digits homework-core, g4-measure-angles-up-to-180 homework-core |

## Screenshots (deviceScaleFactor 2, `shots/p3-*`)

- `p3-before-` and `p3-after-g4-measure-angles-homework-core.png`, plus their `-key.png`: G4 Measure angles, Core
  homework.
  - Before: 13 questions on page 1, and only question 14 on page 2.
  - After: 11 questions on one page, then Page 2: extra (optional) with questions 12 to 14.
- `p3-before-` and `p3-after-k-part-whole-model-homework-core.png`, plus their `-key.png`: K Part-whole model, Core
  homework.
  - After: 8 questions on one page, then question 9 on the extra page.

## Open questions for Tim

- In 10 of the 18 papers, the student paper alone would fit one page with fewer questions moved than the key needs
  (G4 Measure angles Core: 1 for the paper, 3 for the key). The key is taller because each card has a red
  "Answer: ..." line. Both move the same questions, so the student paper moves 1 or 2 more than it needs. Should the key drop its "Answer:" lines where the answer is already written in red in the
  boxes? That would let fewer questions move.
