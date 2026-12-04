# Picture audit: summary (all grades)

Report only, 4 Dec 2026. Nothing in the site was changed. Branch `picture-audit-all`.

Every problem picture in PK4 to Grade 5 was looked at by eye: assessments and keys first, then every lesson's slides (answers shown, 1366 x 768), student sheet, Extra Practice page and No-writing cards. Each grade's full report is on its own branch (`picture-audit-<grade>`, file `handoff/picture-audit/<GRADE>.md`); each row there names the file, the place, the fault, a suggested fix and a severity.

**Severity:** wrong = the count or answer is wrong; misleading = a child or teacher would be confused; cosmetic = looks off but does not change the answer.

## Where each grade stands

| Grade | Branch | Assessments and keys | Lessons checked | Notes |
|---|---|---|---|---|
| PK4 | picture-audit-pk4 | done | 110 of 110 | No-writing pop-ups opened in the first 73 lessons only |
| K | picture-audit-k | done | 119 of 119 | 8 reviewers; one combined checked list in section 3 |
| Grade 1 | picture-audit-g1 | done | 128 of 128 | No-writing boards opened in the first 29 lessons only; counts below are lesson rows (assessment faults are notes in the report) |
| Grade 2 | picture-audit-g2 | done | 149 of 149 | No-writing boards in the second pass checked from their board data |
| Grade 3 | picture-audit-g3 | done | 144 of 144 | Two sessions shared the lessons; no drawn hands in G3 |
| Grade 4 | picture-audit-g4 | done | 150 of 150 | No drawn hands in G4 |
| Grade 5 | picture-audit-g5 | done | 135 of 135 | No drawn hands in G5 |

## Counts by grade and severity

Counts are report rows. One row can cover the same fault on several slides, the sheet and Extra Practice, or a pattern across a whole lesson.

| Grade | Wrong | Misleading | Cosmetic | All |
|---|---|---|---|---|
| PK4 | 18 | 195 | 240 | 453 |
| K | 8 | 109 | 461 | 578 |
| Grade 1 (lessons) | 9 | 258 | 351 | 618 |
| Grade 2 | 11 | 235 | 438 | 684 |
| Grade 3 | 12 | 243 | 267 | 522 |
| Grade 4 | 11 | 117 | 257 | 385 |
| Grade 5 | 11 | 153 | 142 | 306 |
| **All grades** | **80** | **1,310** | **2,156** | **3,546** | |

## Counts by grade and fault type

Each grade used slightly different fault names. They are grouped here into Tim's four faults plus four others. Notes: K counts "too small" under count; G4 counts "too small" under unfinished; G1 and G3 count "picture not matching the words" under details.

| Fault type | PK4 | K | G1 | G2 | G3 | G4 | G5 | All |
|---|---|---|---|---|---|---|---|---|
| 1. Wrong or unclear count | 36 | 72 | 4 | 7 | 12 | 6 | 3 | 140 |
| 2. Picture looks unfinished or missing | 48 | 25 | 94 | 62 | 25 | 64 | 3 | 321 |
| 3. Details or answer do not match | 70 | 37 | 81 | 109 | 41 | 11 | 24 | 373 |
| 4. Cut off, overlapping or layout | 129 | 345 | 240 | 206 | 196 | 80 | 104 | 1,300 |
| Answer box or choices (missing, not matching, run together, stacked) | 17 | 64 | 74 | 188 | 149 | 112 | 106 | 710 |
| Picture not matching the words | 113 | 35 | 0 | 53 | 0 | 52 | 31 | 284 |
| Too small or unclear to read | 26 | 0 | 86 | 59 | 71 | 0 | 34 | 276 |
| Other (wording, picture gives the answer, key format) | 14 | 0 | 39 | 0 | 28 | 60 | 1 | 142 |
| **All** | **453** | **578** | **618** | **684** | **522** | **385** | **306** | **3,546** |

## Patterns that repeat in every grade (fix once, in shared code)

These faults come from shared templates or generators, so one fix clears hundreds of rows. Most grades logged them once as "global" rows; where they hide part of a problem, the slide is also listed.

