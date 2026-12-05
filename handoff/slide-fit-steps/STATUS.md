# slide-fit-steps: STATUS (job 1b, 5 Dec)

Branch `slide-fit-steps` (from origin/main, origin/main merged in). Head: the commit that adds this file
(`git log -1 origin/slide-fit-steps`). Plan change from Tim via the coordinator: after the audit and the coordinates Steps
fix, fix ONE group without waiting, then report.

## 1. Audit (report: `AUDIT.md`, every hit: `hits.csv`)
935 lessons, PK4 to G5, 1366 x 768 and 1920 x 1080; warm-up, check, lesson slides, exit, warm-up papers, homework;
Steps opened on 11,606 problems with a picture. 48,002 hits:

| | PK4 | K | G1 | G2 | G3 | G4 | G5 | All |
|---|---|---|---|---|---|---|---|---|
| b picture under 40% of the card | 1230 | 3454 | 2899 | 2962 | 2447 | 1859 | 1444 | 16295 |
| a words past the card edge | 492 | 560 | 1221 | 1481 | 1623 | 1356 | 1395 | 8128 |
| a topic label under the Steps button | 880 | 952 | 1024 | 1192 | 1152 | 1200 | 1080 | 7480 |
| b picture under the words (could sit beside them) | 1924 | 1083 | 749 | 1382 | 862 | 510 | 372 | 6882 |
| c steps with plain number boxes | 1370 | 1063 | 822 | 754 | 642 | 538 | 460 | 5649 |
| a picture past the card edge | 506 | 326 | 322 | 194 | 248 | 159 | 160 | 1915 |
| a words or picture under the Steps button | 128 | 157 | 225 | 225 | 229 | 157 | 171 | 1292 |
| a answer box past the card edge | 0 | 10 | 38 | 99 | 61 | 75 | 78 | 361 |
| **All** | 6530 | 7605 | 7300 | 8289 | 7264 | 5854 | 5160 | **48002** |

18,872 of the 19,176 (a) hits are in the warm-up, check and exit boxes.

