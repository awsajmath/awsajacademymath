# slide-fit-3: STATUS (job 1d, Slide fit part 3, 5 Dec)

Branch `slide-fit-3`, cut from origin/main 6e5fdaab3 (main has not moved since, so the branch is the merge with the
latest main). Head: the commit that adds this file (`git log -1 origin/slide-fit-3`). Every change is in the player, so
there is no re-render: `lessons/player/player.js`, `player.css`, `probsteps.js` (button placement only, no Steps
content), `guide3.js`, `guide3.css`. New: `lessons/_kit/handoff/team/tests/slide_fit3_audit.js` (the audit) and
`slide_fit3_test.js` (the test). lessons/tests and the papers are untouched.

## How it was measured
`slide_fit3_audit.js` opens each lesson in the player with the "I can" line on (`?stems=auto`), shows every slide and
measures what is drawn (ink boxes, not element boxes). It runs at 1366 x 768 and 1920 x 1080.
- **Picture rule**: the picture fills at least 85% of the fill area's height (beside the words) or 85% of its width (under
  the words). This is checked for one-problem slides and for each box of the warm-up, check and exit grids.
- **Overlap**: two parts (title bar, "I can" line, badge, star, prompt, picture, answer box, Steps / Regenerate button)
  that cross by more than 3 px. Text lines are trimmed 12% top and bottom, so line spacing does not count.
- **Past slide / past box**: a part outside the slide, or outside its own box.
- **Button outside**: a Steps / Regenerate button that is not inside its own problem box. On a slide, that means below
  the title bar and "I can" line. Otherwise it means inside its grid cell or list row.

Before = origin/main and after = this branch, on the same sample (every 4th lesson: 234 lessons, both sizes, 468 runs,
5,726 one-problem slides and 2,260 grid boxes). Run it with:
`node lessons/_kit/handoff/team/tests/slide_fit3_audit.js PORT out.jsonl --every=4`.

## Counts, before -> after

| Check | Before | After |
|---|---|---|
| Steps / Regenerate button outside its problem box | 4,544 | **0** |
| Overlaps | 53 | **0** |
| Past the slide | 30 | **0** |
| Past its box | 0 | 0 |
| Picture rule, one-problem slides: pass | 3,162 of 5,726 (55%) | **4,050 of 5,726 (71%)** |
| Picture rule, grid boxes: pass | 1,566 of 2,260 (69%) | **1,666 of 2,260 (74%)** |

By grade (hits, before -> after):

| Check | PK4 | K | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|---|---|
| button outside | 526 -> 0 | 668 -> 0 | 718 -> 0 | 896 -> 0 | 684 -> 0 | 548 -> 0 | 504 -> 0 |
| overlap | 2 -> 0 | 1 -> 0 | 1 -> 0 | 6 -> 0 | 6 -> 0 | 24 -> 0 | 13 -> 0 |
| past slide | 0 -> 0 | 0 -> 0 | 2 -> 0 | 4 -> 0 | 2 -> 0 | 20 -> 0 | 2 -> 0 |
| picture rule miss, slides | 252 -> 22 | 372 -> 274 | 370 -> 254 | 382 -> 258 | 470 -> 346 | 416 -> 292 | 302 -> 230 |
| picture rule miss, boxes | 147 -> 130 | 123 -> 105 | 106 -> 92 | 96 -> 86 | 94 -> 66 | 61 -> 57 | 67 -> 58 |

By section (picture rule misses, before -> after): I Do 488 -> 332, We Do 642 -> 408, You Do 1,208 -> 712, Learn
226 -> 224, Warm-up boxes 267 -> 200, Exit boxes 156 -> 115, Check boxes 271 -> 279.

## What was fixed, by cause (biggest first)

