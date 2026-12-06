# Steps audit (job 1c)

Branch `steps-audit`. The Steps view is `lessons/player/probsteps.js` (with `probsteps.css`); its test is
`lessons/_kit/handoff/team/tests/probsteps_test.js`.

## What was checked

Every Steps run is opened in Chromium (1366 x 768, then 1920 x 1080 for fit) and stepped through with Next. At every step
the audit reads the drawing, the problem line, the answer box, the note and the guide's SAY, and scores the 14 checks
below. "Before" is origin/main's `probsteps.js`/`probsteps.css` (6e5fdaab3) served over the same lessons; "after" is this
branch.

| # | Check (from NEXT_JOBS 1c and SPED_ELL_DECISIONS) |
|---|---|
| 1 | Every problem in the lesson has a Steps button that opens |
| 2 | Every step changes the picture (a step that only talks gets a gold label in the drawing) |
| 3 | The problem's own picture, at least as big as on the card; never a thumbnail in the problem line, never a generic drawing when the card has one |
| 4 | It starts at the beginning (a sequence at its first number, a sum at its first number) |
| 5 | One hop or one piece per Next (a long run: the first two one by one, then the rest together), with the running total |
| 6 | Never the answer early: no step draws the answer before the step that finds it |
| 7 | Sequences: "What comes next?" with a dashed hop to "?", then the number |
| 8 | Number lines: every tick labelled, given numbers blue, the answer green |
| 9 | Shape and colour patterns: a ring per repeat, predict, fill |
| 10 | Art: base-ten style A (green flats, yellow rods, red cubes, 3D), the shared clock, no grey placeholders, a big picture |
| 11 | Problem line: no □ glyph; the slide's own answer box |
| 12 | The last step writes the key in the problem's answer box, in green |
| 13 | Fits the Steps view at 1366 and 1920; the current and the last step are in view |
| 14 | The guide's SAY follows each step |

### Sample

The machine was shared with several other agents (load 15 to 25 on 4 cores), so one full pass over all 935 lessons
took about 11 hours. Both passes were run on the same stratified sample instead: every 6th lesson of each grade
(alphabetical), plus the six lessons Tim named or that hold his examples (161 lessons). The audit script resumes and can
be run on all lessons (see "How to run" below).

## What changed (grouped by cause, biggest first)

1. **The problem line and the answer box** (checks 11, 12; was the largest group). The problem line now shows the
   slide's own joined answer box (a copy of `.jbox`, digits empty) instead of a □, and the step that finds a number writes
   it into that box in green (a gold ring on the step it is written). Back empties it again. Given numbers in the line
   light up when a step uses them.
2. **The card's own picture** (check 3). The card picture is no longer a thumbnail in the problem line. Problems about
   their picture (count, groups, equations with a picture) play on a copy of the card's picture, at least as big as on
   the card. Big problems use a side layout (picture left, notes right) so the picture is never pushed off screen.
3. **Steps start at the beginning; one hop per Next** (checks 4, 5, 7). A number sequence ("Count in 5s. 35, 40, 45, □")
   is scripted from the problem itself: "Start at 35.", then + 5 one hop per Next, then "What comes next? 45 + 5 = ?"
   (dashed hop to "?"), then "45 + 5 = 50. Write 50." A gap in the middle first finds the rule from two known numbers.
   Number tracks drawn in the card picture are read the same way. A plain sum whose lesson steps are empty ("Box 1.",
   "The answer.") starts at its first number, hops, then lands.
4. **Base-ten counting** (checks 3, 5, 6, 10). "4 hundreds = □" counts one flat per Next (100, 200, 300, 400), the flats
   stacked, big, in style A, the place value chart filling as each place is counted and a running total beside it.
   When the card has its own pieces (Count the candies: jars of 100, 10, 1), the steps ring the card's own pieces one by
   one with the running total under each. "□ hundreds □ tens □ ones. The number is □" fills each place box as that
   place is counted. A problem with no steps of its own (no engine, paper or guide steps) that is a sequence or base-ten
   pieces now gets these steps from the problem itself instead of a worked example of another problem.