## 2. Fixed: coordinates in Steps (`lessons/player/probsteps.js`, new `plane` picture)
A coordinate problem (a pair in the answer, a pair to plot, or steps that move "across 7" and "up 2") now plays on the
plane: the plane with x labels blue and y labels red (its range read from the card's own grid), step 1 starts at 0 (gold),
then one hop per unit across (blue, counted 1, 2, 3, labeled "across 3"), then up or down (red, "up 2"), the point
lights, and the last step writes the pair in the green answer box with x blue and y red. Works in all four quadrants
("left 2", "down 3"). Follows the existing event model (`plan` events start / across / up / point, `drawPlane`).
Effect: coordinate and grid problems with plain boxes in Steps 222 -> 133 of 276 (90 now on the plane; the 133 left are
grid problems that are not one point: areas, shapes, translations of whole shapes).
Screens: `shots/coords-steps-before-step1..4.png` (g5-equivalent-fractions-and-simplifying warm-up 2: boxes 0, 3, 2),
`shots/coords-steps-after-step1..4.png` (start at 0, across 3, up 2, A (3, 2)), `shots/coords-steps-after-four-quadrants.png`
(g5-read-and-plot-points-in-four-quadrants I Do 3, (−2, −3)).

## 3. Fixed: group (a) fit in the warm-up / check / exit boxes (chosen: most hits and the most visible; Tim's 8 x 7)
Causes and fixes (all in the player, no re-render needed):
- `player.js fillSlide` sized each box's problem before `probsteps.js` added the Steps corner, which then narrowed the
  box (`probsteps.css .fillarea{right: var(--psw)}`) with no new fill: the problem stuck out about 20 px on both sides.
  Now `probsteps.js sizeOwn` measures the Steps column (its own corner or the Regenerate cluster) for every box on the
  slide, sets `--psw`, and calls `AwsajPlayer.refit()` when it changes.
- The topic label (`render_html.py W4_CSS .wtag`, top right) sat under the Steps button: `probsteps.css` moves it left of
  the button column.
- `player.js inkBox` now counts joined answer boxes (`.jbox`), so a long box shrinks to fit instead of passing the edge;
  a sentence kept on one line with a box in it (`.ctxt:has(.jbox){white-space:nowrap}`) may wrap between words when it
  would otherwise shrink below its own size (it went to 0.35x before); a box and the mark after it ("□.") stay together.
- New `player.js fillSide`: a box with one picture puts the words left and the picture right, as big as fits, when that
  makes the picture at least 25% bigger and the words stay at 0.75x or more (Tim's "question left, picture right"); else
  the stacked layout as before. Without it the coordinates warm-up picture got smaller once the words wrapped in the
  narrower room.

Re-audit of the group (every lesson, warm-up / check / exit boxes, both screens, 15,566 boxes): **(a) 18,872 -> 0**.
(b) in the same boxes 5,983 -> 6,310: with nothing allowed past the edge, some pictures are a little smaller; square
pictures cannot reach 40% of a 2.2 : 1 warm-up box in any layout (see next group).
Screens (1366 unless named): `shots/a1-fit-before-g5-equivalent-warmup.png` / `shots/a1-fit-after-g5-equivalent-warmup.png`
(+ `-1920`), `shots/a2-fit-before-g3-round-check.png` / `shots/a2-fit-after-g3-round-check.png`,
`shots/a3-fit-before-g4-compare-fractions-check.png` / `shots/a3-fit-after-g4-compare-fractions-check.png`,
`shots/a4-fit-after-k-doubles-warmup.png`.

## 4. Proposed fixes for the other groups (not done)
1. **(b) lesson slide pictures** (13,890; next best): use `fillSide` for one-problem slides too (`player.js fillSlide`,
   non-box branch): words and answer left, the picture full height right when that makes it bigger (grids, clocks,
   arrays, shapes); wide strips (number lines, bars) stay stacked but grow to the full width. No re-render.
2. **(c) Steps with plain boxes** (5,649, half PK4 and K): `probsteps.js`: a "the card's picture" visual: copy the card's
   own svg and light what each step names (the object to circle, counters one by one with the count, the next track box),
   plus number lines and clocks read from the card's svg.
3. **(b) warm-up box pictures**: `render_html.py W4_CSS`: a warm-up problem with a grid, chart or clock takes a full row
   (`span2`) so the picture can be big; re-render the warm-up slides.
4. **(b) homework and warm-up papers** (3,304): `lessons/paper/paper.js card()`: the `pp-side` layout for every square or
   tall figure, not only items marked `side`.
5. Small (a) leftovers: You Do list rows with long words (115 at 1366), a few one-problem slides, PK4 paper pictures wider
   than the card (`pk-explore-sorting-techniques` homework 10).
6. Paper key-view steps never light the drawing (0 of 419 homework files have `light`): later, with the printed steps
   key decision.

## 5. Tests (on the merge with origin/main)
| Test | Main on 5 Dec | This branch |
|---|---|---|
| menus | 110 passed | 110 passed, 0 failed |
| lessonlist | 3057 passed | 3057 passed, 0 failed |
| paper_player | 134 passed | 134 passed, 0 failed |
| papers_land | 3939 passed | 4455 passed, 0 failed (origin/main has more papers now) |
| home | 144 passed | 167 passed, 0 failed |
| guide_tabs | 660 passed | 660 passed, 0 failed |
| probsteps | 172 passed | 208 passed, 0 failed (36 new coordinates checks) |
| check_guide3 | 0 failures | 935 lessons, 20,867 slides: 0 failures |
| escape_scan | 0 failed | 4,228 pages: 0 failed |
| publish --check | OK | OK (cloudflare 13,662 of 19,000 files; pages 0.833 GB) |

probsteps and menus were run again after the last player.js change (the "□." glue): same counts.

## 6. Examples for Tim (`shots/`, deviceScaleFactor 2)
(a) `a1-fit-before-g5-equivalent-warmup.png`, `a2-fit-before-g3-round-check.png`, `a3-fit-before-g4-compare-fractions-check.png`;
(b) `b1-picture-g5-equivalent-warmup-1920.png`, `b2-picture-k-the-number-line-slide17.png`, `b3-picture-g2-draw-polygons-homework.png`;
(c) `c1-steps-g5-coordinates-before.png`, `c2-steps-pk-1-less-warm3.png`, `c3-steps-g3-6-times-wedo1.png`.
