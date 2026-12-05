# Slide fit, big pictures, steps on the picture: AUDIT (job 1b, 5 Dec)

Rules checked: SPED_ELL_DECISIONS.md "Slides fit, pictures big, steps use the picture", "Small grids, graphs and charts on
cards" and "Step by step" (4 Dec), DESIGN_RULES.md 3 and 4b. Measured in Chromium on origin/main as of 5 Dec (before any
fix on this branch), every lesson PK4 to G5 (935 lessons), at 1366 x 768 and 1920 x 1080, the default player (A+ layout,
guide panel open, slide fill on).

What was measured, per problem card:
- **Lesson player** (`lessons/<slug>/index.html`): the Warm-up boxes (`.wcell`), the Check boxes (`.ccell`, shown as
  "warm-up (check)"), the I Do / We Do / You Do one-problem slides and You Do list rows ("lesson"), the Exit boxes
  (`.ecell`, "exit ticket"). Answer slides are skipped.
- **Paper player** (`lessons/paper/?src=lessons/papers/<slug>/<part>-core.json`): every question card (`.pp-card`) of the
  warm-up paper (419 lessons) and the homework (419 lessons). Core level only.
- **(a) fit**: any line of words, picture (svg / img) or answer box past the card's edge by more than 3 px; anything under
  the Steps button (the topic label separately).
- **(b) picture**: the card's biggest picture: under the words while narrower than 60% of the card (it could sit beside
  them), or its drawn area under 40% of the card.
- **(c) steps** (1366 only): on every lesson problem with a Steps button whose card has a picture, Steps was opened and
  each step's visual read (`AwsajSteps.state().visual`); a step drawn as plain number boxes (`chips` / `eq`) is a hit.
  Homework and warm-up papers: their key-view steps (paper.js) never light the drawing: 0 of 419 homework files have a
  `light` on any step, so every homework picture problem is text-only in its steps (not counted per item below).

Cards measured (per screen size): warm-up 3,740; check 2,695; lesson slides and rows 15,247; exit 1,348; warm-up papers
4,133; homework 5,513. Steps opened on 11,606 lesson problems with a picture (0 errors).

Every hit: `hits.csv` (48,002 rows; columns rule, sub, grade, part, slug, sec, slide (1-based), card, q (the problem key),
vp (screen width), topic, picture, text, detail). Picture types are read from the svg (grid lines, axes, a clock face,
ticks, rows of counters); "bar or shapes" is everything drawn with rectangles (ten frames, bars, blocks, shapes).

## Counts

| | PK4 | K | G1 | G2 | G3 | G4 | G5 | All |
|---|---|---|---|---|---|---|---|---|
| b picture / picture under 40% of the card | 1230 | 3454 | 2899 | 2962 | 2447 | 1859 | 1444 | 16295 |
| a fit / words past the card edge | 492 | 560 | 1221 | 1481 | 1623 | 1356 | 1395 | 8128 |
| a fit / topic label under the Steps button | 880 | 952 | 1024 | 1192 | 1152 | 1200 | 1080 | 7480 |
| b picture / picture under the words (could sit beside them) | 1924 | 1083 | 749 | 1382 | 862 | 510 | 372 | 6882 |
| c steps / steps: plain number boxes, no drawing of the picture | 1370 | 1063 | 822 | 754 | 642 | 538 | 460 | 5649 |
| a fit / picture past the card edge | 506 | 326 | 322 | 194 | 248 | 159 | 160 | 1915 |
| a fit / words or picture under the Steps button | 128 | 157 | 225 | 225 | 229 | 157 | 171 | 1292 |
| a fit / answer box past the card edge | 0 | 10 | 38 | 99 | 61 | 75 | 78 | 361 |
| **All** | 6530 | 7605 | 7300 | 8289 | 7264 | 5854 | 5160 | **48002** |

(a) and (b) count both screen sizes (one card can be a hit at 1366 and at 1920); (c) is one row per problem.

**By part** (a and b, both screens):

| | PK4 | K | G1 | G2 | G3 | G4 | G5 | All |
|---|---|---|---|---|---|---|---|---|
| a / warm-up | 1171 | 1292 | 1825 | 2258 | 2021 | 2093 | 1822 | 12482 |
| a / warm-up (check) | 605 | 649 | 806 | 666 | 826 | 573 | 651 | 4776 |
| a / exit ticket | 149 | 52 | 162 | 247 | 425 | 217 | 362 | 1614 |
| a / lesson slides and rows | 15 | 6 | 37 | 20 | 35 | 58 | 45 | 216 |
| a / homework + warm-up papers | 66 | 6 | 0 | 0 | 6 | 6 | 4 | 88 |
| b / lesson slides | 1502 | 2691 | 2387 | 2545 | 1756 | 1640 | 1369 | 13890 |
| b / warm-up | 723 | 608 | 402 | 385 | 300 | 126 | 60 | 2604 |
| b / warm-up (check) | 395 | 467 | 411 | 280 | 248 | 228 | 144 | 2173 |
| b / exit ticket | 102 | 209 | 196 | 166 | 183 | 193 | 157 | 1206 |
| b / homework | 232 | 282 | 164 | 550 | 460 | 108 | 48 | 1844 |
| b / warm-up papers | 200 | 280 | 88 | 418 | 362 | 74 | 38 | 1460 |