5. **Never the answer early** (check 6). The plan moves any drawing of the final value (a hop's landing, a group total,
   a coin sum, a count) to the first step that says it, else the last step.
6. **Number lines** (check 8). No unlabelled ticks; a landing on a given number is blue; a jump of a given size is
   labelled in blue; a missing jump shows its size in green over the hops at the end.
7. **Art** (check 10). Base-ten blocks and counters in style A colours; counters red with a dark edge; no grey pieces;
   the clock steps use the shared clock (`lessons/_kit/clock.js`) with the hand being read glowing gold.
8. **Fit** (check 13). Small problems (under 640 x 420 px) play in the pop-up; the side layout keeps the current note
   in view; the header buttons wrap instead of running out of the box.
9. **Coverage** (check 1). Guides that write "How to do it" (or a numbered "Teaching point") as one paragraph are split
   into steps. One engine worker is kept for the whole lesson (Steps open faster).

The Steps/Regenerate/Practice buttons were not touched (branch `slide-fit-3` moves them); the changes are in step
building and drawing.

## Counts, before and after (batch 1)

Problems audited: before 3729, after 3729 (lessons: before 161, after 161).
Problems with at least one hit: before 3247, after 856.

| # | Check | Problems before | Problems after | Hits before | Hits after |
|---|---|---|---|---|---|
| 1 | every problem has Steps | 343 | 197 | 343 | 197 |
| 2 | every step changes the picture | 1010 | 5 | 1186 | 5 |
| 3 | the problem's own picture, big (no thumbnail) | 513 | 142 | 523 | 142 |
| 4 | starts at the beginning | 23 | 13 | 23 | 13 |
| 5 | one hop / one piece per Next | 151 | 84 | 155 | 88 |
| 6 | never the answer early | 395 | 57 | 558 | 75 |
| 7 | sequences: predict, then fill | 47 | 4 | 47 | 4 |
| 8 | number lines: labelled ticks, given blue, answer green | 645 | 190 | 2172 | 233 |
| 9 | shape and colour patterns | 25 | 29 | 25 | 29 |
| 10 | art (style A, shared clock, no grey, big) | 605 | 15 | 644 | 15 |
| 11 | problem line: no glyph, the real answer box | 2040 | 39 | 4069 | 39 |
| 12 | last step fills the box (green) with the key | 1820 | 197 | 2029 | 239 |
| 13 | fits 1366 and 1920, last step in view | 531 | 1 | 1328 | 2 |
| 14 | the guide follows each step (SAY) | 0 | 0 | 0 | 0 |

By grade (problems with a hit on any check, and the problems audited):

| Grade | Problems | With a hit before | With a hit after | C1 b/a | C2 b/a | C3 b/a | C4 b/a | C5 b/a | C6 b/a | C7 b/a | C8 b/a | C9 b/a | C10 b/a | C11 b/a | C12 b/a | C13 b/a | C14 b/a |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PK | 360 | 224 | 40 | 7/7 | 143/1 | 98/13 | 0/0 | 5/3 | 0/0 | 1/0 | 11/8 | 12/13 | 66/0 | 8/0 | 0/0 | 39/0 | 0/0 |
| K | 461 | 389 | 80 | 34/20 | 155/1 | 87/24 | 1/1 | 6/4 | 75/5 | 14/2 | 120/17 | 4/7 | 62/2 | 244/2 | 242/9 | 56/0 | 0/0 |
| G1 | 564 | 488 | 102 | 6/5 | 142/1 | 80/11 | 3/2 | 37/10 | 100/6 | 15/1 | 161/42 | 0/0 | 83/1 | 379/19 | 338/16 | 85/0 | 0/0 |
| G2 | 583 | 526 | 142 | 76/49 | 109/1 | 69/20 | 4/2 | 31/19 | 78/11 | 7/1 | 98/27 | 0/0 | 126/0 | 357/2 | 340/30 | 70/0 | 0/0 |
| G3 | 602 | 560 | 158 | 80/32 | 174/0 | 82/42 | 7/3 | 20/13 | 47/13 | 1/0 | 70/27 | 9/9 | 140/5 | 351/7 | 316/36 | 99/0 | 0/0 |
| G4 | 604 | 552 | 167 | 56/36 | 170/1 | 46/16 | 8/4 | 29/14 | 60/10 | 4/0 | 95/34 | 0/0 | 63/7 | 372/3 | 336/66 | 90/1 | 0/0 |
| G5 | 555 | 508 | 167 | 84/48 | 117/0 | 51/16 | 0/1 | 23/21 | 35/12 | 5/0 | 90/35 | 0/0 | 65/0 | 329/6 | 248/40 | 92/0 | 0/0 |