1. **Green answer box covers the problem on slides.** With answers shown, the box pinned to the bottom of the slide sits on the last line, the answer frame, the choices or the picture (all grades; G5 Appendix B lists the slides). Recommendation: give it its own row under the problem.
2. **< and > lost on slides.** Slides print the code "&lt;" / "&gt;" instead of the sign (K, G1, G3, G5: 11 lessons in G5 alone), or drop the sign so the prompt reads "Write or =." and the "<" choice is missing (G1, G3, G4, G5). This is a wrong answer on screen. Recommendation: fix the escaping once in the slide generator, then search every grade.
3. **Fractions lose their bar on slides.** "1 2 of 84" reads as twelve; "1 4 = 0.25" reads as a false statement (G2, G3, G4, G5). The sheets are right. Recommendation: use the sheet's fraction drawing on slides.
4. **Slide choices printed as one plain line.** "10 0" reads as 100, "3 kg 2,800 g" reads as one mass, "435 348 438 84" reads as one number (all grades). Recommendation: lettered choice boxes (Tim's option 5) on slides as on paper.
5. **Answer boxes.** One wide box instead of digit boxes; no answer box at all on many word problems and computation cards (squared work grid only); box shapes that give the answer away (prime or not, ordering lists) or invite a wrong answer (digit boxes for a <, > or = sign). This is Tim's pending digit-box change.
6. **Keys** show the answer in a red pill that covers boxes, labels or choices, instead of red digits in the boxes (pending Tim's key decision).
7. **Pictures drawn too small on paper.** Rulers, scales, clocks, jugs, coordinate grids and protractors 1 to 5 cm wide in a full card, with labels about 1 mm (G1, G2, G3, G5). Recommendation: a generator rule that a picture fills most of its card.
8. **Half symbols in pictograms drawn as whole symbols** (G1, G2), so the count is wrong.

## Hands

Drawn hands appear only in PK4, K and a few G1 lessons. Counts are right almost everywhere, but:
- PK4 `pk-represent-9-and-10`: the new-style hands count the thumb (not Tim's finger order).
- K `k-count-in-5s`: the thumb is a small stub, so a 5 hand reads as 4. K `k-make-doubles`: hands with no thumb and countable finger stubs.
- Only the light skin tone is used anywhere; no brown or dark brown hands yet. G2 to G5 have no drawn hands.

## Questions for Tim (with recommendations)

1. Fix the 8 shared patterns above once, in the shared slide and sheet code, before the per-lesson rows? **Recommended: yes**, starting with 2 and 3 (they make answers wrong on screen) and then 1 and 4.
2. Fix the "wrong" rows (80 in all) as the first small batch, before the sample of about 10 per grade? **Recommended: yes**, most are quick fixes.
3. Use the example pictures below as the "about 10 per grade" sample for before and after? **Recommended: yes.**
4. Content questions found on the way (not picture faults): the "us-dollars-cents" lessons use QR and dh (G1, G3): recommended rename the lessons, keep QR and dh. `g1-measure-in-centimetres` measures with cubes only: recommended keep it as the cubes step and add a ruler lesson. `g2-record-the-measurement-data-in-a-table` has a "Length (cm)" table in an inches lesson: recommended change to inches. Each grade's STATUS.md has the rest of its questions.

## Example faults (about 10 per grade)

Crops from the real screenshots, in `handoff/picture-audit/examples/<grade>/`. Each list also has a README with the fault type.


### PK4 ([list](examples/pk4/README.md))

| Picture | Where | Severity | What is wrong |
|---|---|---|---|
| [01-sort-cards-leaf-colors.png](examples/pk4/01-sort-cards-leaf-colors.png) | pk-sort-objects-to-a-type / cards.html, No-writing cards "brown leaf", "red leaf" | wrong | Both the "brown leaf" and "red leaf" cards show a green leaf, so a color sort with the cards gives the wrong groups |
| [02-subitise-cards-one-dot.png](examples/pk4/02-subitise-cards-one-dot.png) | pk-subitise-1-2-and-3 / cards.html, No-writing cards | wrong | "2 dots", "3 dots" and "1 dot" cards all show one dot |
| [03-talk-time-toast-answer.png](examples/pk4/03-talk-time-toast-answer.png) | pk-talk-about-time / index.html, slide 12 (We Do 4) | wrong | Answer says "the light toast (middle)" but the light toast is on the left |
| [04-represent-9-10-thumb-hands.png](examples/pk4/04-represent-9-10-thumb-hands.png) | pk-represent-9-and-10 / sheet.html, Check B | misleading | New-style hand counts the thumb (3 = index, middle and thumb), not Tim's finger order; without the thumb the total is 7, not 8 |
| [05-select-shapes-cars-swapped.png](examples/pk4/05-select-shapes-cars-swapped.png) | pk-select-shapes-for-a-purpose / sheet.html, Warm-up 2 | misleading | "3 cars are parked. 2 more come." but 2 cars are coming and 3 are parked: numbers swapped |
| [06-rotate-shapes-sail.png](examples/pk4/06-rotate-shapes-sail.png) | pk-rotate-shapes / index.html, slide 10 (We Do 2) | misleading | Answer says the long side faces the mast, but the sail space has its short side on the mast |
| [07-complex-patterns-dinosaur.png](examples/pk4/07-complex-patterns-dinosaur.png) | pk-identify-more-complex-patterns / index.html, slide 11 (We Do 3) | misleading | Words say "stomp, dinosaur, dinosaur, stomp"; cards show stamp, clap, clap, stamp |
| [08-maps-models-overlap.png](examples/pk4/08-maps-models-overlap.png) | pk-represent-maps-with-models / sheet.html, You Do 1, You Do 2 | misleading | Models squeeze tree, pond and house on top of each other, so "same places as the map" is hard to judge |
| [09-manipulate-shapes-triangle-fit.png](examples/pk4/09-manipulate-shapes-triangle-fit.png) | pk-manipulate-shapes / sheet.html, Exit 1 | misleading | "Circle the shape that fits the space": the triangle choice is much smaller than the gap |
| [10-arrangements-10-answer-covers-dot.png](examples/pk4/10-arrangements-10-answer-covers-dot.png) | pk-make-arrangements-of-10 / index.html, slide 12 (We Do 4) | cosmetic | Answer box covers the bottom dot of the triangle of 10, so it shows 9 |
| [11-assessment-plate-3-dots-hand-2.png](examples/pk4/11-assessment-plate-3-dots-hand-2.png) | lessons/tests/pk-numbers-4-5 / PK_CC_3-essential-post-3, assessment item 3 | wrong | Plate has a line of 3 dots but the hand and key say 2, so the plate has no match |
| [12-assessment-empty-circles-count.png](examples/pk4/12-assessment-empty-circles-count.png) | lessons/tests/pk-addition-subtraction / PK_OA_1-essential-post-6, assessment item 6 | misleading | "Count the empty circles": 2 dashed (taken away) plus 2 plain empty cells, so a child can count 4 |

### K ([list](examples/k/README.md))

| Picture | Where | Severity | What is wrong |
|---|---|---|---|
| [01-plus-instead-of-equals.png](examples/k/01-plus-instead-of-equals.png) | k-compose-shapes-from-smaller-shapes / index.html, slide 06 Let's learn | misleading | "triangle + triangle + square": the second sign should be "=" |
| [02-five-hand-reads-as-four.png](examples/k/02-five-hand-reads-as-four.png) | k-count-in-5s / index.html, slide 07 I Do 1 | misleading | Each "5 fingers" hand has 4 fingers and a thumb stub folded low, so it looks like 4 |
| [03-stopwatch-labels-cut.png](examples/k/03-stopwatch-labels-cut.png) | k-hours-minutes-and-seconds / index.html, slide 19 Extra Practice 4 | cosmetic | The "m" and "s" labels are cut in half by the bottom of the display window |
| [04-next-3-numbers-track.png](examples/k/04-next-3-numbers-track.png) | k-count-from-50-to-100 / sheet.html, page 3 You Do 1 | misleading | "Counts forwards from 50. Write the next 3 numbers" but 50, 51, 52 are already printed |
| [05-choices-run-together-10-0.png](examples/k/05-choices-run-together-10-0.png) | k-count-in-10s / index.html, slide 10 We Do 3 | misleading | Plain-text choices "... 20 45 10 0": the 2 answers "10 0" read as 100 |
| [06-answer-shows-lt-code.png](examples/k/06-answer-shows-lt-code.png) | k-less-than-greater-than-equal-to / index.html, slide 10 We Do 1 | wrong | The answer pill shows "7 &lt; 9" (raw code) instead of "7 < 9" on every comparison slide |
| [07-hands-no-thumb-stubs.png](examples/k/07-hands-no-thumb-stubs.png) | k-make-doubles / index.html, slide 04 Check C | misleading | Hands with no thumb; folded fingers drawn as stubs that can be counted |
| [08-coins-missing-to-circle.png](examples/k/08-coins-missing-to-circle.png) | k-unitising / index.html, slide 09 We Do 1 | misleading | "Circle the coin with the same value" but no coins are drawn on the slide |
| [09-assessment-car-arrow-away-from-dot.png](examples/k/09-assessment-car-arrow-away-from-dot.png) | tests/k-position-and-direction / K_G_3-essential-post-4, cut-out | misleading | The car's arrow points left, away from the dot on its right (from section 1) |
| [10-assessment-two-glasses-nearly-full.png](examples/k/10-assessment-two-glasses-nearly-full.png) | tests/k-mass-and-volume / K_MD_2-standard-post-4, cut-out | misleading | Glasses A and B both look nearly full (key B) (from section 1) |

### Grade 1 ([list](examples/g1/README.md))

| Picture | Where | Severity | What is wrong |
|---|---|---|---|
| [01-pictogram-half-symbol.png](examples/g1/01-pictogram-half-symbol.png) | g1-interpret-pictograms-2-5-and-10 / slides, Extra 2 (golf) | wrong | The half symbol (5 children) is drawn as a whole circle with a line, so golf reads 20, but the answer is 15. |
| [02-compare-less-than-sign-missing.png](examples/g1/02-compare-less-than-sign-missing.png) | g1-the-5-and-10-times-tables / slides, We Do 3 (6 × 5 ? 6 × 10) | wrong | Prompt says "Circle or =" and the choices are only "> =": the "<" sign is lost, so the right answer cannot be circled. Same in g1-the-5-times-table. |
| [03-turn-arc-past-half.png](examples/g1/03-turn-arc-past-half.png) | g1-shape-patterns-with-turns / slides and sheet, Check A (quarter or half turn?) | misleading | The turn arc runs past the bottom of the circle, so it shows more than a half turn; keyed "half". |
| [04-two-quarter-turns-shows-one.png](examples/g1/04-two-quarter-turns-shows-one.png) | g1-describe-movement-and-turns / slides, Extra 7 (2 quarter turns left make a half turn) | misleading | Each Before / After pair shows only one quarter turn, not two. |
| [05-symmetry-lines-predrawn.png](examples/g1/05-symmetry-lines-predrawn.png) | g1-lines-of-symmetry-on-shapes / sheet p3, I Do 2 (find the shapes with a vertical line of symmetry) | misleading | The red symmetry lines are already printed on the answer shapes B and C. |
| [06-scales-too-small.png](examples/g1/06-scales-too-small.png) | g1-four-operations-with-mass / sheet p2, I Do 1, I Do 2 (read the scales) | misleading | Scales about 1.2 cm across with 3 px numbers; the pointer cannot be read on paper. |
| [07-lines-hidden-by-answer.png](examples/g1/07-lines-hidden-by-answer.png) | g1-multiplication-sentences / slides, We Do 3 (2 × 5 and 5 × 2) | misleading | The two number sentences are fully hidden behind the answer box, so "10 · 10" has nothing to refer to. |
| [08-38-not-on-grid.png](examples/g1/08-38-not-on-grid.png) | g1-odd-and-even-numbers / slides and sheet, I Do 3 (Is 38 odd or even?) | misleading | The shaded grid stops at 30, so 38 cannot be found on it. |
| [09-garbled-less-than.png](examples/g1/09-garbled-less-than.png) | g1-order-objects-and-numbers / slides, I Do 3 answer | misleading | The answer prints "45 &lt; 47 &lt; 49" (code) instead of the < sign. |
| [10-choices-run-together.png](examples/g1/10-choices-run-together.png) | g1-bonds-to-100-tens / slides, We Do 4 (Which is NOT a bond to 100?) | misleading | "30 + 70 60 + 40 20 + 90" on one line reads as one long sum; no choice boxes. |
| [11-sign-plus-not-equals.png](examples/g1/11-sign-plus-not-equals.png) | g1-compose-and-recompose-shapes / slides, Let's learn | misleading | "half circle + half circle + circle": the second sign should be "=". |
| [12-cube-card-flat-square.png](examples/g1/12-cube-card-flat-square.png) | g1-recognise-2d-and-3d-shapes / No-writing cards, "cube" card | misleading | The cube card shows a flat red square (a 2D shape) in a 2D and 3D lesson. |
| [13-assessment-pictogram-sentence.png](examples/g1/13-assessment-pictogram-sentence.png) | rung-statistics-data-g1 / post Q7, Tiny: 3 more chose yellow than green | wrong | The pictogram shows 6 yellow and 1 green (5 more), but the sentence is "5 − 1" and the key says 4 more. |
| [14-assessment-star-below-grid.png](examples/g1/14-assessment-star-below-grid.png) | g1-position-and-direction / standard-pre Q3, How many squares down? | wrong | The star is drawn below the grid, outside any square; keyed 4, a child counting squares gets 3. |

### Grade 2 ([list](examples/g2/README.md))

| Picture | Where | Severity | What is wrong |
|---|---|---|---|
| [01-half-star-drawn-whole.png](examples/g2/01-half-star-drawn-whole.png) | g2-interpret-pictograms / index.html, slide 16 (and slides 6 to 15) | wrong | The "half star" (5 ice creams) is drawn as a whole star with a thin line, so a child counts 20 and 30 where the answer says 15 and 25. |
| [02-fraction-bar-lost-on-slide.png](examples/g2/02-fraction-bar-lost-on-slide.png) | g2-unit-fractions-of-a-set-of-objects / index.html, slide 9 (and 9 more slides) | misleading | "1/2 of 84" is printed "1 2 of 84", with no fraction bar, so it reads as twelve. |
| [03-ruler-numbers-crammed.png](examples/g2/03-ruler-numbers-crammed.png) | g2-measure-and-estimate-in-inches-and-feet / index.html, slide 9 (also sheet p3) | misleading | On the 1-foot ruler "10 11 12" run together, "12" is cut by the ruler end and "inches" sits on the numerals. |
| [04-same-picture-drawn-twice.png](examples/g2/04-same-picture-drawn-twice.png) | g2-subtract-two-numbers-no-exchange / sheet.html, sheet p2 I Do 1 | misleading | The place value chart and column frame for one problem (438 - 325) are drawn twice side by side, each tiny. |
| [05-mm-gaps-labeled-1.png](examples/g2/05-mm-gaps-labeled-1.png) | g2-measure-in-millimetres / index.html, slide 6 (also slide 16, sheet exit ticket) | misleading | Each millimeter gap is labeled "1", so the row reads "1 1 1 1 1 1 1 1 1 1" with no unit. |
| [06-tiny-measuring-jugs.png](examples/g2/06-tiny-measuring-jugs.png) | g2-measure-capacity-and-volume-in-millilitres / sheet.html, sheet p4 We Do 1 to 3 | misleading | Measuring jugs about 2 cm tall with labels about 1 mm; the intervals cannot be counted on paper. |
| [07-no-answer-box.png](examples/g2/07-no-answer-box.png) | g2-multiply-a-2-digit-number-by-a-1-digit-number-with-exchange / sheet.html, sheet p5 Exit 2 | misleading | "45 x 3 =" on the exit ticket has no answer box and no work space. |
| [08-answer-banner-hides-sentences.png](examples/g2/08-answer-banner-hides-sentences.png) | g2-understand-the-denominators-of-unit-fractions / index.html, slide 7 | cosmetic | "Complete the sentences": the green Answer box covers the sentence frames, so no sentences are visible. |
| [09-cm-table-in-inches-lesson.png](examples/g2/09-cm-table-in-inches-lesson.png) | g2-record-the-measurement-data-in-a-table / sheet.html, sheet p3 We Do 1 | misleading | In an inches lesson the table is headed "Length (cm)" while the next table and the ruler use inches. |
| [10-clock-cards-hands-same-length.png](examples/g2/10-clock-cards-hands-same-length.png) | g2-tell-the-time-to-the-minute / cards.html, cards p1 and p2 | misleading | Clock cards draw both hands almost the same length, so "22 past 4", "23 past 4" and "24 past 4" cannot be told apart. |
| [11-card-a-half-split.png](examples/g2/11-card-a-half-split.png) | g2-understand-the-whole / cards.html, cards p1 | misleading | The answer "a half" is split over two cards; one card shows only the letter "a". |
| [12-assessment-arrow-b-missing.png](examples/g2/12-assessment-arrow-b-missing.png) | tests/rung-measurement-g2 / paper, RUNG_measurement_G2-rung-pre-2 | wrong | Asks for A and B, but arrow B is not drawn and the scale stops at 20 mm (key says B = 33 mm). From the earlier assessment pass. |
| [13-assessment-hundreds-group-of-4.png](examples/g2/13-assessment-hundreds-group-of-4.png) | tests/g2-addition-and-subtraction / paper, G2_NBT_2-essential-pre-2 | wrong | 351 + 300: the dashed "300 more" group circles 4 hundreds, not 3. From the earlier assessment pass. |

### Grade 3 ([list](examples/g3/README.md))

| Picture | Where | Severity | What is wrong |
|---|---|---|---|
| [01-mixed-number-bars-wrong-count.png](examples/g3/01-mixed-number-bars-wrong-count.png) | g3-compare-and-order-mixed-numbers / index.html (also sheet p3), slide 10, We Do 1 | wrong | 3 2/5 is drawn as 3 full bars of fifths (that is 3); the 4th bar with 2 fifths shaded is missing. |
| [02-less-than-sign-prints-as-code.png](examples/g3/02-less-than-sign-prints-as-code.png) | g3-compare-decimals / index.html, slide 8, I Do 2 (and most answers) | misleading | The answer shows "&lt;" and "&gt;" as code instead of the < and > signs. |
| [03-perimeter-question-mark-wrong-step.png](examples/g3/03-perimeter-question-mark-wrong-step.png) | g3-calculate-the-perimeter-of-rectilinear-shapes / index.html, slide 4, Check C | misleading | The prompt asks for the top step (10 − 7), which is already labeled 3 cm; the "?" sits on a different side. |
| [04-line-graph-table-rows-hidden.png](examples/g3/04-line-graph-table-rows-hidden.png) | g3-draw-line-graphs / index.html, slide 8, I Do 2 | misleading | Table rows for hours 5 and 6 and the bottom of the graph are hidden behind the answer pill. |
| [05-fact-family-lines-cut-off.png](examples/g3/05-fact-family-lines-cut-off.png) | g3-checking-strategies / index.html, slide 7, I Do 1 | misleading | "Write the fact family" needs 4 lines; only the first shows, the rest are under the pill and below the slide edge. |
| [06-run-together-choices.png](examples/g3/06-run-together-choices.png) | g3-divide-a-number-by-1-and-itself / index.html, slide 11, We Do 2 | misleading | Four divisions to circle are one line of plain text with no boxes, so they run together. |
| [07-area-answer-frame-under-pill.png](examples/g3/07-area-answer-frame-under-pill.png) | g3-area-as-multiplication / index.html, slide 10, We Do 1 | misleading | The answer frame "[ ] rows of [ ] squares = [ ] square units" is split around the answer pill. |
| [08-place-value-counters-too-small.png](examples/g3/08-place-value-counters-too-small.png) | g3-compare-numbers-to-10000 / sheet.html, sheet p2, I Do 1 | misleading | The 1,000 and 100 counters are about 8 px with unreadable labels, so the child cannot count them. |
| [09-speech-bubbles-too-small.png](examples/g3/09-speech-bubbles-too-small.png) | g3-efficient-multiplication / sheet.html, sheet p5, You Do 3 and 4 | misleading | Ron's, Amir's and Jack's methods are printed in a tiny font the child must read to answer. |
| [10-word-problem-no-answer-box.png](examples/g3/10-word-problem-no-answer-box.png) | g3-divide-by-100 / extra.html, extra p1, Q2 | misleading | Two-step gem problem has only a grid, no answer lines or "gems" box. |
| [11-assessment-strawberry-plates.png](examples/g3/11-assessment-strawberry-plates.png) | tests/g3-multiplication-and-division-b / paper G3_OA_2-standard-post-1, assessment item 1 | misleading | 7 plates of 1 strawberry: the 7th plate wraps alone onto a second row, so it reads as 6 + 1. |
| [12-place-value-chart-wrong-headings.png](examples/g3/12-place-value-chart-wrong-headings.png) | g3-equivalent-fraction-families / index.html (also sheet p1), slides 2 and 3, Warm-up 4 | wrong | "5 hundreds, 2 tens, 4 ones" sits in a chart headed Th H T, so the chart shows 5,240 while the answer is 524. |
| [13-l-shape-not-to-scale.png](examples/g3/13-l-shape-not-to-scale.png) | g3-find-missing-lengths-in-rectilinear-shapes / index.html (also extra p1 Q1), slide 13, We Do 4 | misleading | The L shape is not drawn to its labels: the 8 cm top looks the same as the 2 cm step, and the 2 cm side is drawn taller than the 4 cm side. |

### Grade 4 ([list](examples/g4/README.md))

| Picture | Where | Severity | What is wrong |
|---|---|---|---|
| [01-straight-line-135-on-acute.png](examples/g4/01-straight-line-135-on-acute.png) | g4-calculate-angles-on-a-straight-line / index.html s10 (also sheet p3), We Do 1 | wrong | 135° is printed in the 45° angle and a sits over the 135° angle; the answer says a = 45°. |
| [02-tenths-flat-fractions.png](examples/g4/02-tenths-flat-fractions.png) | g4-equivalent-fractions-and-decimals-tenths / index.html s13 and s15, Exit 1 and 2, Extra 2 | wrong | Fractions print with no bar: "3 10 = [ ]", "2 7 10 = [ ]", and choices "7 10 7 tenths 0.07 7 100" run together. |
| [03-60-degrees-drawn-as-30.png](examples/g4/03-60-degrees-drawn-as-30.png) | g4-lengths-and-angles-in-shapes / sheet.html p4, You Do 1 | misleading | The angle labeled 60° is drawn at about 30°, and one arc covers the whole corner for both a and 60°. |
| [04-prime-box-count-gives-answer.png](examples/g4/04-prime-box-count-gives-answer.png) | g4-prime-numbers / sheet.html p4 (also p1, p2, p5), You Do 1 and 2 | misleading | 7 gets 2 factor boxes and 14 gets 4, so the box count tells whether the number is prime; Yes/No buttons sit on the boxes. |
| [05-lost-symbols-write-blank.png](examples/g4/05-lost-symbols-write-blank.png) | g4-compare-and-order-negative-numbers / index.html s07 (also s08, s10, s14 to s16), I Do 1 | misleading | The prompt reads "Compare −7 and −4. Write ." because "< or >" was stripped; same in compare-calculations, compare-volume, cube-numbers. |
| [06-choices-read-as-one-mass.png](examples/g4/06-choices-read-as-one-mass.png) | g4-kilograms-and-kilometres / index.html s12, We Do 3 | misleading | The two choices print as one line "3 kg 2,800 g", which reads as a single mass, so there is nothing to compare. |
| [07-grid-hidden-under-fill.png](examples/g4/07-grid-hidden-under-fill.png) | g4-perimeter-of-rectilinear-shapes / index.html s07 (also s10, sheet p2 to p4), I Do 1 | misleading | "1 square = 1 cm" but the fill hides the grid inside the L-shape and the grid outside is ragged, so the sides cannot be counted. |
| [08-answer-banner-covers-answer-line.png](examples/g4/08-answer-banner-covers-answer-line.png) | g4-multi-step-word-problems-divide-and-interpret-the-remainder / index.html s08, I Do 2 | cosmetic | The green answer banner sits on top of the "Answer: [ ] full boxes" line (global pass 2 row; seen on many slides). |
| [09-line-plot-too-small.png](examples/g4/09-line-plot-too-small.png) | g4-line-plots-with-fractions / index.html s10 (also s07, s11, s16, s20, sheet We Do 2), We Do 1 | misleading | The line plot and data table are drawn at a third of the slide; the mixed-number tick labels run together. |
| [10-order-box-shapes-give-answer.png](examples/g4/10-order-box-shapes-give-answer.png) | g4-compare-and-order-numbers-to-1000000 / sheet.html p3, We Do 3 | misleading | Only the last slot has 4 digit boxes, so 4,923 must go last; the list also wraps onto two lines. |
| [11-rung-add-sub-label-cut-off.png](examples/g4/11-rung-add-sub-label-cut-off.png) | lessons/tests/rung-addition-subtraction-g4 / paper, rung-pre-5 (assessment, pass 1), Find the missing part | wrong | The known part's label prints as "3,26" (should be 3,265), so the item cannot be solved as printed. |
| [12-MEA-G4-A1-shows-PK4-item.png](examples/g4/12-MEA-G4-A1-shows-PK4-item.png) | lessons/tests/strand-measurement / paper, MEA-G4-A1 (assessment, pass 1), G4 cut-out | wrong | The G4 cut-out shows the PK4 item "Choose the bigger ball" instead of the G4 area item. |

### Grade 5 ([list](examples/g5/README.md))

| Picture | Where | Severity | What is wrong |
|---|---|---|---|
| [01-function-machine-undo-arrow.png](examples/g5/01-function-machine-undo-arrow.png) | g5-1-step-function-machines / index.html, slide 9 | misleading | The red "work backwards" arrow ends on the operation box; the undo path never reaches the Input box. |
| [02-answer-shows-gt-code.png](examples/g5/02-answer-shows-gt-code.png) | g5-compare-and-order-any-integers / index.html, slide 8 | wrong | The answer pill prints the code "&gt;" instead of the sign >. Same in 11 lessons. |
| [03-missing-less-than-choice.png](examples/g5/03-missing-less-than-choice.png) | g5-convert-customary-units-of-length-inches-feet-yards-miles / index.html, slide 17 | wrong | "Circle >, < or =" shows only "> =": the answer choice < is missing. |
| [04-fractions-lose-their-bar.png](examples/g5/04-fractions-lose-their-bar.png) | g5-decimal-and-fraction-equivalents / index.html, slide 18 | wrong | Fractions print without their bar: "a) 3 4 b) 75 100 c) 7 5" (read as 34, 75100, 75). |
| [05-5020000-two-zeros.png](examples/g5/05-5020000-two-zeros.png) | g5-numbers-to-10000000 / index.html, slide 17 | wrong | "Explain why 5,020,000 needs 2 zeros between the 5 and the 2": it has only one. |
| [06-l-shape-stacked-labels.png](examples/g5/06-l-shape-stacked-labels.png) | g5-area-and-perimeter / index.html, slide 8 | misleading | The two notch labels on the L-shape are stacked at the inner corner, so you can't tell which edge each names. |
| [07-machines-cut-off.png](examples/g5/07-machines-cut-off.png) | g5-2-step-function-machines / index.html, slide 12 | misleading | The second machine runs off the slide and the answer pill covers it. |
| [08-statements-run-together.png](examples/g5/08-statements-run-together.png) | g5-add-or-multiply / index.html, slide 13 | misleading | The four statements to circle run together as one paragraph. |
| [09-tiny-coordinate-grid.png](examples/g5/09-tiny-coordinate-grid.png) | g5-add-and-subtract-simple-fractions / index.html, slide 2 | misleading | Warm-up coordinate grid is tiny (point C can't be read) and the tag sits on the question text. |
| [10-kim-boxes-lead-to-wrong-answer.png](examples/g5/10-kim-boxes-lead-to-wrong-answer.png) | g5-multiply-by-10-100-and-1000 / sheet.html, page 5, You Do 6 | wrong | The boxes [ ][ ].[ ] fit Kim's wrong 28.6; the right answer 2,860 needs 4 digit boxes. |
| [11-digit-boxes-for-a-sign.png](examples/g5/11-digit-boxes-for-a-sign.png) | g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number / extra.html, Q1 | wrong | "Write <, > or =" gives a row of digit boxes with a comma instead of one sign box. |
| [12-assessment-measurement-wrong-picture.png](examples/g5/12-assessment-measurement-wrong-picture.png) | lessons/tests/strand-measurement / paper, MEA-G5-A1 | wrong | The G5 Measurement cut-out shows the PK item picture. |
| [13-assessment-split-prism-broken.png](examples/g5/13-assessment-split-prism-broken.png) | lessons/tests/g5-area-perimeter-and-volume / paper, G5_MD_2-standard-post-7 | misleading | The lower block's top face is painted over the upper block, so the solid looks cut off. |
| [14-assessment-protractor-overlap.png](examples/g5/14-assessment-protractor-overlap.png) | lessons/tests/g5-shape / paper, G5_G_1-standard-post-1 | misleading | Protractor numbers run together and the red arm crosses the number it points to. |