**Steps (c) by part** (1366): lesson 3,969; warm-up 643; check 541; exit 496. By the card's picture: bar or shapes 2,373;
shapes or counters 863; other 786; array or counters 567; number line 548; clock 143; blocks 139; coordinate plane 114;
grid 108; chart 7. PK4 and K are half of them (2,433): "Look at ...", "Circle the ...", "Count the ..." problems whose
steps have no equation, so the engine falls back to plain boxes.

**Picture (b) by type** (both screens): bar or shapes 9,168; other 3,559; array or counters 3,353; shapes or counters
2,879; number line 2,034; clock 843; blocks 733; grid 385; coordinate plane 191; chart 28.

## Top source causes (what produces each group)

1. **(a) Words, pictures and boxes past the edge of the warm-up / check / exit boxes** (11,392 hits; with the topic
   label below, 18,872 of the 19,176 (a) hits are in these boxes; the 8 x 7 = in Tim's screenshot). `lessons/player/player.js` `fillSlide` sizes each box's problem when the slide
   shows; `lessons/player/probsteps.js` adds the Steps corner afterwards and `probsteps.css` narrows the box's fill area
   (`right: var(--psw) + 10px`), but nothing fills again, so the problem keeps the wider size, centered, and sticks out on
   both sides (about 20 px at 1366). Two smaller causes in the same function: `inkBox` did not count joined answer boxes
   (`.jbox`), so a long box could pass the edge; and a sentence with a box in it is kept on one line
   (`.ctxt:has(.jbox){white-space:nowrap}` from `lessons/_kit/render_html.py`), so it could only shrink (to 0.35x) or
   overflow. **Fixed on this branch** (see STATUS.md).
2. **(a) The topic label under the Steps button** (7,480): `render_html.py` `W4_CSS` puts `.wtag` at the box's top right
   (`right:18px; top:14px`), the same corner as the Steps button. **Fixed on this branch** (probsteps.css moves it left
   of the button column).
3. **(b) Lesson slide pictures under the words and small** (13,890): `render_html.py` `pbody()` stacks the picture
   (`.pvis`) under the prompt and the answer frame; `player.css` caps it (`.pvis svg{max-height:470px}`) and the fill
   (`player.js` `fillBlocks`, picture growth cap 3x) shares the height with the words. Wide strip pictures (number lines,
   bars, ten frames) cannot reach 40% of a whole slide; square and tall ones (grids, clocks, arrays, shapes) could, beside
   the words. Proposed fix: the same side layout now used in the boxes (`fillSide`, words left, picture right, full
   height) for one-problem slides when it makes the picture bigger, in `player.js fillSlide` (no re-render).
4. **(b) Warm-up / check / exit box pictures** (about 6,000): `W4_CSS` draws a 2 x 2 grid of short boxes with the picture
   under the words (`.wvis svg{max-height:170px}`). Square pictures cannot reach 40% of a 2.2 : 1 box even when beside
   the words. Partly fixed here (side layout when it is bigger). Proposed next: in `render_html.py`, a warm-up problem
   with a grid, chart or clock takes a full row (`span2`), and Check / Exit boxes with a picture get the side layout.
5. **(b) Homework and warm-up papers** (3,304): `lessons/paper/paper.js` `card()` uses the side layout (`pp-side`,
   question left, drawing right) only for items marked `side`; every other figure sits under the prompt. Proposed: turn
   `pp-side` on for every square or tall figure (paper.js, at layout time; no data change).
6. **(c) Steps with plain boxes** (5,649): `lessons/player/probsteps.js` `buildModel` picks a picture from the words and
   equations only; problems about the card's own picture ("Circle the square", "Count the cubes", "Look at the 2
   buckets", tracks, number lines without an equation) fall back to `chips`. Proposed: a "the card's picture" visual: copy
   the card's own svg into the steps and light the part each step names (the object circled, counters lit one by one with
   the count, the track's next box filled), plus number lines and clocks read from the card's svg. The coordinates part
   (114 + 108 grid problems) is fixed on this branch (`plane`).
7. **Small groups left in (a)**: You Do list rows with long words (115 at 1366: `.ylist li` text one line too tall), a few
   one-problem slides (`g5-subtract-mixed-numbers` 17, `g1-add-and-subtract-1s` 17), PK4 paper pictures wider than their
   card (`pk-explore-sorting-techniques` homework 10: 138 px).

## Examples (deviceScaleFactor 2, 1366 x 768 unless named; `shots/`)
- (a) `a1-fit-before-g5-equivalent-warmup.png` (Tim's: the 8 past the left edge, "Coord..." under Steps, the small plane),
  `a2-fit-before-g3-round-check.png` (words past both edges), `a3-fit-before-g4-compare-fractions-check.png` (a sentence
  with a box shrunk to 0.35x and past the edge).
- (b) `b1-picture-g5-equivalent-warmup-1920.png` (the plane under the words, 1920), `b2-picture-k-the-number-line-slide17.png`
  (a lesson slide, picture 22% of the slide), `b3-picture-g2-draw-polygons-homework.png` (homework: the shapes under the
  words, 11% of the card).
- (c) `c1-steps-g5-coordinates-before.png` (Tim's: 0, 3, 2 boxes), `c2-steps-pk-1-less-warm3.png` (PK: "Find the ball
  below the table top" as boxes), `c3-steps-g3-6-times-wedo1.png` (a counting-back track as "6, ?").

The audit scripts are in the scratch area of this session, not committed (report only); `hits.csv` holds every hit.