By picture kind (the Steps visual; "before" is the kind main drew, "after" the kind this branch draws):

| Kind | Problems before | Problems after | With a hit before | With a hit after |
|---|---|---|---|---|
| pic | 1004 | 1360 | 654 | 63 |
| hops | 668 | 650 | 666 | 247 |
| chips | 338 | 352 | 274 | 52 |
| pv | 299 | 295 | 295 | 107 |
| (none) | 343 | 197 | 343 | 197 |
| groups | 308 | 209 | 303 | 60 |
| column | 183 | 186 | 161 | 42 |
| count | 313 | 52 | 312 | 21 |
| bar | 85 | 89 | 62 | 18 |
| clock | 64 | 64 | 64 | 5 |
| seq | 0 | 95 | 0 | 1 |
| eq | 45 | 46 | 42 | 10 |
| shift | 27 | 32 | 25 | 7 |
| round | 29 | 26 | 29 | 8 |
| b10pic | 0 | 27 | 0 | 0 |
| b10 | 0 | 26 | 0 | 17 |
| coins | 12 | 12 | 12 | 0 |
| plane | 11 | 11 | 5 | 1 |

After: what is left, by reason:

| # | Reason | Hits |
|---|---|---|
| 1 | no Steps button | 197 |
| 2 | step # leaves the picture unchanged | 5 |
| 3 | card picture, Steps draw groups instead | 42 |
| 3 | card picture of pieces, Steps draw a generic chart and blocks | 39 |
| 3 | card picture, Steps draw chips instead | 20 |
| 3 | card picture, Steps draw count instead | 19 |
| 3 | card picture, Steps draw b# instead | 17 |
| 3 | card picture, Steps draw eq instead | 5 |
| 4 | number line does not start at # | 13 |
| 5 | step # adds # hops | 84 |
| 5 | base-ten counted in # steps (#: one piece per Next) | 4 |
| 6 | step # picture shows the answer # | 75 |
| 7 | no "What comes next?" step with a dashed hop to ? | 4 |
| 8 | the answer is not green on the line | 141 |
| 8 | given numbers not blue: # | 90 |
| 8 | given numbers not blue: # # | 2 |
| 9 | pattern: no ring per repeat, predict, fill | 29 |
| 10 | base-ten pieces not in style A | 13 |
| 10 | grey placeholder pieces | 2 |
| 11 | placeholder glyph (□ or ?) in the problem line | 39 |
| 12 | answer differs from the key # | 118 |
| 12 | answer differs from the key # # | 34 |
| 12 | answer box # is not the key # | 17 |
| 12 | answer differs from the key # # # | 12 |
| 12 | answer box  is not the key # | 10 |
| 12 | answer box # is not the key # # | 8 |
| 12 | answer differs from the key #.# | 8 |
| 12 | answer differs from the key # # # # | 6 |
| 12 | answer differs from the key #:# | 4 |
| 12 | answer differs from the key # # # # # | 4 |
| 12 | answer differs from the key # # # # # # | 3 |
| 12 | answer box # is not the key # # # | 2 |
| 12 | answer box # is not the key #.# | 2 |
| 12 | answer differs from the key # #.# | 2 |
| 12 | answer differs from the key # #.# #.# | 2 |
| 12 | answer box  is not the key # # # | 1 |
| 12 | answer box  is not the key #.# | 1 |
| 12 | answer box  is not the key # # # # | 1 |
| 12 | answer box  is not the key # # | 1 |
| 12 | answer box # is not the key # # # # | 1 |
| 12 | answer box # is not the key # # # # # | 1 |
| 12 | answer differs from the key # # #.# | 1 |
| 13 | step #: runs past the Steps view | 1 |
| 13 | step #: runs past the Steps view (#) | 1 |

