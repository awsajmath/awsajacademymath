# papers-fix: fraction answer boxes, packing, warm-up answers (part 1)

Branch `papers-fix`, cut from origin/main and merged with the latest origin/main before the tests.
Part 2 (one corner button per problem: Steps, Easier, Same, Harder, Practice, Feedback) follows in the next batch.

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

## Tests (on the merge with origin/main)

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