1. **Steps button over the "I can" line (4,544).** On every I Do / We Do / You Do slide, the Steps button sat at the
   title bar's bottom, on top of the "I can" line. `probsteps.js` now places it under the "I can" line (`slideTop`, the
   same rule the Regenerate buttons already used). The buttons in grid cells and list rows were already inside their
   box, and the audit now checks that too. Sheets and papers: their buttons were already in the problem box (the PDF
   view's side column is kept, as agreed). The paper player has no per-problem Steps / Regenerate buttons, and its
   Easier / Same / Harder is the paper's level for the whole page.
2. **Picture rule on one-problem slides (2,564 -> 1,676 misses).** `player.js fillPicture` (used by `fillOne` and the grid
   boxes) now tries each layout and keeps the one that passes the rule with the biggest picture. The layouts are: the
   picture under the words, the words smaller (down to 1.2x and 1x), and the picture beside the words at 60 to 80% of
   the width. Before, it chose by a fixed aspect cut. Beside the words, the words may now wrap so the picture can be
   taller. Pictures that are SVG drawings may now scale up to 6x (photos stay capped).
3. **Overlaps and past the slide (83 -> 0).**
   - Exit and check boxes: the badge sat 3 to 4 px into the first line of words. The box's fill area now starts under
     the badge and the topic tag (`fillCell`).
   - You Do answer lists (38 overlaps, 30 past slide), three causes:
     - Number-line drawings scaled with the row width and ran into the next row. `fillList` now shrinks up to 24 times,
       then caps a row's drawing height.
     - In a row with a drawing, the rendered `.q` is a flex column, so "Find 1/2 + 1/4" became one stacked line per
       text run and per fraction. `yqWrap` keeps those words in one line box.
     - A no-wrap True / False answer line wider than the slide now wraps.
   - **Count the candies** (G3 represent numbers to 1,000, I Do 1): the overlap Tim saw did not reproduce on current
     main with any screen size or player setting. The prompt and the "I can" line are apart there. The one real overlap
     on that slide was the Steps button on the "I can" line (fixed in 1). Its picture goes from 0.68 to 0.77 of the
     height (see what is left).
4. **Warm-up: a picture problem takes the full row.** `fillRows` (warm-up 4-box grid and its answer slide): when a box's
   picture is wide (more than 1.5 : 1) and misses the rule, that box takes the whole row. A lone box next to it also
   takes the whole row. This is kept only if every such picture grows by at least 25%; otherwise the grid stays 2 x 2.
5. **PK4 to G2 Concrete/visual card.** In the guide it now shows only its Concrete and Visual lines. A "Full card" button
   shows the rest (tools, teacher words), and "Show less" hides them again. G3 to G5 are unchanged.

## What is left, with reasons
- **Learn slides (224 misses):** the Learn block holds the key words box and the picture as one block, so the picture
  cannot be sized on its own. That needs a change in the lesson renderer (`render_html.py`). It is not done here,
  because this job is player-only and a renderer change needs a full re-render.
- **Mid-shape pictures with long words (most of the I Do / We Do / You Do misses):** for a picture about 1.2 to 1.8 times
  as wide as it is tall, with two or more lines of words, neither layout reaches 85% while the words stay readable
  (0.75x of their size or more). The player keeps the bigger picture. Example: Count the candies, 0.68 -> 0.77 of the
  height. The slide_fit3 test holds it at 0.76 or more.
- **Check boxes (271 -> 279):** the fill area now starts under the badge (fix 3), which leaves a little less height for
  the picture. A few check pictures that were just over 0.85 drop just under it. In return, nothing in those boxes
  overlaps.
- **Papers, square or tall figures beside the words (pp-side):** not changed. G1 to G5 homework and warm-up papers
  already put a drawing beside its answer (`pbside`). Trying pp-side on the rest made one-page homework (for example
  G1 add to the next 10) go to two pages. Left for Tim to decide (below).
- **You Do answer lists:** they no longer overlap or run off the slide, but a list of tall drawings is small (zoom down to
  0.35), because all rows share one slide.

## Screenshots (before = origin/main, after = this branch; 1366 x 768 unless marked; deviceScaleFactor 2)
- `a1-count-the-candies-g3-represent-numbers-to-1000-slide7-{before,after}.png`, `a2-...-slide7-1920-{before,after}.png`:
  the Steps button moves off the "I can" line, and the picture is bigger.
- Picture rule, one per grade band:
  - `b1-picture-rule-k-build-and-draw-shapes-slide9` (PK4 to K): 0.69 -> 0.81
  - `b2-picture-rule-g2-add-and-subtract-10s-slide7` (G1 to G2): 0.74 -> 0.87, passes
  - `b3-picture-rule-g4-extend-growing-shape-patterns-slide7` (G3 to G5): 0.81 -> 0.85, passes
- `c1-buttons-in-the-problem-g3-represent-numbers-to-10000-slide7`: Steps and Regenerate inside the problem, under the
  "I can" line.
- `c2-buttons-box-badge-g3-represent-numbers-to-10000-check-slide5`: grid boxes, the buttons inside each box, and the
  words clear of the badge.
- `d1-warmup-full-row-g1-add-two-2-digit-numbers-across-a-10-slide2`: the shapes problem takes the full row.
- `e1-pk4-concrete-visual-card-pk-compare-amounts-slide2`: the card shows Concrete and Visual only, with a Full card
  button.
- `f1-you-do-list-g2-related-calculations-slide18`: number-line rows no longer run into each other.
- `f2-you-do-list-fractions-g5-add-and-subtract-simple-fractions-slide18`: fractions on one line, no overlap.
- `f3-you-do-list-long-row-g4-follow-a-given-rule-to-extend-a-number-pattern-slide22`: the True / False row wraps.

## Tests (branch merged with the latest origin/main, 9dc3c56b6)
Full suite on the merge with 9b40cac57. main then moved to 9dc3c56b6 (only home.js and intervention files), so home,
menus, guide3, the escape scan and the publish check were run again on that merge.

| Test | Result |
|---|---|
| menus | 110 passed, 0 failed |
| lessonlist | 3,057 passed, 0 failed |
| paper_player | 134 passed, 0 failed |
| papers_land | 8,156 passed, 0 failed |
| home | 167 passed, 0 failed |
| guide_tabs | 660 passed, 0 failed |
| probsteps | 228 passed, 0 failed |
| fullscreen_link | 77 passed, 0 failed |
| station_timer | 87 passed, 0 failed |
| regen_buttons | 110 passed, 0 failed |
| slide_fit3 (new) | 113 passed, 0 failed |
| check_guide3.py | 935 lessons, 21,352 slides: 0 failures |
| escape_scan_test.py | 4,229 pages, 0 failed |
| publish.py --check | OK (16,197 files, 0.879 of 1 GB) |

## Questions for Tim
1. The picture rule against readable words: for mid-shape pictures with two or more lines of words, 85% needs words
   under 0.75x. Keep 0.75x as the floor (as now), or let the words go smaller?
2. Papers: should square or tall figures go beside the words on PK4 / K papers too, even when that makes a one-page
   homework two pages? G1 to G5 already do this (`pbside`).
3. Learn slides: OK to change the renderer so the Learn picture is its own block (needs a re-render of every lesson)?
4. Count the candies: the overlap did not show on current main. If it still shows for you, which screen size and
   settings (classic or A+ bar, guide open or closed, browser zoom)?