## Batch 2 (6 Dec): Tim's models, the layout, checks 15 to 23

All three columns below are the same 161-lesson sample (3,729 problems), audited again with the same audit script and
`checks.js`, so the numbers compare: "main" is origin/main before this job (6e5fdaab3), "batch 1" is 3bbb085b0, and
"batch 2" is this push. Checks 3 and 15 now also measure how much of the area the picture fills and whether it is
centred (Tim, 5 Dec), so main's check 3 count is higher than in the batch 1 table below.

Problems with at least one hit: main 3,664, batch 1 3,504, batch 2 2,960. (Checks 16 and 22 are new and strict; they
are most of what is left.)

| # | Check | Main | Batch 1 | Batch 2 |
|---|---|---|---|---|
| 1 | every problem has Steps | 343 | 197 | 197 |
| 2 | every step changes the picture | 1010 | 5 | 5 |
| 3 | the problem's own picture, at least 80% of the area | 1118 | 1176 | 294 |
| 4 | starts at the beginning | 23 | 13 | 13 |
| 5 | one hop / one piece per Next | 151 | 84 | 71 |
| 6 | never the answer early | 395 | 57 | 56 |
| 7 | sequences: predict, then fill | 47 | 4 | 4 |
| 8 | number lines: labelled ticks, given blue, answer green | 645 | 190 | 210 |
| 9 | shape and colour patterns | 25 | 29 | 29 |
| 10 | art | 605 | 15 | 14 |
| 11 | problem line: no glyph | 2040 | 39 | 39 |
| 12 | last step fills the box with the key | 1820 | 197 | 118 |
| 13 | fits 1366 and 1920 | 128 | 1 | 4 |
| 14 | the guide follows each step | 0 | 0 | 0 |
| 15 | centred and big; no thumbnail with a "?" stand-in | 46 | 18 | 14 |
| 16 | every step shows what it says | 1722 | 1671 | 1711 |
| 17 | comparisons end with a visual verdict | 43 | 47 | 32 |
| 18 | the strategy the lesson teaches (4 + 4 + 4 on one line, bridging only where taught) | 45 | 46 | 9 |
| 19 | arrows: filled heads ending on the tick | 702 | 778 | 6 |
| 20 | placeholder runs | 653 | 361 | 279 |
| 21 | visual mismatch (not the problem's own picture) | 764 | 732 | 729 |
| 22 | the main idea | 2355 | 2447 | 1048 |
| 23 | atomized | 284 | 311 | 307 |

Check 8 rose by 20: equations written right to left ("10 = □ + 8") now get a number line (count on from 8 to 10)
instead of chips; some of these lines still leave a given number black. Check 13 rose by 3 (long "So ..." lines in a
1920 view); both are in the next batch.

Checks 15 to 23 by grade (main / batch 1 / batch 2):

| Grade | C15 | C16 | C17 | C18 | C19 | C20 | C21 | C22 | C23 |
|---|---|---|---|---|---|---|---|---|---|
| PK | 20 / 2 / 2 | 139 / 121 / 121 | 3 / 3 / 3 | 0 / 0 / 0 | 11 / 12 / 0 | 104 / 8 / 8 | 15 / 19 / 19 | 140 / 144 / 88 | 30 / 30 / 30 |
| K | 7 / 3 / 3 | 165 / 178 / 179 | 0 / 0 / 0 | 1 / 1 / 0 | 120 / 137 / 0 | 100 / 28 / 23 | 110 / 122 / 122 | 284 / 293 / 109 | 19 / 21 / 18 |
| G1 | 3 / 0 / 0 | 278 / 259 / 271 | 15 / 15 / 3 | 30 / 30 / 6 | 166 / 191 / 0 | 96 / 48 / 26 | 128 / 115 / 114 | 380 / 383 / 119 | 60 / 60 / 63 |
| G2 | 4 / 5 / 1 | 282 / 280 / 293 | 9 / 9 / 1 | 13 / 14 / 2 | 121 / 137 / 2 | 83 / 59 / 34 | 127 / 109 / 107 | 378 / 389 / 138 | 37 / 46 / 43 |
| G3 | 1 / 1 / 1 | 300 / 290 / 294 | 3 / 5 / 5 | 1 / 1 / 1 | 72 / 80 / 3 | 59 / 33 / 24 | 132 / 132 / 132 | 369 / 399 / 211 | 55 / 59 / 60 |
| G4 | 8 / 4 / 4 | 331 / 312 / 317 | 5 / 5 / 10 | 0 / 0 / 0 | 114 / 120 / 0 | 102 / 77 / 69 | 159 / 158 / 158 | 429 / 442 / 192 | 52 / 54 / 53 |
| G5 | 3 / 3 / 3 | 227 / 231 / 236 | 8 / 10 / 10 | 0 / 0 / 0 | 98 / 101 / 1 | 109 / 108 / 95 | 93 / 77 / 77 | 375 / 397 / 191 | 31 / 41 / 40 |

### Placeholder runs (check 20) by type and grade, main and batch 2

| | main | batch 2 |
|---|---|---|
| all runs | 653 of 3386 | 279 of 3532 |

By type:

| Type | Main | Batch 2 |
|---|---|---|
| shapes | 201 | 71 |
| other | 121 | 54 |
| rows, columns, arrays | 67 | 17 |
| add or subtract | 61 | 29 |
| groups | 57 | 16 |
| measure | 50 | 46 |
| parts and fractions | 44 | 21 |
| clock | 12 | 7 |
| money | 11 | 8 |
| number line | 11 | 1 |
| base-ten | 8 | 6 |
| chart or graph | 4 | 2 |
| tally | 4 | 0 |
| pattern | 2 | 1 |

By grade:

| Grade | Main | Batch 2 |
|---|---|---|
| PK | 104 | 8 |
| K | 100 | 23 |
| G1 | 96 | 26 |
| G2 | 83 | 34 |
| G3 | 59 | 24 |
| G4 | 102 | 69 |
| G5 | 109 | 95 |

### What batch 2 changed

- Layout: no coloured bar across the drawing (only beside the step list); the picture fills at least 80% of the area;
  step 1 is the problem's own picture, large and centred, and later steps draw on it.
- Arrows: round arcs with filled heads ending on the landing tick (check 19: 778 to 6).
- Strategy: 4 + 4 + 4 is one number line with one hop per group; a one-digit hop is split at the ten only in lessons
  that teach bridging (check 18: 46 to 9).
- New models drawn on the problem's own picture (see `MODELS.md`): "Are the parts the same size?" (split), rows and
  columns (rcgrid), tally marks with a big running number, "same amount" (the same pieces fit both shaded parts),
  compare two amounts with units (bars to scale, then the sign), choose an answer (wrong ones crossed out, the right
  one ringed).
- The main idea (check 22: 2447 to 1048): a goal line above the steps names what we find or decide, in the problem's
  own words ("We find: how many tally marks?", "We decide: is it true? The shaded parts are the same amount."), and the
  last step ends with a "So ..." line that answers in the problem's own words ("So there are 7 tally marks.", "So
  10 = 2 + 8.", "So it is true: the shaded parts are the same amount.", "So 900 g < 1 kg.").
- Readability: each sentence of a step on its own line in the side column (one action per line).
- Fix: a count-on equation ("10 = □ + 8") drew the start 8 green as if it were the answer; now 8 and 10 are blue and
  the jump +2 is the green answer.

### Checks 22 and 23 (Tim, 6 Dec; Atomisation Lesson Planner V20)

The checklists the generator follows are in `MODELS.md`. What the audit flags:

- **22, the main idea:** a run that only computes or only describes; no goal line and a step 1 that does not name what
  we find; a last step that does not give the answer, or gives it without tying it to the question. Left after batch 2
  (1,048 problems): mostly last steps that give the answer in a form the "So ..." builder does not yet handle (two or
  more answers in words, choice problems "Circle ...", "Write the time"), and runs with no goal because the problem
  text has no question or instruction (a bare picture with a box).
- **23, atomized:** two sums in one step; two actions on one line; a line over 8 words; a repeated step; one step from
  problem to answer; the picture straight to the answer; a word problem with no number sentence (Read, Circle, Draw,
  Write, Solve); a subtraction that needs an exchange with no exchange step (misconception S6); a fraction run that
  skips the whole, equal parts, the parts or the shaded parts; a comparison that does not decide or has fewer than
  3 moves; regrouping with the tens before the ones. Left after batch 2 (307): mostly the lessons' own steps that do
  two sums in one step ("58 + 2 = 60, 60 + 3 = 63"), lines over 8 words, and fraction runs with no "name the whole"
  step. These need the step words split (generator models for column, fractions and division are the next batch).

### Screenshots (deviceScaleFactor 2): `shots/batch2/`

`before-<name>-stepN.png` is batch 1 (3bbb085b0), `after-<name>-stepN.png` is batch 2: the first and the last step of
each run (every step for the tally). Names: `tally`, `same-amount`, `same-size`, `quarter-yes`, `quarter-no`,
`groups-4x4x4`, `rows-columns`, `compare-mass`, `choice`, `arrows-short`, `arrows-long`, `tim-g3-pre-1`,
`tim-g3-ido-0`. The step lists are in the `.txt` file beside each.

## Batch 3 (6 Dec): Tim's teaching answers, the house style, number line context, the step column

Same 161-lesson sample (3,729 problems), checked with the batch 3 `checks.js` (checks 4, 8, 18, 22 and 23 were
tightened for Tim's answers, so batch 2 is counted again with the same rules). `hits.csv` now holds every hit of batch 2
("before") and batch 3 ("after").

Problems with at least one hit: batch 2 3,729 (every problem: none had a Why prompt), batch 3 3,009.

| # | Check | Batch 2 | Batch 3 |
|---|---|---|---|
| 1 | every problem has Steps | 197 | 197 |
| 2 | every step changes the picture | 5 | 5 |
| 3 | the problem's own picture, at least 80% of the area | 294 | 291 |
| 4 | starts at the beginning (an addition starts at the larger number) | 12 | 12 |
| 5 | one jump / one piece per Next | 71 | 72 |
| 6 | never the answer early | 56 | 57 |
| 7 | sequences: predict, then fill | 4 | 4 |
| 8 | number lines: labelled ticks, colours, a context range (new: not only the start and the end) | 587 | 433 |
| 9 | shape and colour patterns | 29 | 29 |
| 10 | art | 14 | 14 |
| 11 | problem line: no glyph | 39 | 39 |
| 12 | last step fills the box with the key | 118 | 122 |
| 13 | fits 1366 and 1920; the last step in view | 4 | 2 |
| 15 | centred and big | 14 | 9 |
| 16 | every step shows what it says | 1711 | 1709 |
| 17 | comparisons end with a visual verdict | 32 | 32 |
| 18 | the strategy: larger number first, the lesson's own model, skip counting for facts | 28 | 90 |
| 19 | arrows | 6 | 8 |
| 20 | placeholder runs | 279 | 277 |
| 21 | visual mismatch | 729 | 726 |
| 22 | the main idea (new: a goal line and a Why prompt on every run) | 3532 | 1045 |
| 23 | atomized (new: an equation counts as one word, house words, no "Not this", no key-word rule) | 494 | 459 |

Check 18 rose because it now reads the lesson's Key model: 65 word problems in bar model lessons still draw a number
line, chips or groups (the bar model is the next model to build), and 12 place value lessons draw a number line.
Check 8's remaining hits: a given number not blue on the line (356 problems), the answer not green on the line (136), and
14 lines that still show only their start and end (lines drawn by other models, next batch).

### What batch 3 changed

- House style on every run, from the generator: the "We find" goal line (a fallback when the problem gives nothing
  better), one action per step, stacked fractions (a fraction lesson's "1 over 4" is written 1/4), and a Why pill on
  the last step ("Why? Point to the 10 we made."), which is also the last step's ASK in the Guide.
- Number lines over a context range: 0 to 10, 0 to 20, or the surrounding ten, hundred or thousand, jumps to scale,
  small grey context labels; bridging through 10 when the lesson's own steps make 10.
- Addition counts on from the larger number (7 + 9: start at 9, +1 to 10, +6 to 16).
- Column addition and subtraction as atoms with "exchange" (never "carry"); the exchanged digit crossed out on the
  exchange step.
- partOf reads the lesson's Key model (column, place value, bar, number line) before the size of the numbers.
- "jump" not "hop", "groups of" not "lots of" in every Steps text.
- The step column (Tim's overflow bug): earlier steps shrink to one line, then fold ("Steps 1 to 3 done."), then the
  card's picture beside the steps shrinks or gives way, then a very long step is a size smaller; the goal line and the
  current step stay fully in view, nothing is cut under the goal line. New test: every step of the same-amount run with
  the Guide open at 1366x768.

### Screenshots (deviceScaleFactor 2): `shots/batch3/`

Before is batch 2 (main), after is batch 3. Number line: `k-1-less` (1 less than 7, K I Do 1, now 0 to 10),
`within-20` (7 + 9 from 9, through 10), `within-100` (58 + 5 on 50 to 70). `tally` (the Why pill),
`column-g2-collect-and-represent-data` (46 + 27 as atoms), `column-g4-multi-step...` (7,114 − 2,009 with the
exchange), `step-column-guide-open` (the same-amount run, Guide open).

## What is left, and why (batch 1; see batch 2 above for what changed since)

Grouped by cause, biggest first. Every hit is in `hits.csv` (phase, grade, lesson, problem, Steps kind, source, check,
detail, prompt).

1. **No Steps button (check 1, 197 problems).** These problems have no steps anywhere: the guide has no numbered
   "How to do it" (or "Teaching point"), there is no paper item, and the engine cannot rebuild the problem from the slide
   words (they hold no numbers, or the problem is about a picture). The Steps view builds its own steps only for number
   sequences and base-ten counting. Fix: numbered steps in the guide for these problems (list by lesson in `hits.csv`,
   check 1).
2. **Number lines (check 8, 190 problems).** Mostly problems with two or more answers where the line shows only the
   first ("7 + □ = 10, 10 + □ = 13"), divisions whose answer is the number of jumps ("80 ÷ 10": the answer 8 is a count,
   not a landing), and lessons whose steps work in small units for big numbers ("2 + 5 = 7, so 700 mL" draws 2 to 7).
   The given numbers that stay black are mostly numbers given in the words that the line passes through as a middle
   landing (the 10 in a make-10 bridge).
3. **Answer box or answer text (check 12, 197 problems).** Problems with several boxes where the lesson's steps state
   the answers in a different form (fractions, times "3:15", money "QR 2 and 50 dh"), and problems whose Steps fall back
   to a worked example of a different problem (its answer is not this problem's key). The box is still filled with the
   problem's own key on the last step; the hit is on the step words or drawing.
4. **The card's own picture (check 3, 142 problems).** Problems where the card has a picture but the Steps draw their
   own groups, chips or chart: groups and arrays whose pictures are not countable objects (a bar model, a ten frame with
   text), and place value problems that are reasoning about counters rather than counting them ("Sara has 7 counters.
   4 are hundreds. What could her number be?").
5. **Two hops in one step (check 5, 84 problems).** The lesson's step does two jumps in one sentence ("58 + 2 = 60,
   60 + 3 = 63"). Splitting needs the guide step split in two.
6. **Answer early (check 6, 57 problems).** Mostly column methods whose first step writes a digit of the answer that
   is also a whole key (a one-digit answer box), and compare problems whose key number is drawn as a given.
7. **Shape and colour patterns (check 9, 29 problems).** No pattern model yet (ring each repeat, predict the next, fill).
   This needs a new drawing; not started.
8. **Problem line glyph (check 11, 39 problems).** A "?" or "___" written in the words as part of the problem
   ("772 + ?0 = 812", "___ + ___ = 9"); these are the problem's own words, not a missing box.
9. **Art (check 10, 15 problems).** Place value charts drawn without base-ten pieces (digits only) for "hundreds, tens,
   ones" problems that are about digits, and two problems with grey pieces drawn by the lesson's own picture.
10. **Start (check 4, 13), predict step (check 7, 4), unchanged step (check 2, 5), fit (check 13, 1).** Sequences in a
   story ("Count in 10s: 470, 480, 490. Circle the next number.") where the list is followed by choices; one long grade 4
   problem at 1366.

Check 14 (the guide's SAY on each step) had no hits before or after.

## Tim's three examples (screenshots in `shots/`, deviceScaleFactor 2)

| Example | Before | After |
|---|---|---|
| G3 Warm-up 2 "Count in 5s. 35, 40, 45, □" (`warm-1`) | 3 steps; the line started at 45, not 35, and jumped to 50 on step 2 (before the step that finds it), with unlabelled ticks; □ in the line | 5 steps: Start at 35; 35 + 5 = 40; 40 + 5 = 45; What comes next? (dashed hop to ?); 45 + 5 = 50, written in the box in green |
| G3 Check 6 "4 hundreds = □" (`pre-1`) | 2 steps, small pieces, no counting | 5 steps: one big style-A flat per Next, stacked, 100, 200, 300, 400 with the chart and the running total; 400 written in the box |
| G3 I Do 1 "Count the candies" (`ido-0`) | 4 steps; the chart showed 3, 6, 4 (the answer) from step 1; the card's jars only as a thumbnail, generic grey and gold pieces; □ by "is" | 11 steps on the card's own jars: the 3 hundreds one by one, the tens (the first two one by one, then the rest together), the ones one by one; the chart and total grow; 364 only at the end, written in the slide's own box |

Files: `shots/before-g3-<problem>-stepN.png` and `shots/after-g3-<problem>-stepN.png`.

## Picture sheets

`sheets/steps-<grade>.png`: for each grade, every step of one sample problem for each kind of Steps picture (number
line, sequence, base-ten, the card's own picture, groups, chips, column, bar, clock, coins, and so on), with the step
words under each.

## How to run

    python3 -m http.server 9041                                   # at the repo root
    node handoff/steps-audit/tools/audit.js 9041 after.jsonl 3 "$(cat sample.re)"    # one lesson regex, or none for all
    BEFORE=<dir with main's probsteps.js and probsteps.css> node handoff/steps-audit/tools/audit.js 9041 before.jsonl 3 ...
    node handoff/steps-audit/tools/recheck.js after.jsonl ar.jsonl sample.txt      # the hits again with checks.js
    python3 handoff/steps-audit/tools/report.py br.jsonl ar.jsonl <outdir>          # counts.md and hits.csv

`mksample.py` writes the sample (every 6th lesson per grade plus Tim's lessons); `picksheet.py`, `sheets.js` and
`montage.py` make the picture sheets.
