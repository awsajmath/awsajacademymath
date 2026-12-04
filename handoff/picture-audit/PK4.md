# Picture audit: PK4
Report only, 4 Dec 2026. Nothing in the site was changed. Branch `picture-audit-pk4`.

**Scope**
- Assessments and keys first: every PK cut-out in `lessons/tests/pk-*/paper/`, `lessons/tests/rung-*-pk/paper/` and the PK items in `lessons/tests/strand-*/paper/` (680 PNGs, 476 unique pictures after removing exact duplicates; duplicates are noted as "+n same"). Key papers were checked for the items with faults.
- Then all 110 `lessons/pk-*` lessons: `sheet.html`, `extra.html`, `cards.html` (screenshotted as printed pages), every slide of `index.html` (final reveal state, so answers show) and the first card of every No-writing access pop-up.

**Method:** the repo was served locally and every page was screenshotted with Playwright, then every picture was looked at by eye on contact sheets. Item data (`items.json`) was used to check keys where a picture looked wrong. Faults already listed in `handoff/mockups/audit/REPORT.md` (PK position answers F3, "fingers or number cards", UK words, "test" wording) are not repeated.

**Severity:** wrong = the count or answer is wrong; misleading = a child or teacher would be confused; cosmetic = looks off but does not change the answer.

**Second pass (4 Dec, the 37 lessons from pk-find-a-balance on):** every slide (all answers revealed), sheet, Extra Practice and cards page was screenshotted and checked by eye on contact sheets; "Images viewed" for these lessons counts single screenshots (slides after the title, plus printed pages). No-writing pop-ups were not opened in this pass, so "np slide" faults come only from the first pass. Faults that repeat in every lesson (the Exit ticket answer box over the tick line) are logged once as a global row.

**Limits:** No-writing pop-ups with several tabs (1, 2, 3, 4) were captured on the first tab only. Slides were captured in their final reveal state.

## Totals

| Severity | Count |
|---|---|
| wrong | 18 |
| misleading | 195 |
| cosmetic | 240 |
| all | 453 |

## Counts by fault type

Whole grade (assessments and lessons). Fault types as in the plan; rows that the first pass typed only by a short word are grouped under the closest type.

| Fault type | wrong | misleading | cosmetic | all |
|---|---|---|---|---|
| 1 wrong or unclear count | 16 | 18 | 2 | 36 |
| 2 picture looks unfinished | 0 | 6 | 42 | 48 |
| 3 details don't match | 2 | 34 | 34 | 70 |
| 4 cut off or overlapping | 0 | 18 | 111 | 129 |
| 5 answer box missing or wrong | 0 | 8 | 9 | 17 |
| 6 picture not matching words | 0 | 95 | 18 | 113 |
| too small | 0 | 4 | 12 | 16 |
| unclear picture | 0 | 6 | 4 | 10 |
| words (wording, inner numbering) | 0 | 6 | 8 | 14 |

## Counts per assessment unit

| Unit folder | wrong | misleading | cosmetic |
|---|---|---|---|
| lessons/tests (all PK unit and rung keys) | 0 | 1 | 0 |
| lessons/tests/pk-3-d-shapes-patterns | 0 | 3 | 3 |
| lessons/tests/pk-3-d-shapes-patterns (essential and priority post) | 0 | 0 | 1 |
| lessons/tests/pk-addition-subtraction | 0 | 1 | 0 |
| lessons/tests/pk-circles-triangles-position | 0 | 0 | 2 |
| lessons/tests/pk-compare-size-mass-capacity-patterns | 0 | 0 | 2 |
| lessons/tests/pk-compose-decompose-shapes | 0 | 2 | 2 |
| lessons/tests/pk-length-height-time | 0 | 1 | 1 |
| lessons/tests/pk-mass-capacity | 0 | 2 | 2 |
| lessons/tests/pk-match-sort-compare | 0 | 1 | 0 |
| lessons/tests/pk-numbers-0-to-5 | 0 | 1 | 0 |
| lessons/tests/pk-numbers-1-2-3 | 0 | 1 | 1 |
| lessons/tests/pk-numbers-4-5 | 2 | 2 | 0 |
| lessons/tests/pk-numbers-6-7-8-doubles | 0 | 1 | 1 |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | 0 | 0 | 2 |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond | 0 | 1 | 1 |
| lessons/tests/pk-patterns-position-maps | 0 | 4 | 6 |
| lessons/tests/pk-sharing-grouping-doubles | 0 | 4 | 1 |
| lessons/tests/rung-addition-subtraction-pk | 0 | 2 | 2 |
| lessons/tests/rung-measurement-pk | 0 | 0 | 2 |
| lessons/tests/rung-multiplication-division-operations-pk | 0 | 2 | 0 |
| lessons/tests/strand-addition-subtraction | 0 | 1 | 1 |
| lessons/tests/strand-counting-place-value | 0 | 0 | 1 |
| lessons/tests/strand-fractions-decimals-percentages | 0 | 1 | 0 |
| lessons/tests/strand-measurement | 0 | 0 | 2 |
| lessons/tests/strand-multiplication-division-operations | 0 | 1 | 1 |
| lessons/tests/strand-statistics-data | 0 | 0 | 1 |

## Counts per lesson

Lessons with no row here were checked and had no faults (see the "checked" list at the end).

| Lesson | wrong | misleading | cosmetic |
|---|---|---|---|
| pk-1-less | 1 | 3 | 0 |
| pk-1-more | 0 | 2 | 2 |
| pk-3-d-shapes-in-the-environment | 0 | 4 | 4 |
| pk-add-more | 0 | 0 | 4 |
| pk-bonds-to-10-2-parts | 0 | 1 | 1 |
| pk-bonds-to-10-3-parts | 0 | 1 | 4 |
| pk-build-numbers-beyond-10-10-13 | 0 | 3 | 3 |
| pk-build-numbers-beyond-10-14-20 | 0 | 1 | 2 |
| pk-combine-2-groups | 0 | 2 | 2 |
| pk-combine-shapes-with-4-sides | 0 | 2 | 4 |
| pk-compare-amounts | 0 | 3 | 0 |
| pk-compare-capacity | 0 | 4 | 1 |
| pk-compare-capacity-spring | 0 | 1 | 2 |
| pk-compare-circles-and-triangles | 2 | 1 | 2 |
| pk-compare-height | 0 | 0 | 2 |
| pk-compare-length | 0 | 2 | 1 |
| pk-compare-mass | 0 | 3 | 2 |
| pk-compare-mass-spring | 0 | 0 | 3 |
| pk-compare-numbers-to-10 | 1 | 2 | 0 |
| pk-compare-size | 0 | 2 | 0 |
| pk-compose-shapes | 0 | 1 | 2 |
| pk-composition | 0 | 3 | 1 |
| pk-composition-of-1-2-and-3 | 0 | 4 | 1 |
| pk-composition-of-1-5 | 0 | 2 | 2 |
| pk-composition-of-4-and-5 | 0 | 2 | 1 |
| pk-composition-of-6-7-and-8 | 0 | 0 | 2 |
| pk-composition-to-10 | 0 | 1 | 2 |
| pk-conceptual-subitising | 0 | 0 | 2 |
| pk-conceptual-subitising-to-10 | 0 | 1 | 3 |
| pk-conceptual-subitising-to-5 | 0 | 1 | 3 |
| pk-continue-patterns-beyond-10-10-13 | 0 | 3 | 2 |
| pk-continue-patterns-beyond-10-14-20 | 0 | 1 | 3 |
| pk-copy-2-d-shape-pictures | 0 | 1 | 2 |
| pk-copy-and-continue-patterns | 1 | 0 | 3 |
| pk-copy-and-continue-simple-patterns | 0 | 3 | 1 |
| pk-create-own-maps-and-plans-from-story-situations | 1 | 2 | 2 |
| pk-create-own-maps-from-familiar-places | 0 | 6 | 2 |
| pk-create-own-pattern-rules | 0 | 2 | 2 |
| pk-create-simple-patterns | 0 | 3 | 0 |
| pk-create-sorting-rules | 0 | 1 | 1 |
| pk-decompose-shapes | 0 | 1 | 1 |
| pk-deepen-understanding | 0 | 0 | 2 |
| pk-describe-position | 0 | 4 | 2 |
| pk-describe-positions | 0 | 2 | 2 |
| pk-double-to-8-find-a-double | 0 | 2 | 0 |
| pk-double-to-8-make-a-double | 2 | 1 | 2 |
| pk-doubles-to-10-find-a-double | 0 | 2 | 3 |
| pk-doubles-to-10-make-a-double | 1 | 1 | 2 |
| pk-even-and-odd-sharing | 1 | 3 | 2 |
| pk-explain-shape-arrangements | 0 | 3 | 1 |
| pk-explore-capacity | 0 | 3 | 2 |
| pk-explore-even-and-odd | 0 | 1 | 1 |
| pk-explore-grouping | 0 | 2 | 1 |
| pk-explore-height | 0 | 0 | 4 |
| pk-explore-length | 0 | 0 | 2 |
| pk-explore-mapping | 0 | 3 | 2 |
| pk-explore-own-pattern-rules | 0 | 0 | 3 |
| pk-explore-sharing | 0 | 1 | 3 |
| pk-explore-simple-patterns | 0 | 3 | 2 |
| pk-explore-sorting-techniques | 0 | 3 | 1 |
| pk-find-0-to-5 | 0 | 3 | 1 |
| pk-find-1-2-and-3 | 1 | 0 | 3 |
| pk-find-2-d-shapes-within-3-d-shapes | 0 | 2 | 2 |
| pk-find-2-d-shapes-within-3-d-shapes-summer | 0 | 0 | 3 |
| pk-find-4-and-5 | 0 | 1 | 1 |
| pk-find-6-7-and-8 | 0 | 2 | 0 |
| pk-find-9-and-10 | 0 | 1 | 2 |
| pk-find-a-balance | 0 | 1 | 3 |
| pk-give-instructions-to-build | 0 | 3 | 3 |
| pk-grouping | 0 | 1 | 1 |
| pk-how-many-did-i-add | 1 | 1 | 3 |
| pk-how-many-did-i-take-away | 0 | 1 | 3 |
| pk-identify-a-set | 0 | 0 | 3 |
| pk-identify-and-name-circles-and-triangles | 0 | 0 | 3 |
| pk-identify-and-name-shapes-with-4-sides | 0 | 3 | 2 |
| pk-identify-more-complex-patterns | 0 | 2 | 1 |
| pk-identify-units-of-repeating-patterns | 0 | 1 | 0 |
| pk-introduce-zero | 0 | 1 | 2 |
| pk-make-arrangements-of-10 | 0 | 0 | 3 |
| pk-make-pairs-odd-and-even | 0 | 1 | 2 |
| pk-manipulate-shapes | 0 | 1 | 1 |
| pk-match-objects | 0 | 1 | 0 |
| pk-match-pictures-and-objects | 0 | 1 | 1 |
| pk-my-day-and-night | 0 | 2 | 1 |
| pk-order-and-sequence-time | 0 | 1 | 2 |
| pk-patterns-and-relationships | 0 | 0 | 2 |
| pk-patterns-in-the-environment | 0 | 0 | 3 |
| pk-play-with-and-build-doubles | 0 | 1 | 2 |
| pk-recognise-and-name-3-d-shapes | 0 | 1 | 2 |
| pk-replicate-and-build-scenes-and-constructions | 0 | 1 | 2 |
| pk-represent-0-to-5 | 0 | 0 | 3 |
| pk-represent-1-2-and-3 | 0 | 1 | 2 |
| pk-represent-4-and-5 | 0 | 2 | 2 |
| pk-represent-6-7-and-8 | 0 | 1 | 2 |
| pk-represent-9-and-10 | 0 | 2 | 2 |
| pk-represent-maps-with-models | 0 | 1 | 2 |
| pk-rotate-shapes | 0 | 1 | 2 |
| pk-select-shapes-for-a-purpose | 0 | 1 | 1 |
| pk-shapes-in-the-environment | 0 | 2 | 1 |
| pk-sharing | 0 | 0 | 3 |
| pk-sort-objects-to-a-type | 1 | 2 | 1 |
| pk-subitise-0-to-5 | 1 | 1 | 2 |
| pk-subitise-1-2-and-3 | 1 | 1 | 0 |
| pk-subitise-4-and-5 | 0 | 1 | 1 |
| pk-take-away | 0 | 0 | 3 |
| pk-talk-about-time | 1 | 1 | 1 |
| pk-use-3-d-shapes-for-tasks | 0 | 1 | 2 |
| pk-verbal-counting-beyond-20 | 0 | 1 | 1 |
| pk-verbal-counting-patterns | 0 | 1 | 1 |
| pk-visualise-from-different-positions | 0 | 1 | 1 |

## Faults: Assessments and keys (lessons/tests)

| File | Problem / slide / page | Fault type | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/tests (all PK unit and rung keys) | 148 items in 76 *-key.html files (full list in the appendix "Key labels over pictures") | overlap | On the answer keys the red "Answer: ..." label is placed in the bottom-right corner of the card and covers part of the picture: number cards (e.g. pk-numbers-beyond-10-to-20-beyond the "12" and "16" cards), hands, frames, shapes; long labels shrink to about 4 pt and become unreadable. The keys also never circle the answer in the picture | Put the key note under the picture (own row), and mark the answer in the picture (red circle or red digit in the box, as Tim decided for keys) | misleading |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-priority-pre-5 | picture vs words | "Find the cylinder" but 2 cylinders are drawn (red can and purple cylinder); part 2 "Find a cube in our room" cannot be answered on paper; inner "1. 2." numbering | Say "Circle the cylinders" (or show one cylinder); move the room task to the teacher note | misleading |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-pre-3; also RUNG_geometry_PK-rung-pre-3 | unclear picture | The cylinder stands on its flat face beside the ramp, so it would not roll as drawn; the ramp sits apart from the shapes | Draw the cylinder lying on its side (or a sphere) at the top of the ramp | misleading |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-pre-4 | picture vs words | Words ask to "show the same pattern" and "show the part that repeats", but the picture ends in 3 "?" boxes as if asking what comes next. Clapping hands icons (hands) | Either ask "What comes next? Draw it" or remove the "?" boxes and add a copy row; drop "1. 2." | misleading |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-essential-pre-3 | words | Same "1. ... 2. ..." inner numbering after item number 3 | Drop the inner numbers | cosmetic |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-priority-post-5 | unclear picture | Beach ball is a flat circle split in 4 colored quarters with no shading, so it reads as a 2D circle or pie, not a sphere | Add the highlight and curved seams used on the orange | cosmetic |
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-post-6 | overlap | In the "not a pattern" box the green and red stars overlap each other and the small star and heart float at mixed heights, so it looks unfinished | Space the 5 shapes evenly on one baseline, no overlap (keep it random) | cosmetic |
| lessons/tests/pk-3-d-shapes-patterns (essential and priority post) | PK_G_4-essential-post-2, PK_G_4-priority-post-2 | words | Item 2 prompt starts "1. Find the sphere. 2. Explain..." so the sub-step numbers 1 and 2 sit next to the item number 2 | Use "Find the sphere. Does it roll or stack?" with no inner numbers | cosmetic |
| lessons/tests/pk-addition-subtraction | PK_OA_1-essential-post-6 and pre-6 (and priority, standard copies); also lessons/tests/rung-addition-subtraction-pk RUNG_addition-subtraction_PK-rung-post-6 | unclear picture | "Count the empty circles": the frame has 2 dashed empty circles (taken away) and 2 more plain empty cells, so a child can count 4 empties | Fill the last 2 cells gray or shrink the frame to 8 cells, so only the 2 dashed circles are empty | misleading |
| lessons/tests/pk-circles-triangles-position | PK_G_2-essential-pre-4, PK_G_2-priority-pre-6, PK_G_2-standard-post-6 | unclear picture | The cats are floating heads only (no body, no feet): the "under" cat hangs in mid air below the table top and the "on" cat head hovers above it | Draw a whole sitting cat resting on the table top and on the floor | cosmetic |
| lessons/tests/pk-circles-triangles-position | PK_G_2-standard-post-3 | details don't match | The 2 right-hand match cards have a second box drawn inside the card (double border) while the left cards have one border | Use the same single card border on both sides | cosmetic |
| lessons/tests/pk-compare-size-mass-capacity-patterns | PK_G_1-priority-post-3, PK_G_1-priority-post-4 | details don't match | Balance pictures look unfinished: the beam end runs into the book (post-3) or the balloon string (post-4) with no hanger down to the low pan, and the key floats above its pan instead of resting on it | Use one balance drawing with a hanger rod from each beam end to its pan, objects resting on the pans (as in priority-pre-4) | cosmetic |
| lessons/tests/pk-compare-size-mass-capacity-patterns | PK_G_1-standard-post-4; also RUNG_measurement_PK-rung-post-2 | cut off / wrap | "T-shirt" breaks across 2 lines at the hyphen ("T-" / "shirt") | Use a non-breaking hyphen (U+2011) or "T&#8209;shirt" | cosmetic |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-essential-pre-1, PK_G_5-priority-pre-5, PK_G_5-standard-pre-5 | picture vs words | The outline triangle is about twice the size of the trapezoid and triangle pieces, so the pieces shown cannot fill it as drawn | Draw the pieces at the same scale as the outline (trapezoid base = triangle base) | misleading |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-priority-pre-3 (+1 same) | picture vs words | "Circle the shape that fits the door": the door gap is a tall thin rectangle but the rectangle choice is wide and lying flat, so no choice fits as drawn | Draw the rectangle choice upright at the door's size | misleading |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-priority-post-4, PK_G_5-priority-pre-4; also RUNG_geometry_PK-rung-post-5 | details don't match | The gap is the lower-right half of the square, but the triangle choice is drawn as the upper-left half (the filled part), so it fits only after a turn | Draw the choice in the gap's orientation | cosmetic |
| lessons/tests/pk-compose-decompose-shapes | PK_G_5-standard-pre-6 | details don't match | "Copy the house": the model's orange body is a tall rectangle, but the started copy is a wide, shorter rectangle, so the roof and window will not match | Draw the copy body the same size and shape as the model | cosmetic |
| lessons/tests/pk-length-height-time | PK_MD_2-priority-pre-6, PK_MD_2-standard-post-6 (bottom row of cards also misaligned) | unclear picture | "Circle what happens next": 4 same-style cards in a 2 by 2 grid, 2 of them the same seed-planting picture; nothing marks which card is the "now" picture and which are the choices | Show the seed card on its own (labeled "first"), then a row of choices (sprout, flower, seed) with A, B, C letters | misleading |
| lessons/tests/pk-length-height-time | PK_MD_2-priority-post-5, PK_MD_2-standard-pre-3 | unclear picture | Towers (5, 1 and 3 cubes) are drawn tiny inside large cards; the 1-cube tower is a small red square easy to miss | Draw the towers at least 3 times larger, standing on a common baseline | cosmetic |
| lessons/tests/pk-mass-capacity | PK_MD_1-essential-pre-3 (+1 same), PK_MD_1-standard-pre-6 | picture vs words | "Fill the cup with stones. Count." cannot be done on paper; 3 loose stones are drawn between a mug and a bowl, so it is unclear what to count or circle; inner "1. 2." numbering | Make it a paper item ("Circle the one that holds more") and move the stones task to the teacher note | misleading |
| lessons/tests/pk-mass-capacity | PK_MD_1-essential-pre-1 (+2 same); also RUNG_measurement_PK-rung-pre-1 | picture vs words | "Hold a book and a pencil" is a hands-on task; the paper shows a child with no arms between a book and a pencil, so there is nothing to mark | Make it a paper item: "Circle the heavier one" with the book and pencil on a balance; keep the hold task in the teacher note | misleading |
| lessons/tests/pk-mass-capacity | PK_MD_1-essential-post-1, PK_MD_1-essential-post-2 (+1 same each), PK_MD_1-standard-post-1, PK_MD_1-standard-post-2; also strand-measurement MEA-PK-A2, MEA-PK-B2 | details don't match | Same unfinished balance drawing as PK_G_1-priority-post-3/4: beam end runs into the book or balloon string with no hanger to the low pan; the key floats above its pan | One shared balance drawing with hangers and objects resting on pans | cosmetic |
| lessons/tests/pk-mass-capacity | PK_MD_1-standard-post-5, PK_MD_1-standard-pre-5; also RUNG_measurement_PK-rung-post-4 and pre-4 | details don't match | The cube towers stand on the end of the beam, above the pan, instead of in the pan; the fruit sits in its pan | Put the cubes in the pan (same as the fruit) | cosmetic |
| lessons/tests/pk-match-sort-compare | PK_CC_1-priority-pre-3 (+1 same) | words | "Circle the lunch box that is a set" is unclear for PK4: both boxes hold 3 things; the intended rule (all food, no toy car) is not stated | "Circle the lunch box with only food." | misleading |
| lessons/tests/pk-numbers-0-to-5 | PK_CC_4-essential-pre-6 (+2 same); also RUNG_counting-place-value_PK-rung-pre-2 | words | "Show what you see." gives no task: there is nothing to circle or write, so the paper copy cannot be marked | "How many dots? Circle the number." with number cards 3, 4, 5, or "1 red and 4 yellow make __" | misleading |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-pre-5 (+2 same); same item in pk-numbers-6-7-8-doubles (PK_CC_5-essential-pre-1, +2 same) and pk-numbers-9-10-bonds-to-10 (PK_CC_6-essential-pre-1 and copies) | picture vs words | Two questions with two different answers in one item: "Fold 1 down. How many?" (4) and "Which number is before 3?" (2); one track, nothing says which to mark | Keep one question, e.g. "Show 5 fingers. Fold 1 down. Point to how many on the track." | misleading |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-post-6 (+2 same) | too small | "Draw 3 sheep in the 2 fields": each field is a thin oval about 1.5 cm tall with a fence across its top, too small for a 4 year old to draw sheep in | Make the fields at least 4 cm tall with the fence around the edge | cosmetic |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-post-3 (+2 same: priority, standard) | wrong count | "Match each plate to a hand": the plates show 5 dots and a line of 3 dots, the hands show 2 fingers and 5 fingers. The key says "the line of 2 to 2 fingers": the number change (3 to 2) reached the hand and key but not the plate, so the 3-dot plate has no match | Draw the second plate with 2 dots in a line | wrong |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-3 (+2 same: priority, standard) | wrong count | "Match each plate to a hand": plates show 5 dots and a line of 3 dots; hands show 4 and 5. Key says "the line of 4 to 4 fingers": the number change (3 to 4) reached the hand and key but not the plate | Draw the second plate with 4 dots in a line | wrong |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-5 (+2 same) | picture vs words | "5 frogs. 2 are on the log. How many are in the pool?" but the pool is drawn empty, so the picture says 0; the five frame beside it shows only the 2 | Draw the 3 pool frogs hidden (e.g. 3 dashed outlines) or ask "How many frogs are missing?" and complete the frame with 3 dashed circles | misleading |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-6 (+2 same) | picture vs words | "5 beanbags. 1 is inside. How many are outside?" but no beanbags are drawn outside the hoop, so the picture shows 0 outside | Draw the 4 outside beanbags, or show them as dashed outlines | misleading |
| lessons/tests/pk-numbers-6-7-8-doubles | PK_CC_5-essential-pre-4, PK_CC_5-priority-pre-3 (+1 same); also RUNG_counting-place-value_PK-rung-pre-3 | picture vs words | Two tasks with different answers in one item ("Circle odd or even" for 6, then "Add 1 more. Say odd or even" for 7) with only one even/odd pair; "Add 1 more" cannot be done on paper; inner "1. 2." numbering | Keep part 1 on paper; move part 2 to the teacher note | misleading |
| lessons/tests/pk-numbers-6-7-8-doubles | PK_CC_5-priority-pre-6 (+1 same) | overlap | The 6 dots are drawn so big they overlap the green card border on every side (the 1-dot card too) | Shrink the dots to fit inside the card with a margin | cosmetic |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-essential-pre-2 (and copies) | unclear count | The 2-hand distractor card is tiny and the right hand shows 2 fingers plus a stuck-out thumb, so it reads as 7 or 8; different hand style from the other PK hands; inner "1. 2." numbering | Use the new hand set at full card size with a clear count (e.g. 5 and 3 = 8) | cosmetic |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-priority-post-5, pre-5, pre-6 (+1 same each) | answer box | The "10" number card is the same width as the 1-digit cards, so "10" touches both card edges | Widen the card for 2-digit numbers (one box per digit rule) | cosmetic |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond | PK_CC_7-essential-pre-4 (+2 same) | too small | The 5 towers (11 to 15 cubes) and their number tags are tiny (cubes about 2 mm, tags about 4 mm); the post copy of this item is drawn 3 times larger | Draw at the post-4 size | misleading |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond | PK_CC_7-essential-post-3 (+2 same) | too small | The 15-cube tower is one thin column of cubes about 5 mm each on paper, hard for a 4 year old to count one by one (count is right: 5 blue + 10 yellow = 15) | Draw the tower about twice as wide, or as a ten-stick plus 5 loose cubes | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-priority-post-5, PK_G_6-standard-post-4 | unclear picture | "Circle the playground": the map is small (about 5 cm wide) and the playground is a tiny orange square with a round shape and a blue bar that do not read as a slide or swings; the green football pitch could also be taken as the playground | Draw the map larger with a clear slide and swing in the playground, and label nothing else as play space | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-priority-pre-5, PK_G_6-standard-pre-4 | too small | The map is about 3 cm wide on the paper (cars, road and crossing are a few mm), too small to "find 1 thing" or the road; inner "1. 2." numbering | Draw the map at least 3 times larger (as in standard-post-4) | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-post-6 | picture vs words | "Draw the way to Grandma's house": the whole path is already drawn as a dotted line, and neither house is marked as Grandma's (the path ends at the purple house next to the wolf) | Mark Grandma's house (label or Grandma at the door) and leave the path blank to draw, or say "Trace the way" | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-pre-6 | unclear picture | "Find the end of the map path": the path has 2 ends (school and playground) and nothing marks the start; the palm trees and shop sit on top of the path | Mark the start (e.g. a child at the school) and keep landmarks off the path | misleading |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-post-3 | unfinished | The school's flagpole floats above the roof slope and does not touch the building | Stand the pole on the roof or on the ground beside the school | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-post-4 | overlap | Playground scene: the slide crosses the first tree trunk and the swing frame sits over the third tree trunk, so things look stacked on each other | Space the slide, trees and swing apart (ball still in between slide and swing) | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-pre-3 (+1 same), PK_G_6-priority-pre-4 | unfinished | The dogs are heads only: the "on" dog head hovers over the bench top and the "under" dog head floats under the seat (same floating-head style as the cats in PK_G_2) | Draw a whole dog sitting on the bench and lying under it | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-essential-pre-2, PK_G_6-priority-post-1 (+1 same) | details don't match | The 2 choice cards have a second box drawn inside each card (double border) | Single card border, as on other choice cards | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-post-5 | overlap | In the "model" the tree overlaps the house roof and the pond, and the roof pokes out over the board edge, so map and model do not match in layout | Draw the model with the same spacing as the map, all inside the board | cosmetic |
| lessons/tests/pk-patterns-position-maps | PK_G_6-standard-pre-5 | overlap | In the model the pond overlaps the house and the tree overlaps the roof | Space the model pieces like the map | cosmetic |
| lessons/tests/pk-sharing-grouping-doubles | PK_CC_8-essential-post-3, post-4, pre-4, PK_CC_8-priority-post-6 | words | The inner step number wraps to the end of line 1 ("Circle groups of 3. 2." / "Circle groups of 2. 2."), so it reads as "3.2" or "2.2" | Drop the inner "1." and "2." or put each step on its own line | misleading |
| lessons/tests/pk-sharing-grouping-doubles | PK_CC_8-priority-pre-5, PK_CC_8-standard-pre-3 | too small | "Draw 2 sheep in each field": fields are thin ovals about 1.5 cm tall with fences across the top and the 6 sheep are tiny (about 4 mm); no number cards to circle for "count the fields you use" | Draw bigger fields and sheep; add number cards 2, 3, 4 | misleading |
| lessons/tests/pk-sharing-grouping-doubles | PK_CC_8-standard-post-5; also RUNG_multiplication-division-operations_PK-rung-post-4 | picture vs words | "Count each plate. Circle even or odd": 2 plates (both 3) but only one even/odd pair to circle, so a child cannot answer for each plate; the 2 plates are identical so the second adds nothing | One plate, or an even/odd pair beside each plate (ideally one even, one odd) | misleading |
| lessons/tests/pk-sharing-grouping-doubles | PK_CC_8-standard-pre-6 | words | "Show double 4. Count it." gives no paper action and nothing to circle for the count; the frame shows only 4 | "Draw 4 more counters. Circle how many." with number cards 6, 8, 10 | misleading |
| lessons/tests/pk-sharing-grouping-doubles | PK_CC_8-essential-post-1, post-2, pre-1, pre-2 (and copies) | overlap | Each teddy is drawn standing on the rim of its plate, overlapping the plate, so the plate looks half covered; in post-2 the teddies and buttons are very small | Put each teddy behind or beside its plate, leave the plate clear to draw on; draw post-2 larger | cosmetic |
| lessons/tests/rung-addition-subtraction-pk | RUNG_addition-subtraction_PK-rung-post-4 | picture vs words | "Color yellow counters to make 8" but the empty cells have no counters to color | "Draw yellow counters to make 8", or draw empty counter outlines in the free cells | misleading |
| lessons/tests/rung-addition-subtraction-pk | RUNG_addition-subtraction_PK-rung-pre-3 | picture vs words | "Add yellow counters to make 7. Say how many you added." has nothing to add with on paper (cells are empty) and no number cards for the answer, unlike its siblings | "Draw yellow counters to make 7. Circle how many you added." with cards 2, 3, 4 | misleading |
| lessons/tests/rung-addition-subtraction-pk | RUNG_addition-subtraction_PK-rung-post-1 | too small | "Draw 2 more" apples: the 4 apples fill the middle of the plate, leaving only thin edges to draw in | Shift the 4 apples to one side of a wider plate, leave room for 2 | cosmetic |
| lessons/tests/rung-addition-subtraction-pk | RUNG_addition-subtraction_PK-rung-pre-1 | too small | Ten frame and 1 to 10 track are drawn about a third of the card width; track numbers about 3 mm tall | Draw at full card width | cosmetic |
| lessons/tests/rung-measurement-pk | RUNG_measurement_PK-rung-post-6 | details don't match | The red tower's cubes have no inner square while the blue tower's cubes do, so they look like different things | Draw both towers with the same cube style | cosmetic |
| lessons/tests/rung-measurement-pk | RUNG_measurement_PK-rung-pre-5 | unclear picture | The short object is a thin gray outline (a paper clip?) that is hard to recognize; "Point to" leaves nothing on paper to mark | Draw a clear short scarf or pencil; "Circle the long one. Cross out the short one." | cosmetic |
| lessons/tests/rung-multiplication-division-operations-pk | RUNG_multiplication-division-operations_PK-rung-pre-3 | words | "Show 3 raisins on each biscuit. Count the biscuits.": 4 biscuits are drawn, so "count the biscuits" gives 4, but the key is 3 (biscuits that got raisins); there are no number cards | "How many biscuits get 3 raisins? Circle the number." with cards 2, 3, 4 (and US word "cookie" per the UK-words list) | misleading |
| lessons/tests/rung-multiplication-division-operations-pk | RUNG_multiplication-division-operations_PK-rung-pre-6 | words | "Count the red rods. Match the brown rod." gives no mark to make: no number cards for the count and the rods are already matched in length | "How many red rods make the brown rod? Circle the number." with cards 3, 4, 5 (as in the post copy) | misleading |
| lessons/tests/strand-addition-subtraction | ADD-PK-B3 | overlap / too small | The 9th bun (crossed out) hangs over the plate rim, half outside; all buns are about 4 mm wide, so 9 with 3 crossed out is hard to count | Draw a larger plate holding all 9 buns in 3 rows | misleading |
| lessons/tests/strand-addition-subtraction | ADD-PK-A3 | too small | Buns on the plate are about 5 mm wide and the crossed-out ones are hard to tell apart; number cards are small | Draw the plate and buns about twice as large | cosmetic |
| lessons/tests/strand-counting-place-value | CPV-PK-A1, CPV-PK-B1; also strand-geometry GEO-PK-A1, GEO-PK-B1 (word cards square, hexagon, circle) and strand-statistics-data STA-PK-A1, A2, A3, B1, B2, B3 | words | "Circle the set with more" plus "top" and "bottom" word cards gives two ways to answer; a 4 year old cannot read the words | Drop the word cards (circle the set) or use picture-only choices | cosmetic |
| lessons/tests/strand-fractions-decimals-percentages | FDP-PK-A2, FDP-PK-B2, FDP-PK-B3 | too small | 12 buttons (about 3 mm each) and teddies on plates are drawn tiny above a large answer sentence; hard for a 4 year old to count or share | Draw buttons, teddies and plates about 3 times larger | misleading |
| lessons/tests/strand-measurement | MEA-PK-B1 | unfinished | The camels' legs are drawn as overlapping brown and tan blocks (a W shape under the body), so they look broken | Redraw the camel with 4 clear legs | cosmetic |
| lessons/tests/strand-measurement | MEA-PK-B3 | too small | The 3 cube towers are about 1 cm wide in total and the A, B, C labels about 2 mm tall | Draw the towers about 3 times larger | cosmetic |
| lessons/tests/strand-multiplication-division-operations | MDO-PK-A2, MDO-PK-B2 | picture vs words | "Share 6 cookies between 2 plates." has an empty answer box under it, but the words do not say what to write in it (key presumably 3 each) | "Share 6 cookies between 2 teddies. How many does each teddy get?" plus "Each teddy gets [ ]" | misleading |
| lessons/tests/strand-multiplication-division-operations | MDO-PK-A1, MDO-PK-B1 | answer box | The answer box is about 1.2 cm by 0.8 cm, below the PK4 2.0 cm digit box Tim chose | Use the 2.0 cm PK digit box | cosmetic |
| lessons/tests/strand-statistics-data | STA-PK-A1, STA-PK-A3 | too small | Choice pictures are about 1 cm (apples, ball, beanbags) while the word cards are much larger, so the pictures are hard to tell apart (red ball vs red apple) | Draw the pictures at least twice as large | cosmetic |

## Faults: Lessons: sheets, Extra Practice, slides, No-writing cards

| File | Problem / slide / page | Fault type | What is wrong | Suggested fix | Severity |
| lessons/pk-* (second pass: the 37 lessons from pk-find-a-balance on) | Exit ticket slide in every lesson | 4 cut off or overlapping | The green answer box sits on top of the "Then tick: I can do this / I need more practice" line and often the bottom of the Exit card (global, logged once, not per lesson) | Give the answer its own row below the tick line | cosmetic |
| lessons/pk-1-less/cards.html | cards 1-4 | 1 wrong/unclear count | Each card shows ONE frog but is labeled '5 frogs', '4 frogs', '3 frogs', '2 frogs' | Draw the matching number of frogs on each card (or drop the frog picture) | misleading |
| lessons/pk-1-less/extra.html | extra 1; slide 16; np slide 16 | 1 wrong/unclear count | 'Count the cars that stay': 3 red cars then gray '=' bars and a blue car; the bars read as an equals sign, so it is unclear the blue car is leaving (could count 4) | Draw clear motion lines behind the blue car or an arrow driving off the edge, or fade it | misleading |
| lessons/pk-1-less/index.html | np slide 15 (Exit 1) | 1 wrong/unclear count | Pop-up asks 'Point to the number that comes before 3' but choices are 3, 4, 5; the right answer 2 is not offered | Offer 1, 2, 3 (or split into a 'how many fingers' pop-up with 3/4/5 and a 'before 3' pop-up with 1/2/3) | wrong |
| lessons/pk-1-less/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | Exit item asks two questions ('Fold 1 down. How many?' and 'Which number is before 3?') with one number track; no place for the 'how many' answer (4) and the hand shows 5, not the folded result | Split into two items or keep only one question | misleading |
| lessons/pk-1-more/index.html | np slide 10 (We Do 2) | 6 picture not matching words | Question is yes/no "Is the five frame full?" but the pop-up asks "Show how many on your fingers" with 4/5/6. | Offer yes/no cards, or reword question to "How many now?" | misleading |
| lessons/pk-1-more/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green answer "= the second picture (the ball is in the box)" is printed on top of the two box pictures. | Move answer text below the pictures or shrink pictures. | cosmetic |
| lessons/pk-1-more/sheet.html | sheet Warm-up 3; slide 2; slide 3 | 6 picture not matching words | "Circle the ball in the box": left picture draws the ball on top of the box front, so it reads as a ball seen inside the box; right ball pokes out the top. Key says second picture. Both can look "in". | Put the left ball clearly beside/in front of the box on the ground (not overlapping the box face), keep right one in the box. | misleading |
| lessons/pk-1-more/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 2 picture looks unfinished | Seesaw: brick floats above the right pan (sits on the beam end, pan hangs below it with a gap); bear also sits above its pan. | Rest the brick and bear in their pans, or drop pans to the beam ends. | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/cards.html | card 5 (orange) | 3 | Card labeled "orange" shows an orange rounded square, not an orange (sphere fruit) | Draw a round orange fruit | misleading |
| lessons/pk-3-d-shapes-in-the-environment/index.html | slide 10 (We Do 2); slide 11 (We Do 3); np slides 10, 11 | 1 | "Find the sphere" with a ball and a sphere (both spheres); "Find the cone" with a party hat and a cone (both cones): two right answers | Reword to "The ball is a sphere. Explain how you know." or add a non-matching shape | misleading |
| lessons/pk-3-d-shapes-in-the-environment/index.html | slide 2 (Warm-up 4) | 4 | Topic tag "Patterns" overlaps the word "Circle" in the question | Give the question text right padding or move the tag | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/index.html | slide 3 (Warm-up answers 4) | 4 | Green answer "= the star (in the middle)" overlaps the choice cards | Add space below the choice cards before the answer line | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/index.html | np slide 12 | 4 | Castle tower spills out of its choice box and across the "cylinder" label box below; the two dashed boxes overlap the pictures | Put castle and cylinder each in its own box with its label inside | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/index.html | np slide 17 (Extra 2) | 4 | Pop-up opens a 3-D shape tool that is clipped (header and Answer button cut off) and covered by a tip box; it names "rectangular prism" while the task says "cuboid" | Use a plain draw/point pop-up, or fit the tool and use "cuboid" | cosmetic |
| lessons/pk-3-d-shapes-in-the-environment/sheet.html | sheet Exit ticket; slide 15 (Exit ticket); np slide 15 | 1 | "Find the cylinder" but two cylinders are drawn (red tin and purple cylinder), so there are two right answers | Replace the tin with a sphere or cone so only one cylinder shows, or ask "Find a cylinder" | misleading |
| lessons/pk-3-d-shapes-in-the-environment/sheet.html | sheet Exit ticket part 2; np slide 15 | 6 | "Find a cube in our room" is a hands-on task printed on paper; np pop-up shows tin, cylinder, cube to point at, which does not match "in our room" | Keep part 2 as an oral/room task (teacher note) and drop it from the printed card and the pop-up choices | misleading |
| lessons/pk-add-more/index.html | slide 2 (Warm-up 3) | 4 overlap | Topic label "Numbers to 20" overlaps the question text "Circle the". | Move topic tag above the prompt or shorten the prompt line width. | cosmetic |
| lessons/pk-add-more/index.html | slide 3 (Warm-up answers 2) | 4 overlap | Answer text "= the green tower (on the right)" is drawn on top of the tower picture. | Put the answer below the picture like the other answer cards. | cosmetic |
| lessons/pk-add-more/index.html | np slide 13 (You Do 1), np slide 17 (Extra 2) | 3 details don't match | No-writing choices differ from the printed choices: You Do 1 sheet 3/8/5 vs pop-up 7/8/9; Extra 2 sheet 4/9/5 vs pop-up 8/9/10. | Use the same choice numbers in the pop-up as on the sheet. | cosmetic |
| lessons/pk-add-more/index.html | np slide 10 (We Do 2) | 2 unfinished | Choice card 11 has no dot pattern while 9 and 10 do (looks unfinished). | Add a 2-frame dot pattern for 11 or drop dots from all three. | cosmetic |
| lessons/pk-bonds-to-10-2-parts/index.html | slide 8 (I Do 2) | 4 cut off/overlapping | 8 strawberries on the left plate overlap each other heavily, hard to count | Space them in 2 rows of 4 | cosmetic |
| lessons/pk-bonds-to-10-2-parts/sheet.html | sheet Exit 1; slide 15 | 4 cut off/overlapping | Exit item crams two questions into one item with inline '1.' and '2.' after the item badge ('1 1. Show 2 parts... 2. 8 and ___ make 10'); reads as one run-on line and the blank ten frame and the 8-counter frame are not labeled to their question | Split into Exit 1 and Exit 2, each with its own picture | misleading |
| lessons/pk-bonds-to-10-3-parts/index.html | np slide 16 (Extra 1) | 6 picture not matching words | Task "Color 6 red, 2 yellow, 2 blue" but the ten-frame tool only offers red and yellow counters (no blue). | Add a blue counter color, or change task colors to the ones the tool has. | misleading |
| lessons/pk-bonds-to-10-3-parts/index.html | slide 3 (Warm-up answers 4) | 4 cut off or overlapping | Green "= the car (in the middle)" is printed over the three choice pictures. | Place answer text below the choice row. | cosmetic |
| lessons/pk-bonds-to-10-3-parts/index.html | np slide 13 (You Do 1) | 3 details that don't match | Choice card "11" has no ten-frame dot strip while 9 and 10 do. | Add the dot strip (two ten frames) to 11 or drop dots from all. | cosmetic |
| lessons/pk-bonds-to-10-3-parts/index.html | np slide 17 (Extra 2) | 3 details that don't match | Lesson is 3 parts but the tool opens a 2-part whole-part model (3 and 7). | Open the 3-part model (as on slide 12). | cosmetic |
| lessons/pk-bonds-to-10-3-parts/sheet.html | sheet Warm-up 3; slide 2; slide 3 | 2 picture looks unfinished | Seesaw: leaf rests on the raised beam end, floating above its pan. | Sit the leaf in the pan. | cosmetic |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slides 11-16 (We Do 3 to Extra 1); slide 17 | 4 | The "Build a staircase: 10, 11, 12, 13." tower tool from slide 10 stays open over every later slide, hiding We Do 3, We Do 4, You Do, Exit and Extra content (may be a capture artifact; check the tool closes on slide change) | Close any open tool panel when the slide changes | misleading |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 10 (We Do 2) tool | 3 | Staircase tool shows only two towers (10 and 13) with "Difference" and "Total" boxes, not the 10, 11, 12, 13 staircase the words ask for | Preload four towers 10, 11, 12, 13 or hide Difference/Total | misleading |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 17 (Extra 2) tool | 3 | Tool prompt says "Put 2 counters in the empty box." (Extra 1 task) while Extra 2 asks to draw counters to show 11 | Set Extra 2 tool prompt to "Show 11" with empty frames | misleading |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 3 (Warm-up answers 2 and 4); slide 5 (Check answers A) | 4 | Green answer text overlaps the pictures (runs over the towers in 2, over the 7 card in 4, over the 9/10/11 cards in A) | Put the answer line below the picture with spacing | cosmetic |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 2 (Warm-up 4) | 4 | Topic tag "Bonds to 10" overlaps the word "Circle" | Pad the question text or move the tag | cosmetic |
| lessons/pk-build-numbers-beyond-10-10-13/index.html | slide 1 title; sheet title | 4 | Title "(10 -13)" has a stray space and wraps as "(10" / "-13)" on the slide | Write "(10 to 13)" or "(10-13)" with a no-break | cosmetic |
| lessons/pk-build-numbers-beyond-10-14-20/cards.html | cards (master set list) | 3 details don't match | Card list is 8 to 16 only, but the lesson needs 17, 18, 19, 20 (Check B 17/20, We Do 2 = 17, We Do 4 = 20, Extra 18 and 19). | Add 17 to 20 to the master card list. | misleading |
| lessons/pk-build-numbers-beyond-10-14-20/index.html | slide 3 (Warm-up answers 3 and 4) | 4 overlap | Answer text ("= the heart (on the right): star, heart, ..." and "= the red ribbon (at the bottom)") is printed over the pattern strip and ribbons, making both unreadable. | Place answer text below the picture or shrink it. | cosmetic |
| lessons/pk-build-numbers-beyond-10-14-20/sheet.html | sheet Warm-up 2; slides 2-3 | 2 unfinished | Balance scale: feather and brick sit on the beam, not in the pans; the pans hang loose below and the brick overlaps the beam end. | Put each object inside its pan (pans attached to the beam ends). | cosmetic |
| lessons/pk-combine-2-groups/index.html | slide 3 (Warm-up answers 4) | 4 cut off/overlapping | Green answer text '= the picture on the right (the sun)' is drawn over the night/day pictures | Move the answer below the pictures or shrink the pictures | cosmetic |
| lessons/pk-combine-2-groups/index.html | np slide 17 (Extra 2) | 3 details don't match | Pop-up choice cards are 7, 8, 9 while the page shows 6, 7, 8 for the same question | Use the same choices (6, 7, 8) in the pop-up | cosmetic |
| lessons/pk-combine-2-groups/sheet.html | sheet You Do 2; slides 13, 14 | 6 picture not matching words | '5 fish here. Draw 1 fish here.' but only one tank with 5 fish is drawn and no second place is marked; slide 14 answer says '1 fish drawn on the right' though no right-hand space exists | Draw two marked areas (5 fish in one, an empty dashed area for the 1 fish), or reword to 'Draw 1 more fish in the tank' | misleading |
| lessons/pk-combine-2-groups/sheet.html | sheet Exit 1; slide 15 | 5 answer box | Exit asks 'How many altogether?' but gives no answer box or number choices to circle | Add an answer box or 6/7/8 choices | misleading |
| lessons/pk-combine-shapes-with-4-sides/extra.html | extra 1; slide 16; np slide 16 | 6 picture not matching words | Square with dashed line and an arrow pointing at empty space; prompt says only "Circle the shape you make" with no "fold". | Say "Fold the square. Circle the shape you make." and place choices after the arrow, as on the Exit ticket. | misleading |
| lessons/pk-combine-shapes-with-4-sides/index.html | np slide 15 (Exit 1); np slide 16 (Extra 1) | 1 wrong or unclear count | Pointing pop-up makes the source square and the arrow selectable choice cards (5 zones on Exit); on Extra 1 the zones cut across the square and arrow. | Only the 3 answer shapes should be choice zones. | misleading |
| lessons/pk-combine-shapes-with-4-sides/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green "= the second picture (the ball is under the table)" overprints the two table pictures. | Move answer text below the pictures. | cosmetic |
| lessons/pk-combine-shapes-with-4-sides/index.html | slide 6 (Let's learn); slide 7 (I Do 1); np slide 7 | 3 details that don't match | Green rectangle + blue rectangle, but the joined result shows blue on the left and green on the right (order swapped). | Keep the same left/right order in the result. | cosmetic |
| lessons/pk-combine-shapes-with-4-sides/index.html | slide 8 (I Do 2); np slide 8 | 2 picture looks unfinished | "Fold the square" but the square has no dashed fold line (sheet Exit and slide 10 do show one). | Add the vertical dashed fold line on the square. | cosmetic |
| lessons/pk-combine-shapes-with-4-sides/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 2 picture looks unfinished | Seesaw: brick sits on the beam end above the right pan (gap), feather also above its pan. | Rest objects inside the pans. | cosmetic |
| lessons/pk-compare-amounts/index.html | slide 10 (We Do 2); np slide 10 | 1 | "Which set has more?" but 4 acorns and 4 leaves are equal; the planned answer is "the same", which the question does not offer | Ask "Which set has more, or are they the same?" | misleading |
| lessons/pk-compare-amounts/index.html | slides 13-17 (You Do to Extra 2) | 4 | Matching tool from slide 12 ("Make the sets the same", mugs and spoons) stays open over later slides; on slides 16-17 a "Show the set with more" tool with 5 vs 2 dots covers Extra 1 (1 fish vs 4 fish, asks fewer) and Extra 2 (draw the same) (may be a capture artifact) | Close tool panels on slide change; set Extra tool data to match each problem | misleading |
| lessons/pk-compare-amounts/sheet.html | sheet Check B; slide 4 | 6 | "Show me: put these into 2 groups" is a hands-on sort printed on paper (socks cannot be moved) | Make it "Circle the red socks" on paper, or mark as a hands-on task with real socks | misleading |
| lessons/pk-compare-capacity/cards.html | card big box / small box; card big teddy | 3 details don't match | "big box" and "small box" cards use the same-size box drawing; "big teddy" is not drawn big. | Draw the big box clearly larger than the small box; size the teddy to match its label. | misleading |
| lessons/pk-compare-capacity/index.html | slide 11 (We Do 3); np slide 11 | 6 picture vs words | "Full or empty?" shows 3 bottles: full, half full and empty; the half bottle is neither and the pop-up has only full/empty cards. | Show only a full and an empty bottle, or add a "half full" option. | misleading |
| lessons/pk-compare-capacity/index.html | slide 3 (Warm-up answers 4) | 4 overlap | Answer text "= the set on the left (4 apples)" is drawn on top of the apple sets. | Place answer text below the picture. | cosmetic |
| lessons/pk-compare-capacity/sheet.html | sheet Check A; slides 4-5 | 6 picture vs words | "Is it full or empty?" asks about one thing but two mugs are drawn (one full, one empty). | Ask "Which cup is full? Which is empty?" or show one mug. | misleading |
| lessons/pk-compare-capacity/sheet.html | sheet You Do 3; slide 14 answer | 6 picture vs words | Answer says "big teddy to the big box", but the sheet teddy is drawn small (about the same size as the ball card) and is not called big; a small box next to it invites teddy to small box. | Draw the teddy larger than the small box or say "big teddy" in the prompt. | misleading |
| lessons/pk-compare-capacity-spring/cards.html | card 2 (wide) | 3 details don't match | 'tall' card has a picture (tall bar) but 'wide' card is text only | Add a matching wide-container picture to the wide card | cosmetic |
| lessons/pk-compare-capacity-spring/index.html | slides 8 (I Do 2), 9 (We Do 1), 10 (We Do 2); np slides 8, 9 | 1 wrong/unclear count | Each slide shows a row of 4 cups next to the glass, but the answers are 2, 2 and 3 (slide 11 shows glass=2, tall=2, big=3). A child counting the drawn cups says 4, which is not even offered in the np choices on slides 8 and 9 (1, 2, 3) | Draw only the number of cups that fill each glass (2, 2, 3), or show them stacked under the glass as on slide 11 | misleading |
| lessons/pk-compare-capacity-spring/index.html | slide 15 (Exit 1), slides 16, 17 (Extra); np slides 15, 16 | 2 unfinished look | Glass, bottle, bowl and tall glass sit on light-blue rectangular boxes on the slides (not on the sheet), looking like stray fills | Remove the background rectangle fill behind the containers | cosmetic |
| lessons/pk-compare-circles-and-triangles/cards.html | card big circle / small circle / big triangle / small triangle; np slide 12 (We Do 4) | 1 wrong or unclear count | "big" and "small" cards draw the circle and triangle at exactly the same size, so the big/small sort cannot be done from the cards. | Draw big shapes clearly larger than small ones. | wrong |
| lessons/pk-compare-circles-and-triangles/index.html | slide 2 (Warm-up 3 and 4) | 4 cut off or overlapping | Strand tags "Numbers to 3" and "Number" run into the prompt text ("Circle the"). | Give the tag its own line or wrap prompt earlier. | cosmetic |
| lessons/pk-compare-circles-and-triangles/sheet.html | sheet Warm-up 2; slide 2; slide 3 | 1 wrong or unclear count | Pattern cat, dog, cat, dog, dog, cat: positions 5 and 6 are both out of pattern (a swap). Key says only "the 5th picture", but fixing that leaves cat, cat at the end. | Change the row so only one item breaks the pattern, e.g. cat, dog, cat, dog, cat, cat (key: 6th picture). | wrong |
| lessons/pk-compare-circles-and-triangles/sheet.html | sheet Warm-up 1; slide 2; slide 3 | 2 picture looks unfinished | Hand drawing for "Count the fingers": 3 stick fingers on a block palm with the thumb a small floating circle; unclear whether the thumb counts (key 3). | Replace hand (hands being replaced) with a clear picture of 3 fingers. | misleading |
| lessons/pk-compare-circles-and-triangles/sheet.html | sheet Warm-up 3; slide 2; slide 3 | 6 picture not matching words | "How many dots?" shows a button with 2 small holes; tiny on the slide and not dots. | Use a dot card, or say "How many holes?" with a larger button. | cosmetic |
| lessons/pk-compare-height/index.html | slide 7 (I Do 1) | 2 | The cat next to the giraffe is only a head with ears (no body or legs), so the height comparison looks unfinished | Draw a whole sitting cat standing on the ground line | cosmetic |
| lessons/pk-compare-height/index.html | slide 2 (Warm-up 4) | 4 | Topic tag "Add 2 groups" overlaps the word "pears." | Pad the question text or move the tag | cosmetic |
| lessons/pk-compare-length/index.html | np slide 8 (I Do 2) | 3 details don't match | Pointing zones do not match the pencils: one dashed zone is only a thin strip at the left of the blue pencil, the other covers the right part of both pencils. | Make one tap zone around each whole pencil. | misleading |
| lessons/pk-compare-length/index.html | slide 2 (Warm-up 3); slide 3 (Warm-up answers 4) | 4 overlap | Topic label "Numbers to 8" overlaps "Circle the"; on slide 3 answer text "= the second picture (the cat is in the box)" is printed over the pictures. | Keep topic tag clear of the prompt; put answer text below the picture. | cosmetic |
| lessons/pk-compare-length/sheet.html | sheet Warm-up 4; slides 2-3 | 6 picture vs words | "Circle the cat in the box": in the first picture the cat face is drawn on top of the box front, so it also looks like it is in the box; key is the second picture. | Draw the first cat clearly beside or in front of the box (whole body, not overlapping the box). | misleading |
| lessons/pk-compare-mass/index.html | slides 7 (I Do 1), 9 (We Do 1), 15 (Exit); np slides 9, 15; sheet Exit 1 | 6 picture not matching words | 'Which is heavier/lighter?' shows 3 pictures in a row with a person in the middle (bucket, person, cushion; hat, person, envelope); the person reads as a third choice | Drop the person or show the person holding the two objects, one in each hand | misleading |
| lessons/pk-compare-mass/index.html | slides 7, 8 (I Do 1, 2); np slide 8 | 3 details don't match | Blue rounded square with dashed inner line is not a recognizable object (cushion? sponge?) | Use a clearly drawn pillow or sponge, and name it | cosmetic |
| lessons/pk-compare-mass/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | Exit ticket is a hands-on task on paper: 'Hold a book and a pencil. Say...' with nothing to mark | Make it 'Circle the heavier one' with a book and a pencil on a balance, or move it to an adult-observed oral check | misleading |
| lessons/pk-compare-mass/sheet.html | sheet Check B; slides 4, 5 | 6 picture not matching words | 'Is it heavy or light?' asks about one thing ('it') but shows two (suitcase and feather) | Reword to 'Which is heavy? Which is light?' | misleading |
| lessons/pk-compare-mass/sheet.html | sheet You Do 1, You Do 2; extra 1, 2; slides 6, 8, 10, 11, 16, 17 | 2 unfinished look | Balance pictures: objects do not sit in the pans (key and feather rest on the beam end above an empty pan, balloon string ties to the beam, cushion on slide 8 floats); beam ends do not meet the pan hangers | Put each object inside its pan and join the beam ends to the pan hangers | cosmetic |
| lessons/pk-compare-mass-spring/index.html | slide 3 (Warm-up answers 2 and 3) | 4 cut off or overlapping | Green answers "= the empty plate (on the right)" and "= the bed at night (on the right)" are printed over the pictures. | Put answer text below the pictures. | cosmetic |
| lessons/pk-compare-mass-spring/index.html | slide 12 (We Do 4); np slide 12 | 4 cut off or overlapping | The second of the 2 apples overlaps the pivot post and beam. | Shrink apples or widen the left pan so both fit in it. | cosmetic |
| lessons/pk-compare-mass-spring/sheet.html | sheet You Do 1, You Do 2, Exit; extra 1; slides 8, 12, 15, 16; np slides 8, 12, 15, 16 | 2 picture looks unfinished | Balance scale: object on the raised side (feather) and on several lowered sides (brick, 2 apples) sits on the beam end, floating above its pan with a gap. | Draw each object resting in its pan. | cosmetic |
| lessons/pk-compare-numbers-to-10/index.html | slide 12 (We Do 4); np slide 12 | 1 | "Find who has more buttons" / "Point to who has more buttons" but Sara and Ali both have 7; the planned answer is "the same", so pointing to either child is wrong | Ask "Who has more, or is it the same?" and add a "the same" choice in the pop-up | wrong |
| lessons/pk-compare-numbers-to-10/index.html | slides 10-17 (We Do 2 to Extra 2) | 4 | Number track tool from We Do 1 ("Order the dominoes...") stays open over all later slides, hiding the ten frames, votes, buttons, You Do, Exit and Extra content (may be a capture artifact) | Close tool panels on slide change | misleading |
| lessons/pk-compare-numbers-to-10/index.html | slide 9 (We Do 1); np slide 9 | 6 | Four dominoes (4/5, 5/5, 3/3, 5/4) but three single-domino boxes; two dominoes have 9 spots and need the one "9 spots" box; the np pop-up shows a number track instead of the dominoes | Use 3 dominoes (one per box) or widen the "9 spots" box for two; use a domino pop-up | misleading |
| lessons/pk-compare-size/cards.html | card big bear / small bear | 3 details don't match | "big bear" and "small bear" cards show the same-size bear face. | Draw the small bear clearly smaller than the big bear. | misleading |
| lessons/pk-compare-size/extra.html | extra 1; slide 16; np slide 16 | 6 picture vs words | "Circle the tall tower" with 3 towers (2, 6, 3 cubes): red is also tall next to green; one-answer intent is "tallest". | Say "Circle the tallest tower" or show only 2 towers. | misleading |
| lessons/pk-compose-shapes/index.html | slide 3 (Warm-up answers 3, 4) | 4 cut off/overlapping | Green answer text ('= the set on the right (9 buttons)', '= the second picture...') is drawn over the button sets and the table pictures | Place answers below the pictures or shrink pictures | cosmetic |
| lessons/pk-compose-shapes/index.html | np slide 16 (Extra 1) | 3 details don't match | Pop-up choices are 5, 6, 7 while the page shows 4, 5, 6 | Use the page's choices 4, 5, 6 | cosmetic |
| lessons/pk-compose-shapes/sheet.html | sheet Exit 1; slide 15; np slide 15 | 6 picture not matching words | 'Show the triangle with shapes. Count the pieces.' is a hands-on build on paper; 4 loose shapes are shown but there is no place to show the build or write/circle the count, and the pop-up only asks to point to shapes | Make it 'Circle the 2 shapes that make the triangle' plus number choices 2/3/4, or move the build to an observed task | misleading |
| lessons/pk-composition/index.html | np slide 9 (We Do 1) | 1 wrong or unclear count | "Count the bean bags in and out" has two answers (3 in, 2 out) and a whole of 5, but the pop-up gives one finger choice from 2/3/4 (5 not offered). | Ask one thing ("How many in the bucket?") or offer 5 for the whole. | misleading |
| lessons/pk-composition/index.html | np slide 12 (We Do 4) | 6 picture not matching words | Slide asks "Is 0 a part?" (yes/no) but the pop-up asks "Show how many on your fingers" 3/4/5. | Give yes/no cards, or reword to match. | misleading |
| lessons/pk-composition/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green "= the rectangle (in the middle)" overprints the three shape cards. | Move answer text below the shapes. | cosmetic |
| lessons/pk-composition/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Show the parts of 5." with 5 identical red dots and no loops or colors: a hands-on task with no clear paper action. | Say "Draw a loop round each part" or "Color some red, some yellow". | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | slide 12 (We Do 4) | 6 | "3 children. Give 1 apple to each child." but no children are drawn, only 3 apples | Draw 3 children (or 3 plates labeled with names) beside the apples | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | np slide 16 (Extra 1) | 3 | Pop-up shows the sheet's 1, 2, 3 cards and then a second set of choices 2, 3, 4 underneath; two different number rows for one answer (3) | Show only one row of choice cards | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | slides 13-17 (You Do to Extra 2) | 4 | Dealing tool and part-whole tool panels from We Do stay open and stack over the later slides; prompts ("Put 3 counters in the 2 fields", "Put 3 cubes in the 2 hoops") do not match the slide shown (may be a capture artifact) | Close tool panels on slide change | misleading |
| lessons/pk-composition-of-1-2-and-3/index.html | slide 3 (Warm-up answers 4); slide 2 (Warm-up 3) | 4 | Answer "= the plate with 3 apples (left)" overlaps the plates; tag "Number" overlaps the word "the" in Warm-up 3 | Add spacing below pictures; pad question text from the tag | cosmetic |
| lessons/pk-composition-of-1-2-and-3/sheet.html | sheet Exit ticket; slide 15 | 6 | "Put 3 cubes in the 2 hoops" is a hands-on task on paper; the 3 cubes are drawn stuck together beside the hoops and cannot be moved | Make it "Draw 3 dots in the 2 hoops", or keep as a hands-on task with real cubes | misleading |
| lessons/pk-composition-of-1-5/index.html | np slides 8, 9, 10 (I Do 2, We Do 1, We Do 2) | 3 details don't match | Pop-up asks "How many are outside?" but the sentence below already states both parts ("4 is a part and 1 is a part. The whole is ___") and asks for the whole, which the slide already gives (4 or 3 beanbags). | Match the pop-up to the slide question: "___ inside, ___ outside", or ask the outside count only. | misleading |
| lessons/pk-composition-of-1-5/index.html | slide 2 (Warm-up 2) | 4 overlap | Topic label "Numbers to 5" overlaps "Circle the". | Keep the topic tag clear of the prompt. | cosmetic |
| lessons/pk-composition-of-1-5/sheet.html | sheet Exit 1; slide 15 | 5 answer box | "How many are outside?" (answer 4) has no number choices or answer box; only the 1 inside beanbag is drawn. | Add 1 to 5 number cards to circle, or an answer box. | misleading |
| lessons/pk-composition-of-1-5/sheet.html | sheet Warm-up 4; slides 2-3 | 2 unfinished | Balance scale: feather and brick sit on the beam, not in the pans; pans hang loose below (same drawing as other lessons). | Put each object inside its pan. | cosmetic |
| lessons/pk-composition-of-4-and-5/index.html | np slides 9, 10, 11 (We Do 1-3) | 6 picture not matching words | Pop-up heading asks 'How many are in the pool?' but the sentence frame gives both parts ('0 is a part and 5 is a part') and asks for the whole, so it gives away the asked answer and asks a different question | Frame: '___ on the log and ___ in the pool. The whole is 5.' | misleading |
| lessons/pk-composition-of-4-and-5/index.html | slide 3 (Warm-up answers 4) | 4 cut off/overlapping | Green answer text '= the empty cup (on the right)' overlaps the cup pictures | Move answer below pictures | cosmetic |
| lessons/pk-composition-of-4-and-5/sheet.html | sheet Exit 1; slide 15 | 5 answer box | 'How many are in the pool?' has no answer box or number choices; the five frame shows only the 2 on the log | Add 2/3/4 number choices or an answer box | misleading |
| lessons/pk-composition-of-6-7-and-8/index.html | slide 3 (Warm-up answers 4) | 4 cut off or overlapping | Green "= the picture on the right (the ball is on the box)" overprints the two box pictures. | Move answer text below the pictures. | cosmetic |
| lessons/pk-composition-of-6-7-and-8/sheet.html | sheet You Do 1, You Do 2, Exit; slides 6, 8, 15 | 4 cut off or overlapping | Lowest ladybug spot on the left wing sits on the body outline, half outside the body; easy to miss when counting. | Move that spot inside the wing. | cosmetic |
| lessons/pk-composition-to-10/index.html | slide 17 (Extra 2) | 3 | Part-whole tool from Extra 1 stays open with whole 6 and prompt "Use counters on the mat to show the other part" while Extra 2 asks to show 8 (may be a capture artifact) | Close tool on slide change or give Extra 2 its own tool with whole 8 | misleading |
| lessons/pk-composition-to-10/index.html | slide 3 (Warm-up answers 3); slide 2 (Warm-up 4) | 4 | Answer "= the second picture (the ball is under the table)" is written over the two table pictures; tag "Compare numbers" overlaps "with" in Warm-up 4 | Put answer below the pictures; pad question text from the tag | cosmetic |
| lessons/pk-composition-to-10/sheet.html | sheet You Do 2 (first plate) | 2 | The 7-dot plate packs the dots into the top-left in a lopsided 3-2-2 shape that is hard to subitize and touches | Use a clear 7 pattern (e.g. 4 and 3, or dice 6 plus 1) centered on the plate | cosmetic |
| lessons/pk-conceptual-subitising/index.html | slides 7, 8, 12 (I Do 1-2, We Do 4); np slides 8, 12 | 4 overlap | Big dots spill over the green frame borders (dots cut by or sitting on the frame line). | Shrink the dots or enlarge the frames so each dot sits fully inside. | cosmetic |
| lessons/pk-conceptual-subitising/index.html | slide 2 (Warm-up 3); slide 3 (Warm-up answers 4) | 4 overlap | Topic label "Number" overlaps "Circle how"; answer text "= the rectangle (in the middle)" is printed over the shapes. | Keep topic tag clear of prompt; put answer below the picture. | cosmetic |
| lessons/pk-conceptual-subitising-to-10/index.html | slide 3 (Warm-up answers 3) | 4 cut off/overlapping | Green answer '= the picture on the right (the moon)' overlaps the day/night pictures | Move answer below pictures | cosmetic |
| lessons/pk-conceptual-subitising-to-10/index.html | np slide 2 (Warm-up 1) | 2 unfinished look | Choice card 11 has no dot frame under it while 9 and 10 do | Add a dot frame (two ten frames) to 11 or drop dot frames for all | cosmetic |
| lessons/pk-conceptual-subitising-to-10/index.html | np slide 17 (Extra 2) | 6 picture not matching words | 'Tell me your 2 parts.' but the frame is 'It is ___.' with one blank | Frame: '___ and ___ make 10.' | cosmetic |
| lessons/pk-conceptual-subitising-to-10/sheet.html | sheet Exit 1; slide 15 | 4 cut off/overlapping | Exit item crams two tasks into one ('1. Explain: I see ___ and ___... 2. Show 10 in 2 parts.') after the item badge; the plate and the empty ten frame are not tied to their task | Split into Exit 1 (plate) and Exit 2 (ten frame) | misleading |
| lessons/pk-conceptual-subitising-to-5/index.html | slide 3 (Warm-up answers 2) | 4 cut off or overlapping | Green "= the empty plate (on the right)" overprints the two plates. | Move answer text below the pictures. | cosmetic |
| lessons/pk-conceptual-subitising-to-5/index.html | np slide 14 (Exit 1) | 3 details that don't match | Dot tool shows 1 red + 4 blue, sheet/slide show 1 red + 4 yellow. | Use yellow in the tool or match colors on the sheet. | cosmetic |
| lessons/pk-conceptual-subitising-to-5/sheet.html | sheet Exit 1; slide 14 | 6 picture not matching words | "Show what you see." with a plate of 4 yellow + 1 red dots, but no number cards, boxes or sentence to answer on paper. | Add number choices (3/4/5) or "I see __ and __" boxes. | misleading |
| lessons/pk-conceptual-subitising-to-5/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 2 picture looks unfinished | Balance: brick floats above the lowered right pan (sits on beam end). | Rest the brick in the pan. | cosmetic |
| lessons/pk-continue-patterns-beyond-10-10-13/index.html | np slide 12 (We Do 4) | 5 | Pop-up "Point to show your answer" shows only the track 9, 10, 11, ?, 13 with no answer cards, so a non-writing child has nothing to point to | Add choice cards 11, 12, 14 | misleading |
| lessons/pk-continue-patterns-beyond-10-10-13/index.html | np slide 16 (Extra 1) | 3 | Pop-up shows the sheet's 13 and 10 cards and a second row of choices 12, 13, 14; two answer rows for one question | Show one row of choices | misleading |
| lessons/pk-continue-patterns-beyond-10-10-13/index.html | slide 11 (We Do 3) | 6 | "Roll the dice. Count on to 13." but no dice is shown, only a 1 to 13 track with 10 circled | Add a dice picture (or reword to "Start at 10. Count on to 13.") | cosmetic |
| lessons/pk-continue-patterns-beyond-10-10-13/index.html | slide 3 (Warm-up answers 3 and 4) | 4 | Green answers are written over the pattern strips and the ladybugs | Put the answer line below the pictures | cosmetic |
| lessons/pk-continue-patterns-beyond-10-10-13/sheet.html | sheet Exit ticket; slide 15 | 3 | Words say "Count on: 11, 12, ___" (one blank) but the track is 9, 10, ?, 12, ? with two blanks, so 11 is hidden and two answers are needed | Show the track 10, 11, 12, ? (one blank for 13) | misleading |
| lessons/pk-continue-patterns-beyond-10-14-20/index.html | np slides 9, 10 (We Do 1, We Do 2) | 3 details don't match | Slide asks "16 comes after ___ and before ___" (two answers: 15 and 17), but the pop-up says "Point to the number that shows how many" with one pick from 15/16/17, and 16 is the given number. | Ask "What comes after 16? What comes before 16?" as two picks, with prompt text matching the slide. | misleading |
| lessons/pk-continue-patterns-beyond-10-14-20/index.html | slide 2 (Warm-up 3, 4); slide 3 (Warm-up answers 4) | 4 overlap | Topic labels "Numbers to 20" and "Bonds to 10" overlap the prompts; on slide 3 the answer "= 3 (7 and 3 make 10)" overlaps the 7 card. | Keep topic tags clear of prompts; put answer text below the picture. | cosmetic |
| lessons/pk-continue-patterns-beyond-10-14-20/index.html | slide 12 (We Do 4); slide 7-8 (I Do) | 6 picture vs words | "Which birthday card is missing?" shows a plain number track, no cards; I Do "The kangaroo takes a tower" shows no kangaroo. | Drop the story words or draw the cards/kangaroo. | cosmetic |
| lessons/pk-continue-patterns-beyond-10-14-20/index.html | np slide 16 (Extra 1) | 3 details don't match | Pop-up choices 19/20/21 differ from the printed choices 20/18 shown just above them. | Use the printed choices in the pop-up. | cosmetic |
| lessons/pk-copy-2-d-shape-pictures/index.html | slide 8 (I Do 2); np slide 8 | 1 wrong/unclear count | 'Copy the dog. Same shapes, same places.' The piece tray shows 1 rectangle body, 1 circle, only 1 triangle and only 1 leg, but the dog needs 3 triangles (2 ears, tail) and 2 legs; the on-board blocks tool also offers only pattern blocks (no circle or long rectangle), so the dog cannot be copied | Show all 7 pieces (body, head, 3 triangles, 2 legs) and give the tool circle and rectangle pieces | misleading |
| lessons/pk-copy-2-d-shape-pictures/index.html | slide 5 (Check answers B) | 4 cut off/overlapping | Green answer text 'the red triangle (at the top)' is drawn over the shape strip and the yellow circle | Move the answer below the strip | cosmetic |
| lessons/pk-copy-2-d-shape-pictures/sheet.html | sheet Warm-up 4; slides 2, 3 | 2 unfinished look | Balance: feather floats above the right pan and the beam runs through the teddy instead of ending at the pan hanger | Seat objects in the pans and join beam ends to hangers | cosmetic |
| lessons/pk-copy-and-continue-patterns/cards.html | cards page | 3 details that don't match | Lesson cards are only red and blue, but Extra 1 uses yellow and You Do 2 uses apple/banana. | Add a yellow card (and apple/banana cards) or note those are drawn. | cosmetic |
| lessons/pk-copy-and-continue-patterns/index.html | np slide 17 (Extra 2) | 3 details that don't match | Extra 2 beads are red, blue, red, blue ... (AB), but the pattern tool opens ABBA (red, blue, blue, red, red, blue, blue, red, ?, ?, ?). Child would build the wrong next 3. | Set the tool to AB, red/blue, with 3 boxes. | wrong |
| lessons/pk-copy-and-continue-patterns/index.html | np slide 8 (I Do 2); np slide 16 (Extra 1) | 3 details that don't match | Tool colors differ from the picture: I Do 2 beads blue, blue, yellow but cubes red, red, blue; Extra 1 cubes red, yellow, yellow but tool red, blue, blue. | Match tool colors to the picture. | cosmetic |
| lessons/pk-copy-and-continue-patterns/sheet.html | sheet Exit 1; slide 15 | 3 details that don't match | Prompt reads "(1) 1. Show the same pattern. 2. Show the next 2." with a numbered badge plus inner numbers; the next-2 question marks are on the top string while the copy row has no room for the next 2. | Drop inner numbering; say "Copy the pattern below. Then show the next 2 on top." | cosmetic |
| lessons/pk-copy-and-continue-simple-patterns/index.html | np slides 7, 12, 13, 15, 17 (Pattern maker tool) | 3 | Pattern maker tool data does not match the problem: I Do 1 (clap, jump) and We Do 4 (shell, feather) open an apple/ball pattern; Exit ticket (blue, yellow train) opens red/blue cubes; Extra 2 (red, white circles) opens red circle/blue square | Load each tool with the same items and colors as its problem | misleading |
| lessons/pk-copy-and-continue-simple-patterns/index.html | np slides 8, 9, 11 (I Do 2, We Do 1, We Do 3) | 5 | "Point to what comes next" pop-up shows the pattern and a ? box but no choice cards, so there is nothing to point to | Add 2 or 3 choice cards (e.g. apple, banana, star) | misleading |
| lessons/pk-copy-and-continue-simple-patterns/index.html | slides 8-17 | 4 | Pattern maker panel stays open over every slide from I Do 2 on, covering the problems; its prompt does not match the slide shown (may be a capture artifact) | Close tool panels on slide change | misleading |
| lessons/pk-copy-and-continue-simple-patterns/index.html | slide 3 (Warm-up answers 4); slide 2 (Warm-up 2) | 4 | Answer "= the set on the right (5 cookies)" is written over the cookie sets; tag "Matching" overlaps "the" | Put answers below pictures; pad question text from the tag | cosmetic |
| lessons/pk-create-own-maps-and-plans-from-story-situations/cards.html | card egg | 2 unfinished | "egg" card has no picture while the "chick" card has one. | Add the egg drawing used on the sheet. | cosmetic |
| lessons/pk-create-own-maps-and-plans-from-story-situations/extra.html | extra 1; slide 16; np slide 16 | 1 wrong count/answer | "Circle where the map leads": key is the cave, but no cave is drawn on the map; the dotted path ends beside the trees, so a child will circle the tree choice. | Draw the cave at the end of the dotted path (and move the trees earlier on the path). | wrong |
| lessons/pk-create-own-maps-and-plans-from-story-situations/index.html | slide 5 (Check answers B); slide 2 (Warm-up 2, 4) | 4 overlap | Answer text "the egg, at the top (first the egg, then the chick)" is printed over the chick picture; topic labels "Number" and "Pattern" overlap the prompts on slide 2. | Put answer text below the pictures; keep topic tags clear. | cosmetic |
| lessons/pk-create-own-maps-and-plans-from-story-situations/sheet.html | sheet Check A; slides 4-5 | 6 picture vs words | "Find what you pass first on the way": the map has a straight road with no start point or direction marked; key "the shop" depends on starting at the house, which is not shown. | Mark the start (person or arrow at the house) and the direction of travel. | misleading |
| lessons/pk-create-own-maps-and-plans-from-story-situations/sheet.html | sheet You Do 2; sheet Exit 1 | 6 picture vs words | Map paths have no start marker or direction, so "what comes after the river" (key mud) and "the end of the map path" (key park; school is at the other end) can be read both ways. | Add a start figure or arrow at the start of each path. | misleading |
| lessons/pk-create-own-maps-from-familiar-places/cards.html | cards 1, 2 (house, school) | 3 details don't match | House and school cards are text only while apple and pear cards have pictures; prereaders cannot use them | Add the house and school pictures used on the maps | misleading |
| lessons/pk-create-own-maps-from-familiar-places/extra.html | extra 1; slide 16; np slide 16 | 6 picture not matching words | 'Circle what Sara passes first' but Sara, her start and her direction are not shown on the page; on the pop-up one tap zone covers house, trees and park together, so the answer cannot be told apart | Mark Sara at the house with an arrow toward the school, and give the trees and park their own tap zones | misleading |
| lessons/pk-create-own-maps-from-familiar-places/index.html | slide 5 (Check answers A, B); slide 3 (Warm-up answers 4) | 4 cut off/overlapping | Green answer text is printed on top of the model pictures and the house/school pictures (slide 5) and over the fruit choices (slide 3); slide 5 is barely readable | Shrink pictures and place answers below them | misleading |
| lessons/pk-create-own-maps-from-familiar-places/index.html | slide 10 (We Do 2); np slide 10 | 2 unfinished look | 'Find the carpet on our class map': the carpet is drawn as an empty dashed blue box, which reads as a placeholder or a box to draw in | Draw a solid colored rug | misleading |
| lessons/pk-create-own-maps-from-familiar-places/index.html | np slide 4 (Check A) | 4 cut off/overlapping | Pop-up tap zones are drawn as two tall dashed columns that slice through the 'map' card, so the map looks split in half | Keep the map outside the tap zones | cosmetic |
| lessons/pk-create-own-maps-from-familiar-places/sheet.html | sheet Check B | 6 picture not matching words | 'Circle what comes first' shows a house above a school with no route or story; slide 4 adds 'house or school' but the sheet does not | Add the slide's words and a road with an arrow from house to school | misleading |
| lessons/pk-create-own-maps-from-familiar-places/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | '1. Show the way on the map. 2. Explain what is first.' gives no start or end (way from where to where?); map has house, shop, trees, school; two tasks crammed into one item | Say 'Draw the way from the house to the school' and split the second task out | misleading |
| lessons/pk-create-own-maps-from-familiar-places/sheet.html | sheet Warm-up 3; slides 2, 3 | 2 unfinished look | Balance: brick sits above the beam end, not in the right pan; leaf hovers over left pan | Seat objects in the pans | cosmetic |
| lessons/pk-create-own-pattern-rules/index.html | np slide 8 (I Do 2) | 3 details that don't match | Rule is "stick, stone, stone" but the pattern tool shows apple, ball, ball. | Use stick and stone pictures in the tool. | misleading |
| lessons/pk-create-own-pattern-rules/index.html | np slide 16 (Extra 1); np slide 4 (Check A) | 4 cut off or overlapping | Pointing zones cut across the pictures: on Extra 1 the "rule" box straddles both answer bands; on Check A the top dot row is split into the two zones. | Make only the answer cards tappable zones. | misleading |
| lessons/pk-create-own-pattern-rules/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green "= the second picture (the ball is under the table)" overprints the two table pictures. | Move answer text below the pictures. | cosmetic |
| lessons/pk-create-own-pattern-rules/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 2 picture looks unfinished | Balance: melon floats above the lowered right pan. | Rest the melon in the pan. | cosmetic |
| lessons/pk-create-simple-patterns/index.html | np slides 9, 11 (We Do 1, We Do 3) | 5 | "Make your own pattern" pop-ups show empty ? boxes with "The child points to the answer" but no cards to point to or place | Give clap/jump (or red/green) cards the child can tap into the boxes | misleading |
| lessons/pk-create-simple-patterns/index.html | np slides 12, 14, 15; slides 13-15 | 3 | Tools do not match the tasks: You Do opens a "Picture count / How many?" tool; Exit ticket (red and yellow) opens a red/blue cube pattern maker; prompt "Put a counter on a pattern" shows on You Do answers, Exit and Extra (panels also persist across slides, may be a capture artifact) | Use a pattern maker with the problem's own colors; close tools on slide change | misleading |
| lessons/pk-create-simple-patterns/sheet.html | sheet You Do 2; slide 13 answer | 1 | "Circle the mistake" in apple, banana, apple, banana, banana, apple: the key is the 5th picture, but against A-B-A-B-A-B both the 5th and 6th are wrong, so a child circling the 6th apple is also reasonable (same style in I Do 2 and We Do 2) | Make only one item break the pattern, e.g. apple, banana, apple, banana, banana, banana (only the 5th is wrong) | misleading |
| lessons/pk-create-sorting-rules/index.html | slide 12 (We Do 4); np slide 12 | 6 picture vs words | "Make a rule for pens and pencils": the drawn set includes a red crayon-like item that is neither a pen nor a pencil, and the sorting tool for this problem uses colored cubes, not pens and pencils. | Draw only pens and pencils, and give the tool pen/pencil pictures. | misleading |
| lessons/pk-create-sorting-rules/index.html | np slides 8, 9 (I Do 2, We Do 1) | 3 details don't match | "Guess my rule" pop-ups end with "The child points to the answer", but there is nothing to point to (the answer is a spoken rule). | Use the say-it frame "My rule is: all the ___." | cosmetic |
| lessons/pk-decompose-shapes/index.html | slide 10 (We Do 2); np slide 10 | 6 picture not matching words | 'Fold the square corner to corner' but the result shows 2 separate triangles, as if cut; folding gives 1 triangle (2 layers) | Say 'Cut the square corner to corner', or show the single folded triangle | misleading |
| lessons/pk-decompose-shapes/index.html | slide 3 (Warm-up answers 4) | 4 cut off/overlapping | Green answer '= the dark picture (moon and stars)' overlaps the day/night pictures | Move answer below pictures | cosmetic |
| lessons/pk-deepen-understanding/index.html | slide 3 (Warm-up answers 3 and 4) | 4 cut off or overlapping | Green answers "= the picture on the right (the moon)" and "= the second picture (the ball is under the table)" overprint the pictures. | Move answer text below the pictures. | cosmetic |
| lessons/pk-deepen-understanding/index.html | np slide 2 (Warm-up 1) | 3 details that don't match | Choice card "11" has no ten-frame dot strip while 9 and 10 do. | Add dots to 11 or remove from all. | cosmetic |
| lessons/pk-describe-position/index.html | slide 11 (We Do 3); np slide 11; extra 1 (top picture) | 2 | The duck "on the box" floats above the box lid with a gap (and the Extra 1 top duck floats above the chair seat), so "on" is not clearly shown | Sit the duck directly on the lid / seat | misleading |
| lessons/pk-describe-position/index.html | slide 12 (We Do 4); np slide 12; slides 13-16 | 3 | "Listen and move teddy" slide shows a box and a teddy, but the tool shows a table, a teddy and "next to"; the tool panel then stays open over You Do, Exit and Extra (may be a capture artifact) | Make the tool scene match the slide (box) and close it on slide change | misleading |
| lessons/pk-describe-position/index.html | np slide 16 (Extra 1); slide 17 | 3 | Extra 1 (duck under the chair) opens the table tool with a ball; slide 17 prompt "Use counters to show the duck under the chair" sits over Extra 2 (teddy behind the box) | Give Extra 1 a chair-and-duck scene; close tools on slide change | misleading |
| lessons/pk-describe-position/index.html | np slide 17 (Extra 2) | 4 | The first two teddy-and-box pictures share one dashed choice box and the third has its own, so the child cannot pick the "behind" picture on its own | Give each picture its own choice box | misleading |
| lessons/pk-describe-position/index.html | slide 3 (Warm-up answers 4); slide 2 (Warm-up 4) | 4 | Answer "= the car (in the middle)" overlaps the choice cards; tag "Patterns" overlaps "Circle" | Space answer below cards; pad the question text | cosmetic |
| lessons/pk-describe-position/sheet.html | sheet You Do 1 | 2 | The cats are heads only (no body), so "on the table" vs "under the table" looks unfinished | Draw whole cats | cosmetic |
| lessons/pk-describe-positions/index.html | np slide 15 (Extra 1) | 3 details don't match | Pointing zones are vertical columns (each spans a banana, a strawberry and a pear), so the child cannot point to the strawberry row as one answer. | Make the tap zones the three shelves (rows). | misleading |
| lessons/pk-describe-positions/index.html | slide 9 (We Do 1); sheet Exit 1; slide 14 | 4 overlap | Tree trunks overlap the slide and the swing frame (swing top bar crosses a tree trunk). | Space the trees so they sit behind, not across, the slide and swing. | cosmetic |
| lessons/pk-describe-positions/sheet.html | sheet You Do 1; np slide 12 | 6 picture vs words | "Circle the dog under the bench": the right-hand dog's head is drawn on top of the lower seat plank (in front of the bench), not under it; the left dog sits on the top rail, so "under" is not clearly shown. | Draw the dog fully below the seat, between the legs, with no overlap. | misleading |
| lessons/pk-describe-positions/sheet.html | sheet Warm-up 2; slides 2-3 | 2 unfinished | Balance scale: feather and teddy sit on the beam, pans hang loose below (shared drawing). | Put each object inside its pan. | cosmetic |
| lessons/pk-double-to-8-find-a-double/index.html | slide 7 (I Do 1) | 1 wrong/unclear count | Each hand meant to show 2 has 2 tall fingers plus short finger stubs, so the count per hand is unclear | Replace with dot cards or clear 2-finger pictures | misleading |
| lessons/pk-double-to-8-find-a-double/sheet.html | sheet Warm-up 1; slides 2, 3 | 1 wrong/unclear count | Hand drawn with 3 tall fingers plus a short 4th finger stub and a folded thumb; reads as 3 or 4, answer is 3 | Replace with a clear 3-finger picture (hands being replaced anyway) | misleading |
| lessons/pk-double-to-8-make-a-double/index.html | np slide 8 (I Do 2) | 1 wrong or unclear count | 4 dots go into the doubling pot ("What comes out?" = 8 dots), but the choices are 1/2/3 and the key is 2 ("2 dice of 4"). 8 is not offered. | Offer 7/8/9 with key 8, matching the other pot problems. | wrong |
| lessons/pk-double-to-8-make-a-double/index.html | np slide 14 (Exit 1) | 1 wrong or unclear count | Exit says "Make the double. Count all." (4 and 4 = 8) but the finger choices are 3/4/5 and the key is 4. | Offer 7/8/9 with key 8, or reword to "How many more?" | wrong |
| lessons/pk-double-to-8-make-a-double/index.html | slide 3 (Warm-up answers 2) | 4 cut off or overlapping | Green "= the bottom pair (2 red socks)" overprints the sock pictures. | Move answer text below the pictures. | cosmetic |
| lessons/pk-double-to-8-make-a-double/sheet.html | sheet You Do 2 | 6 picture not matching words | "Put 4 in the pot. Circle what comes out." The sheet never says it is a doubling pot (slides do), so 8 is not deducible from the page. | Say "Put 4 in the doubling pot." | misleading |
| lessons/pk-double-to-8-make-a-double/sheet.html | sheet Check A; slide 4; slide 5 | 2 picture looks unfinished | Thumb up / thumb down answer icons are tiny crude hand drawings (thumb barely readable at sheet size). | Replace with clear yes/no (or check/cross) icons (hands being replaced). | cosmetic |
| lessons/pk-doubles-to-10-find-a-double/ | whole lesson | 2 | Lesson has no Extra Practice page (no extra.html, no Extra slides) unlike the other PK4 lessons | Add an Extra Practice page (e.g. find double 2, draw a double) | cosmetic |
| lessons/pk-doubles-to-10-find-a-double/index.html | np slide 12 (We Do 4) | 4 | The three partner dice (3, 4, 5) sit inside one shared dashed choice box, so the child cannot select the matching 4 on its own | Give each dice its own choice box | misleading |
| lessons/pk-doubles-to-10-find-a-double/index.html | slides 8-15 | 4 | Fingers / ten-frame / tower tools stay open and stack over We Do, You Do and Exit; slide 9 We Do 1 (hand showing 3) carries the prompt "Show double 4." and slides 10-15 "Show double 3." (may be a capture artifact) | Close tools on slide change; check each We Do tool prompt matches its slide | misleading |
| lessons/pk-doubles-to-10-find-a-double/index.html | np slide 4 (Check A) | 3 | Pop-up shows the sheet's small 3, 4, 5 cards and then a second row of 3, 4, 5 choice cards; two answer rows | Show one row of choices | cosmetic |
| lessons/pk-doubles-to-10-find-a-double/sheet.html | sheet Exit ticket part 1; slide 15 | 6 | "Show double 4 on your fingers" is a hands-on task on the printed exit ticket with nothing to mark | Mark part 1 as teacher-observed or move it to the slide only | cosmetic |
| lessons/pk-doubles-to-10-make-a-double/index.html | np slide 15 (Exit 1) | 1 wrong count | Exit "Show double 3 on the ten frame. Count it." (answer 6) pop-up offers only 2, 3, 4: the right answer is not a choice. | Offer 5, 6, 7 (or 4, 6, 8). | wrong |
| lessons/pk-doubles-to-10-make-a-double/index.html | np slide 12 (We Do 4) | 6 picture vs words | "Point to 2 equal parts of 8" shows an empty ten frame: there are no parts to point to. | Show 8 counters (4 and 4 in two colors) or make it a build task. | misleading |
| lessons/pk-doubles-to-10-make-a-double/sheet.html | sheet Warm-up 3; slides 2-3 | 2 unfinished | Balance scale: feather and brick sit on the beam; pans hang loose below (shared drawing). | Put each object inside its pan. | cosmetic |
| lessons/pk-doubles-to-10-make-a-double/sheet.html | sheet You Do 1 | 4 overlap | Two ladybird spots on the left wing overlap the body outline (cut by the edge). | Move the spots inside the wing. | cosmetic |
| lessons/pk-even-and-odd-sharing/extra.html | extra 1; slide 15; np slide 15 | 1 wrong/unclear count | 'Count each plate. Circle even or odd.' Each plate has 3 (odd) but the whole is 6 (even), so both answers can be argued; counters also overlap each other on the plates | Ask 'Count all the counters. Is it even or odd?' and space the counters | wrong |
| lessons/pk-even-and-odd-sharing/index.html | slide 3 (Warm-up answers 2, 3) | 4 cut off/overlapping | Green answer text overlaps the glass pictures and the table pictures | Move answers below pictures | cosmetic |
| lessons/pk-even-and-odd-sharing/index.html | slide 11 (We Do 3) | 6 picture not matching words | 'Match each card to a hoop': the 4 card already sits above 'even' and the 7 card above 'odd', giving the match away; prompt has inline '1.' '2.' | Put the number cards in a separate row, mixed order, away from the labels | cosmetic |
| lessons/pk-even-and-odd-sharing/sheet.html | sheet You Do 2; slides 12, 13 | 6 picture not matching words | 'Count each plate. Circle even or odd.' Each plate has 2 (even) but the answer (slide 13) is odd for the total 5; wording points the child at the plates | Ask 'Count all the counters. Is it even or odd?' | misleading |
| lessons/pk-even-and-odd-sharing/sheet.html | sheet Check A; slides 4, 5 | 6 picture not matching words | Yes/no thumbs are placed one beside each plate (thumbs-up next to plate 1, thumbs-down next to plate 2), so they read as labels for the plates rather than a yes/no choice for 'the same?' | Put the yes/no choices together in a row under both plates | misleading |
| lessons/pk-even-and-odd-sharing/sheet.html | sheet Exit 1; slide 14 | 5 answer box | 'Show 8 counters in 2 groups. Explain: odd or even.' gives plates to draw on but no even/odd choice to circle | Add even/odd choice chips as in You Do 2 | misleading |
| lessons/pk-explain-shape-arrangements/index.html | slide 8 (I Do 2) | 6 picture not matching words | "Where is the blue square now?" but the board is identical to slide 7; nothing has moved. | Move the blue square to a new place on slide 8. | misleading |
| lessons/pk-explain-shape-arrangements/index.html | slide 3 (Warm-up answers 4) | 4 cut off or overlapping | Green "= the red tower (in the middle)" overprints the towers. | Move answer text below the towers. | cosmetic |
| lessons/pk-explain-shape-arrangements/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 6 picture not matching words | "Circle the taller tower" but 3 towers are drawn (comparative used for 3). | Say "tallest", or show only 2 towers. | misleading |
| lessons/pk-explain-shape-arrangements/sheet.html | sheet Warm-up 1; slide 2; slide 3 | 2 picture looks unfinished | Hand for "Count the fingers": 4 stick fingers on a block palm with the thumb a floating circle (key 4); unclear if the thumb counts. | Replace hand with a clear picture (hands being replaced). | misleading |
| lessons/pk-explore-capacity/index.html | np slide 14 (Exit ticket) | 4 | "Point to the one that holds more" puts the cup, the 3 stones and the bowl inside one shared dashed choice box, so the cup and bowl cannot be chosen separately | Give the cup and the bowl each their own choice box and drop the stones | misleading |
| lessons/pk-explore-capacity/index.html | slides 13-16 | 4 | Measuring tool ("Use real cups to show the water.") stays open over You Do answers, Exit and both Extra slides, hiding them (may be a capture artifact) | Close tools on slide change | misleading |
| lessons/pk-explore-capacity/index.html | slide 3 (Warm-up answers 2); np slide 15 (Extra 1) | 4 | Answer "= the plate on the right (no cookies)" written over the plates; Extra 1 pop-up shows two rows of 3, 4, 5 cards | Space answer below; show one choice row | cosmetic |
| lessons/pk-explore-capacity/sheet.html | sheet Exit ticket part 1; slide 14 | 6 | "Fill the cup with stones. Count." is a hands-on task on paper; the 3 drawn stones sit beside a cup that is drawn too small to hold them | Mark part 1 as a hands-on task with real cups, keep only "Circle the one that holds more" on paper | misleading |
| lessons/pk-explore-capacity/sheet.html | sheet Check B; slide 4 | 5 | "Count the stones. How many?" has no number cards or answer box to circle or write in | Add number cards 3, 4, 5 to circle | cosmetic |
| lessons/pk-explore-even-and-odd/sheet.html | sheet Exit 1; slide 15; np slide 15 | 6 picture vs words | "Show the counters in pairs. Explain: odd or even." shows two groups (4 red, 5 blue) but asks one question; the pop-up says "Point to show your answer" with the two groups as choices, which has no single right answer. | Ask about each group ("Is the red group odd or even? The blue group?") and use odd/even cards in the pop-up. | misleading |
| lessons/pk-explore-even-and-odd/sheet.html | sheet You Do 3; slides 7, 9, 12 | 4 overlap | Alien eyes on the top row sit across the head outline (the green 4-eyed alien's outer eyes are cut by the edge). | Shrink or lower the eyes so all sit inside the head. | cosmetic |
| lessons/pk-explore-grouping/index.html | np slide 10 (We Do 2) | 6 picture not matching words | 'Groups of 3. Any left over?' pop-up tap zones are 5 columns of 2 chicks, which do not match groups of 3 or a single left-over chick | Use number choices (0/1/2 left over) or zones for 3, 3, 3, 1 | misleading |
| lessons/pk-explore-grouping/index.html | slide 3 (Warm-up answers 2, 4) | 4 cut off/overlapping | Green answer text overlaps the house pictures and the dominoes | Move answers below pictures | cosmetic |
| lessons/pk-explore-grouping/sheet.html | sheet Exit 1; slide 15; np slide 15 | 6 picture not matching words | 'Draw 2 sheep in each field' but there are 4 fields and only 6 sheep (8 would be needed); 'count the fields you use' then expects 3, and there is no place to record the count | Say 'Put the 6 sheep 2 in a field. How many fields do you use?' and add 2/3/4 choices | misleading |
| lessons/pk-explore-height/index.html | slide 3 (Warm-up answers 4) | 4 cut off or overlapping | Green "= the middle domino (3 and 3)" overprints the dominoes. | Move answer text below the dominoes. | cosmetic |
| lessons/pk-explore-height/index.html | slide 10 (We Do 2); np slide 10 | 6 picture not matching words | "Find the taller tower" but 4 things stand in a row (boy, blue tower, red tower, girl); the boy and girl look like part of the comparison. | Label the 2 towers or move the children aside. | cosmetic |
| lessons/pk-explore-height/sheet.html | sheet Warm-up 2; slide 2; slide 3 | 2 picture looks unfinished | Balance: leaf stands on the raised beam end above its pan; brick sits on the beam above the lowered pan. | Rest each object in its pan. | cosmetic |
| lessons/pk-explore-height/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Show the tall tower. Show the short tower." on paper with a "1. ... 2." inner numbering; "show" is a hands-on verb, nothing to do on paper. | Say "Circle the tall tower. Put a cross on the short tower." | cosmetic |
| lessons/pk-explore-length/index.html | np slide 11 (We Do 3) | 3 | Sort pop-up shows the straw as a word-only card "straw" while the slide draws a pink straw (the key card in We Do 4 has a picture) | Put the straw picture on the card | cosmetic |
| lessons/pk-explore-length/index.html | slide 3 (Warm-up answers 2 and 4); slide 2 (Warm-up 3) | 4 | Answers "= the bottom pair (2 red shoes)" and "= the picture on the right (the cat is next to the box)" are written over the pictures; tag "Number" overlaps "the" | Put answers below the pictures; pad the question text | cosmetic |
| lessons/pk-explore-mapping/index.html | slide 8 (I Do 2); np slide 8 | 3 details don't match | "Find the playground next to the school": the arrow points into the school building (cream block), not the orange playground. | Point the arrow at the orange playground. | misleading |
| lessons/pk-explore-mapping/index.html | np slide 9 (We Do 1) | 3 details don't match | Sentence frame "I can see a parking ___." is odd (answer "lot"), unlike the other frames. | Use "I can see the ___." (parking lot). | cosmetic |
| lessons/pk-explore-mapping/index.html | slide 12 (We Do 4) | 3 details don't match | The dashed route from the school door runs along the road and up into the garden; it travels on the road surface and crosses the road without the crosswalk start point being clear. | Draw the route along the sidewalk to the crosswalk, then across. | cosmetic |
| lessons/pk-explore-mapping/sheet.html | sheet You Do 1-4, Exit; slides 6-12 | 2 unfinished | The map has no labels and the school is a plain cream block with two gray squares; the "playground" (orange block) has a ring and a tube, so neither the school nor the playground is recognizable for 4-year-olds. | Add simple labels or icons (school with roof/flag, slide and swing on the playground). | misleading |
| lessons/pk-explore-mapping/sheet.html | sheet You Do 3; slide 14 answer | 6 picture vs words | "Circle the place next to the parking lot": the road is also next to the parking lot (directly below), and the key accepts only the garden. | Say "next to the parking lot, on the same side of the road" or accept garden or road. | misleading |
| lessons/pk-explore-own-pattern-rules/extra.html | extra 2; slide 17 | 6 picture not matching words | 'Color the cubes' but the boxes are empty dashed squares (no cubes drawn), and with shells and stones there is no color to copy | Say 'Draw or color the same rule in the boxes' or draw outline cubes | cosmetic |
| lessons/pk-explore-own-pattern-rules/index.html | slide 10 (We Do 1); np slide 9 | 3 details don't match | On-board pattern maker opens with red, blue, yellow cubes while the slide pattern is purple, red, green jewels | Preset the tool to purple, red, green | cosmetic |
| lessons/pk-explore-own-pattern-rules/index.html | slide 3 (Warm-up answers 4) | 4 cut off/overlapping | Green answer text overlaps the day/night pictures | Move answer below pictures | cosmetic |
| lessons/pk-explore-sharing/index.html | np slide 11 (We Do 3) | 6 picture not matching words | "How can we make it fair?" (5 and 3 cookies) is a point-to-answer pop-up, but there is nothing to point to; the answer is an action (move 1 cookie). | Offer choice cards (e.g. "move 1", "move 2") or use the equal groups tool. | misleading |
| lessons/pk-explore-sharing/index.html | slide 3 (Warm-up answers 2) | 4 cut off or overlapping | Green "= the 2 squares (one is turned)" overprints the shape cards. | Move answer text below the shapes. | cosmetic |
| lessons/pk-explore-sharing/index.html | np slide 9 (We Do 1); np slide 10 (We Do 2) | 6 picture not matching words | Pop-up reads "Show yes or no: how do you know?"; "how do you know" cannot be answered with yes/no. | Use "Show yes or no: is it fair?" (as on Extra 1). | cosmetic |
| lessons/pk-explore-sharing/sheet.html | sheet Warm-up 1; slide 2; slide 3 | 2 picture looks unfinished | Hand for "Count the fingers" (key 5): 4 stick fingers with a detached-looking thumb and a flat cut-off wrist. | Replace hand (hands being replaced). | cosmetic |
| lessons/pk-explore-simple-patterns/extra.html | extra 2; slide 17; np slide 17 | 2 | "Complete the stripes": the dashed slots to color are narrower than the drawn red and white stripes and split the remaining space unevenly, so the stripe width to continue is unclear | Make the dashed slots the same width as the red and white stripes | misleading |
| lessons/pk-explore-simple-patterns/index.html | np slide 12 (We Do 4) | 6 | Pop-up says "Point to a pattern in our classroom" but shows 4 patterned T-shirts (all are patterns, so every choice is right); the slide reads "Find a pa..." with shirts | Say "Point to a pattern" (any shirt) or add a plain shirt; keep the classroom search as a spoken task | misleading |
| lessons/pk-explore-simple-patterns/index.html | slides 12-17; np slide 11 | 3 | Pattern maker titled "Clap, jump" shows red/blue cubes, not clap and jump cards, and stays open over We Do 4, You Do, Exit and both Extra slides (may be a capture artifact) | Load clap/jump pictures in the tool and close it on slide change | misleading |
| lessons/pk-explore-simple-patterns/index.html | np slide 16 (Extra 1) | 3 | Match pop-up uses a word card "stripy", a spotty T-shirt and a star, while the sheet matches stripe, dot and star swatches; one "stripy" target has no picture | Use the same three swatches as the sheet | cosmetic |
| lessons/pk-explore-simple-patterns/sheet.html | sheet Check A vs slide 4 | 3 | Slide says "Circle the star. Then name the other shape." but the sheet says only "Circle the star." | Use the same wording on both | cosmetic |
| lessons/pk-explore-sorting-techniques/extra.html | extra 2; slide 17 | 6 picture vs words | "Draw 1 more button in each hoop": the second hoop (blue 4-hole, yellow 2-hole) has no clear rule, so there is no clear right button to add. | Make each hoop share one rule (e.g. all red / all blue) and say it. | misleading |
| lessons/pk-explore-sorting-techniques/index.html | slide 12 (We Do 4); np slide 12 | 6 picture vs words | "Line up if you are wearing a hat": three children with no hats and a loose party hat floating beside them; no child wears a hat, so the picture cannot be sorted. It is also a hands-on class task. | Draw some children with hats and some without (or drop the picture and keep it as a class activity). | misleading |
| lessons/pk-explore-sorting-techniques/index.html | np slide 8 (I Do 2) | 3 details don't match | "Point to show your answer" for "Sorted another way" (a spoken rule: big/4 holes vs small/2 holes); pointing at a hoop is not an answer. | Use the "I sorted by ___" say-it frame as on slides 9-11. | misleading |
| lessons/pk-explore-sorting-techniques/index.html | slide 3 (Warm-up answers 1) | 4 overlap | Answer text "= the green apple (in the middle)" is printed over the apple pictures. | Put answer text below the picture. | cosmetic |
| lessons/pk-find-0-to-5/index.html | slide 10 (We Do 2); np slide 10 | 1 wrong/unclear count | Two buckets (2 bean bags, then 0) but the prompt says 'the bucket' (one); the pop-up offers only 1, 2, 3, so the key answer 0 for the empty bucket cannot be given | Say 'Count the bean bags in each bucket' and offer 0, 1, 2 (or two pop-up steps) | misleading |
| lessons/pk-find-0-to-5/sheet.html | sheet Check B; slides 4, 5 | 1 wrong/unclear count | Hand shows 3 tall fingers plus a short 4th finger stub; answer is 3 but a child can count 4 | Use a clear 3-finger picture or dot card | misleading |
| lessons/pk-find-0-to-5/sheet.html | sheet You Do 2; sheet Exit 1; slides 13, 14; slide 9 | 1 wrong/unclear count | Hand meant to show 2 has one tall finger, one short bent finger and knuckle bumps; reads as 1 or 2 (You Do 2 answer: 2 fingers to 2) | Use a clear 2-finger picture or a 2-dot card | misleading |
| lessons/pk-find-0-to-5/sheet.html | sheet Warm-up 4; slides 2, 3 | 2 unfinished look | Balance: feather floats above the left pan, teddy beside the right pan; beam end not on hanger | Seat objects in the pans | cosmetic |
| lessons/pk-find-1-2-and-3/cards.html | cards "3 balls", "2 fish", "3 cookies", "2 birds"; np slide 11 (We Do 3); np slide 15 (Extra 1) | 1 wrong or unclear count | Matching cards draw ONE object but are labeled "3 balls", "2 fish", "3 cookies", "2 birds". In a counting lesson the child sees 1 and must match to 3 or 2; picture count contradicts label and the slide/sheet cards. | Draw the real number of objects on each card (3 balls, 2 fish, 3 cookies, 2 birds), as on slides 11 and 15. | wrong |
| lessons/pk-find-1-2-and-3/cards.html | cards page 2 | 2 picture looks unfinished | Second printed card page is blank except a cut line and footer. | Drop the empty page (fit footer on page 1). | cosmetic |
| lessons/pk-find-1-2-and-3/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | Green "= the set on the left (3 strawberries)" overprints the strawberry sets. | Move answer text below the pictures. | cosmetic |
| lessons/pk-find-1-2-and-3/sheet.html | sheet Check B; slide 4 | 6 picture not matching words | "Count the cars. Show me on your fingers." printed on the paper check: a hands-on task with nothing to mark. | Add number cards 1/2/3 to circle, or say "Circle the number". | cosmetic |
| lessons/pk-find-2-d-shapes-within-3-d-shapes/cards.html | card 1 (cube) | 3 | Card labeled "cube" shows a flat red square, not a cube | Draw a 3-D cube, or relabel the card "square" | misleading |
| lessons/pk-find-2-d-shapes-within-3-d-shapes/index.html | slide 11 (We Do 3); np slide 11 | 1 | "Find the shape that made this print" (square): the cuboid is drawn with a nearly square end face, so it could also make a square print | Draw the cuboid longer with a clearly rectangular end, or accept both | cosmetic |
| lessons/pk-find-2-d-shapes-within-3-d-shapes/index.html | np slide 17 (Extra 2) | 4 | 3-D shape tool opens over the slide with the cone print already shown ("Faces: 1 circle") and covers the drawing box, giving away the answer | Hide the face answer until revealed; keep the draw box visible | cosmetic |
| lessons/pk-find-2-d-shapes-within-3-d-shapes/sheet.html | sheet Exit ticket; slide 15; np slide 15 | 4 | The circle print sits in the same row as the cube, cuboid and cone, so it looks like one of the choices to circle | Put the print above the row of 3-D shapes, as in You Do 1 | misleading |
| lessons/pk-find-2-d-shapes-within-3-d-shapes-summer/extra.html | extra 2; slide 17 | 6 picture vs words | "Draw the shape the box prints": the cuboid has rectangle faces and smaller near-square end faces, so the print depends on which face is pressed; on paper it is a hands-on printing task. | Say "Draw the shape the big side of the box prints" or show the face to print shaded. | cosmetic |
| lessons/pk-find-2-d-shapes-within-3-d-shapes-summer/index.html | np slides 7, 8 (I Do 1, 2) | 3 details don't match | Pop-up asks "What is it?" but shows the answer shape (cube, cuboid) and the frame already says "I know it is a cube / cuboid because...". | Hide the answer shape and use "It is a ___ because it has ___ faces." | cosmetic |
| lessons/pk-find-2-d-shapes-within-3-d-shapes-summer/index.html | slide 3 (Warm-up answers 4); slide 2 (Warm-up 2) | 4 overlap | Answer "= the purple ribbon (at the bottom)" is printed over the purple ribbon; topic label "Subtraction" overlaps "Count the". | Put answer below the picture; keep topic tag clear. | cosmetic |
| lessons/pk-find-4-and-5/index.html | np slide 9 (We Do 1) | 3 details don't match | Pop-up drag cards are text only ('pencil pot', 'dice') while the slide shows pictures; prereaders cannot tell them apart | Show the dice and pencil-pot pictures on the drag cards | misleading |
| lessons/pk-find-4-and-5/sheet.html | sheet Exit 1; slide 15 | 5 answer box | 'How many?' has no number choices or box; only the pop-up offers 4/5/6 | Add 4/5/6 number cards to circle, as in You Do 1 | cosmetic |
| lessons/pk-find-6-7-and-8/index.html | np slide 17 (Extra 2); cards "fish" | 3 details that don't match | Match pop-up: "fish" card shows ONE fish (sheet card has 8 fish), while "fingers" and "dice" cards are text only with no picture. Child cannot count to match 8/7/6. | Show the same pictures as the sheet (8 fish, 5+2 fingers, 6-dot dice). | misleading |
| lessons/pk-find-6-7-and-8/index.html | np slide 11 (We Do 3) | 3 details that don't match | Sort pop-up groups are the words "ten frame", "dice", "chicks" with no pictures; a PK child cannot read them. | Use the 3 pictures from the slide as the groups. | misleading |
| lessons/pk-find-9-and-10/index.html | np slides 4, 16 (Check A, Extra 1) | 3 | Pop-ups show the sheet's number cards (6, 7, 8 / 8, 9, 10) and then a second row with different numbers (7, 8, 9 / 9, 10, 11) | Show one row matching the sheet | misleading |
| lessons/pk-find-9-and-10/index.html | np slide 17 (Extra 2) | 4 | "Color 9 circles" opens a counter tool that already shows 9 red counters, covering the circles and giving the answer | Start the tool empty or hide it until reveal | cosmetic |
| lessons/pk-find-9-and-10/index.html | slide 3 (Warm-up answers 2 and 3) | 4 | Green answers are written over the day/night pictures and the bottles | Put answers below the pictures | cosmetic |
| lessons/pk-find-a-balance/index.html | slide 2 (Warm-up 4); slide 3 (Warm-up answers 2, 4) | 4 | Topic tag "Patterns" overlaps "banana,"; green answers "= the empty plate (on the left)" and "= the apple (in the middle)" are printed over the plates and the fruit choices | Pad the question from the tag; put answers below the pictures | cosmetic |
| lessons/pk-find-a-balance/index.html | slide 11 (We Do 3) | 6 picture not matching words | "Which needs more cubes?" shows a big leaf and a small shell with no scale and no cubes, so nothing in the picture gives the answer (key: the small shell) | Show each object on a scale with its cubes (leaf 1, shell 3), or mark it as a hands-on task with real objects | misleading |
| lessons/pk-find-a-balance/sheet.html | sheet Check A; slides 4, 5 | 2 picture looks unfinished | Balance: teddy sits on the low beam end above its pan and the feather floats above the raised pan (same balance drawing as other lessons) | Rest each object in its pan | cosmetic |
| lessons/pk-find-a-balance/sheet.html | sheet You Do 2, You Do 4 | too small | The 2 scales in each item are drawn about 2.5 cm wide; the single cube and the 3-cube and 5-cube towers are a few mm, hard for a 4 year old to count or compare | Draw each scale at the You Do 1 size, one per row | cosmetic |
| lessons/pk-give-instructions-to-build/extra.html | extra 2; slides 9, 10; np slides 9, 10 | 2 unfinished look | A dark half-hidden shape sits behind the fence (in both farms), reads as a stray blob | Remove it or draw a clear sheep inside the fence | cosmetic |
| lessons/pk-give-instructions-to-build/index.html | slides 7-12, 15-17 (on-board position tool); np slides 7-10, 15, 16 | 6 picture not matching words | On-board tool shows a teddy (or car) and a table while the task is farm positions (hay next to fence, cow under tree, sheep in fence, hen on hay); tool panels also stack on top of each other on slides 13-17 | Load farm pictures (tree, hay, fence, cow, hen) in the tool, or remove it from these slides | misleading |
| lessons/pk-give-instructions-to-build/index.html | np slide 17 (Extra 2) | 6 picture not matching words | 'Point to what is different' but the tap zones are the two whole farms, so the child cannot point to the hen that moved | Make tap zones the hen/hay in each farm, or ask 'Where is the hen? On or in front of the hay?' | misleading |
| lessons/pk-give-instructions-to-build/index.html | slide 5 (Check answers B) | 4 cut off/overlapping | Green answer text 'the tower on the right...' overlaps the tower pictures | Move answer below pictures | cosmetic |
| lessons/pk-give-instructions-to-build/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | '1. Explain where the sheep goes. 2. Show the hen on the hay.' Two tasks crammed into one item; no target place for the sheep is given; 'show the hen on the hay' on paper has no draw/circle instruction | Split into two items: 'Draw the hen on top of the hay' and an oral 'Tell me: the sheep is next to the ___' | misleading |
| lessons/pk-give-instructions-to-build/sheet.html | sheet Warm-up 4; slides 2, 3 | 4 cut off/overlapping | Apples spill over the plate rims and overlap each other on the 4-apple plate | Shrink apples or widen plates | cosmetic |
| lessons/pk-grouping/sheet.html | sheet Exit 1; slide 15; np slide 15 | 1 wrong or unclear count | 9 raisins and 4 biscuits drawn; "Count the biscuits" has key 3 (biscuits with raisins), but a child counting the drawn biscuits says 4. Choices 2/3/4 include both. | Say "How many biscuits have 3 raisins?" or draw only 3 biscuits. | misleading |
| lessons/pk-grouping/sheet.html | sheet Warm-up 4; slide 2; slide 3 | 2 picture looks unfinished | Balance: leaf above the raised pan, brick on the beam above the lowered pan (gap). | Rest the objects in the pans. | cosmetic |
| lessons/pk-how-many-did-i-add/index.html | np slide 15 (Exit ticket) | 1 | Pop-up choices are 0, 1, 2 but the answer is 3 (4 red, make 7, so 3 yellow added); the right answer is not offered | Change the choices to 2, 3, 4 | wrong |
| lessons/pk-how-many-did-i-add/index.html | np slide 16 (Extra 1) | 3 | Pop-up shows the sheet's 2, 5, 3 cards and then a second row 1, 2, 3 | Show one row of choices | misleading |
| lessons/pk-how-many-did-i-add/index.html | slide 12 (We Do 4); np slide 12 | 6 | "Mr Gumpy's boat" but no boat is drawn, only people in two boxes labeled First and Now | Draw the people in a boat (first 3, now 5) | cosmetic |
| lessons/pk-how-many-did-i-add/index.html | slide 11 (We Do 3) | 6 | "Hidden cubes: first 5. Now 8." but no cubes are hidden; both groups are fully shown | Show the 5 under a cup or cloth, or drop "Hidden" | cosmetic |
| lessons/pk-how-many-did-i-add/index.html | slide 3 (Warm-up answers 3); slide 2 (Warm-up 3) | 4 | Answer "= 16 (10 and 6)" runs into the 10 card; tag "Numbers to 20" overlaps "the" | Space answer below cards; pad question text | cosmetic |
| lessons/pk-how-many-did-i-take-away/sheet.html | sheet You Do 2; slides 13, 14 | 6 picture not matching words | "Now there are 6. Draw an X on the ones taken away." sits over a frame of 8 counters with a "6 now" card; the first amount (8) is never said, so the "6 now" card reads as a label for the 8 counters | Say "First 8. Now there are 6." and label the frame "first" | misleading |
| lessons/pk-how-many-did-i-take-away/index.html | slide 15 (Exit ticket) | 3 details don't match | The answer adds "Then: first 8, now 6: 2 were taken away", a second task that is not on the Exit ticket | Answer only the Exit item ("3 were taken away") | cosmetic |
| lessons/pk-how-many-did-i-take-away/index.html | slide 3 (Warm-up answers 2); slides 16, 17 (Extra answers) | 4 cut off or overlapping | "= the red ribbon (at the bottom)" is printed over the red ribbon; the Extra answer pills sit on top of the "5" and "10" cards | Put answers below the pictures and cards | cosmetic |
| lessons/pk-how-many-did-i-take-away/index.html | slide 11 (We Do 3) | 6 picture not matching words | "The train: ... How many got on?" but no train is drawn, only children in two boxes labeled First and Now | Draw the 3 children getting on a train, or say "How many left the station?" | cosmetic |
| lessons/pk-identify-a-set/index.html | slide 3 (Warm-up answers 1); slide 5 (Check answers A) | 4 cut off/overlapping | Green answer text is printed over the balloon cards (slide 3) and over the bottom of the sandwich (slide 5) | Move answers below the pictures | cosmetic |
| lessons/pk-identify-a-set/index.html | np slide 17 (Extra 2) | 4 cut off/overlapping | Pop-up tap zones are two tall columns that split the 'mine' model card down the middle | Keep the model card outside the tap zones | cosmetic |
| lessons/pk-identify-a-set/sheet.html | sheet You Do 1, Exit 1; slides 7-10, 15, 16 | 2 unfinished look | Lunch box items (sandwich, car, apple, drink, pencil) sit on the top rim of the box instead of inside it | Draw the items partly inside the box (front wall overlapping them) | cosmetic |
| lessons/pk-identify-and-name-circles-and-triangles/index.html | slide 8 (I Do 2) | 4 cut off or overlapping | The answer box covers the base of the triangle and its 2 red corner dots, so the "3 corners" the answer names are hidden | Shrink the triangle or put the answer below it | cosmetic |
| lessons/pk-identify-and-name-circles-and-triangles/index.html | slide 2 (Warm-up 3) | 4 cut off or overlapping | Topic tag "Numbers to 3" overlaps "Circle the" | Pad the question text from the tag | cosmetic |
| lessons/pk-identify-and-name-circles-and-triangles/sheet.html | sheet Warm-up 4; slides 2, 3 | 2 picture looks unfinished | Balance: the dog head sits on the low beam end and the leaf floats above the raised pan (dog is a head only) | Rest each object in its pan; draw a whole dog or a clear object | cosmetic |
| lessons/pk-identify-and-name-shapes-with-4-sides/index.html | slide 12 (We Do 4); np slide 12 | 6 | "Count the sticks. Make a square." shows one solid brown square frame with no separate sticks to count | Draw 4 separate sticks (with small gaps at the corners) | misleading |
| lessons/pk-identify-and-name-shapes-with-4-sides/index.html | np slide 10 (We Do 2) | 3 | Sort pop-up shows "rectangle" and "turned square" as word-only cards while circle and triangle have pictures; pre-K children cannot read the words | Add the rectangle and turned-square pictures to the cards | misleading |
| lessons/pk-identify-and-name-shapes-with-4-sides/index.html | slides 13-17; np slide 17 | 4 | Geoboard "Make a square." and shape tool stay open over You Do, Exit and Extra; on Extra 2 the geoboard already shows two drawn rectangles (may be a capture artifact) | Close tools on slide change; start the geoboard empty | cosmetic |
| lessons/pk-identify-and-name-shapes-with-4-sides/index.html | slide 3 (Warm-up answers 4) | 4 | Answer "= the second picture (the ball is under the table)" is written over the table pictures | Put answer below the pictures | cosmetic |
| lessons/pk-identify-and-name-shapes-with-4-sides/sheet.html | sheet Check A; slides 4, 5 | 6 | "Count the cubes" but the cubes are drawn as flat red squares, in a lesson about squares | Draw 3-D cubes, or say "Count the squares" | misleading |
| lessons/pk-identify-more-complex-patterns/index.html | slide 11 (We Do 3) | 6 picture not matching words | "Find the sound pattern: stomp, dinosaur, dinosaur, stomp" but the cards show stamp, clap, clap, stamp (no dinosaur); the answer also says clap | Say "stamp, clap, clap, stamp", or draw a dinosaur card | misleading |
| lessons/pk-identify-more-complex-patterns/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "1. Show the same pattern. 2. Show the part that repeats." with inner numbers after the item badge; the row ends in 3 "?" boxes, which reads as "what comes next" (same item as the PK_G_4 assessment fault) | One task: "Draw what comes next" for the ? boxes, or drop the ? boxes and say "Circle the part that repeats" | misleading |
| lessons/pk-identify-more-complex-patterns/index.html | slide 2 (Warm-up 1, 3); slide 3 (Warm-up answers 4) | 4 cut off or overlapping | Topic tag "Number" overlaps "Circle the"; "= the second picture (the ball is under the table)" is printed over the table pictures | Pad the question from the tag; put the answer below the pictures | cosmetic |
| lessons/pk-identify-units-of-repeating-patterns/index.html | slides 9, 11, 12 (We Do 1, 3, 4); np slides 9, 11 | 3 details don't match | On-board pattern maker shows apple, ball, star (slide 9, pattern is apple, banana, pear) and red, blue, blue cubes (slides 11-17, while its own banner says 'red, yellow, yellow' and the slide shows red, yellow, yellow) | Preset the tool to the slide's pattern: apple, banana, pear; red, yellow, yellow | misleading |
| lessons/pk-introduce-zero/cards.html | cards "3 dots", "2 fish" | 1 wrong or unclear count | The "3 dots" card shows ONE dot and the "2 fish" card shows ONE fish, so the picture count does not match the label (these cards stand for the dice and the fish bowl in We Do 3) | Draw 3 dots and 2 fish on the cards | misleading |
| lessons/pk-introduce-zero/index.html | slide 9 (We Do 1) | 6 picture not matching words | Answer says "0 monkeys left. There are zero monkeys." but the slide shows only five frames emptying (3, 2, 1, 0) and no monkeys | Say "0 counters left", or draw the monkeys | cosmetic |
| lessons/pk-introduce-zero/index.html | slide 3 (Warm-up answers 2, 4); slide 11 (We Do 3) | 4 cut off or overlapping | "= the rectangle (in the middle)" and "= the star (in the middle)" are printed over the shape choices; on We Do 3 the answer box covers the bottom of both red sort loops | Put answers below the pictures | cosmetic |
| lessons/pk-make-arrangements-of-10/index.html | slide 12 (We Do 4) | 4 cut off or overlapping | The answer box covers the bottom dot of the triangle arrangement and the bottom of its card, so the triangle shows 9 dots | Move the answer below the pictures or shrink the cards | cosmetic |
| lessons/pk-make-arrangements-of-10/sheet.html | sheet Exit 1; slide 15 | words | "1. Explain ... 2. Count again." inner step numbers sit right after the item badge 1 | Drop the inner numbers or put each step on its own line | cosmetic |
| lessons/pk-make-arrangements-of-10/index.html | slide 2 (Warm-up 4) | 4 cut off or overlapping | Topic tag "Number: 1 more" overlaps "more." | Pad the question text from the tag | cosmetic |
| lessons/pk-make-pairs-odd-and-even/sheet.html | sheet Exit 1; slide 14 | 6 picture not matching words | "1. Make pairs. Circle odd or even. 2. Add 1 more. Say odd or even." Two tasks with different answers (6 even, then 7 odd) share one even/odd pair; "Add 1 more" cannot be done on the printed frame (same item as the PK_CC_5 assessment fault) | Keep part 1 on paper; move part 2 to the teacher note | misleading |
| lessons/pk-make-pairs-odd-and-even/sheet.html | sheet Check A; slides 4, 5 | 5 answer box | "Count the children. How many?" has no number cards or answer box to circle or write in | Add number cards 5, 6, 7 to circle | cosmetic |
| lessons/pk-make-pairs-odd-and-even/index.html | slide 2 (Warm-up 2) | 4 cut off or overlapping | Topic tag "Number" overlaps "Circle the" | Pad the question text from the tag | cosmetic |
| lessons/pk-manipulate-shapes/sheet.html | sheet Exit 1; slide 15; slide 10 (We Do 2) | 6 picture not matching words | "Circle the shape that fits the space": the triangle choice is drawn about two thirds the size of the triangle gap (Exit gap about 4.5 cm wide, choice about 3 cm), so no choice fits the space as drawn | Draw the triangle choice at the gap's size | misleading |
| lessons/pk-manipulate-shapes/index.html | slide 5 (Check answers B); slide 2 (Warm-up 2, 4) | 4 cut off or overlapping | "= the 2 triangles (one points down, one points up)" is printed over the circle and triangle cards; topic tags "Subtraction" and "Patterns" overlap "Count" and "What" | Put the answer below the cards; pad the questions from the tags | cosmetic |
| lessons/pk-match-objects/sheet.html | sheet Check A, Check B; slides 4, 5 | 6 picture not matching words | Both Check items are oral tasks printed on paper: "What is this? Say: I can see a ___" and "Show me: the same or different?" with 2 buttons; there is nothing to circle and no same/different cards on the paper | Add "same" and "different" cards to circle in Check B; mark Check A as an oral check in the teacher note | misleading |
| lessons/pk-match-pictures-and-objects/sheet.html | sheet Check B; slides 4, 5 | 6 picture not matching words | "What is this? Say: I can see a ___." is an oral task printed on paper; one pear with nothing to circle or write | Mark it as an oral check in the teacher note, or give 3 picture word cards to circle | misleading |
| lessons/pk-match-pictures-and-objects/index.html | slide 3 (Warm-up answers 3) | 4 cut off or overlapping | "= the small ball (on the right)" is printed over the big ball | Put the answer below the pictures | cosmetic |
| lessons/pk-my-day-and-night/sheet.html | sheet Warm-up 3; slides 2, 3 | 6 picture not matching words | "Circle the cat in the box": in the first picture the cat face is drawn on the front of the box, so it also looks in the box; the key is the second picture (same drawing as pk-compare-length) | Draw the first cat whole, clearly beside the box | misleading |
| lessons/pk-my-day-and-night/index.html | slide 9 (We Do 1) | 6 picture not matching words | Sort day or night: the toothbrush card is keyed as night only ("brushing teeth"), but children brush their teeth in the morning too, so day is also right | Swap the toothbrush for a night-only card (moon story book or night light) | misleading |
| lessons/pk-my-day-and-night/index.html | slide 14 (Exit ticket); slide 3 (Warm-up answers 3) | 3 details don't match | Exit answer adds "then: First I wake up, then I go to school", a task not on the Exit ticket, and the answer box covers the bottom of the Exit card; on slide 3 "= the second picture (the cat is in the box)" is printed over the box pictures | Answer only the Exit item; put answers below the pictures | cosmetic |
| lessons/pk-order-and-sequence-time/extra.html | extra 1; slide 16 | 6 picture not matching words | "Circle what happens next": 4 same-style cards in a 2 by 2 grid (seed, sprout, seed, flower); nothing marks which cards show what already happened and which are the choices (same layout fault as the PK_MD_2 assessment item) | Show the seed and sprout in a row with an arrow, then a separate row of lettered choices (seed, flower) | misleading |
| lessons/pk-order-and-sequence-time/sheet.html | sheet You Do 2; slides 13, 14 | too small | The 3 towers (5, 1 and 3 cubes) are drawn about 1 to 2 cm tall inside large cards; the 1-cube tower is a small red square easy to miss | Draw the towers about 3 times larger on a common baseline | cosmetic |
| lessons/pk-order-and-sequence-time/index.html | slide 15 (Exit ticket) | 3 details don't match | The answer adds "Then: Which day comes after Tuesday? (Wednesday)", a question not on the Exit ticket | Answer only the Exit item | cosmetic |
| lessons/pk-patterns-and-relationships/sheet.html | sheet Warm-up 2; slides 2, 3 | 2 picture looks unfinished | Balance: the bricks sit on the low beam end above the pan and the feather floats above the raised pan | Rest each object in its pan | cosmetic |
| lessons/pk-patterns-and-relationships/index.html | slide 3 (Warm-up answers 3); slide 5 (Check answers B); slide 16 (Extra 1) | 4 cut off or overlapping | Green answers are printed over the map picture and over the purple rod; on Extra 1 the answer box covers the bottom of the red rod and the dashed rods to draw | Put the answers below the pictures | cosmetic |
| lessons/pk-patterns-in-the-environment/index.html | slide 8 (I Do 2) | 4 cut off or overlapping | The answer box covers the lower half of the second (not a pattern) strip, hiding its last shapes | Put the answer below the strips | cosmetic |
| lessons/pk-patterns-in-the-environment/index.html | slide 3 (Warm-up answers 2, 4); slide 5 (Check answers B) | 4 cut off or overlapping | Green answers are printed over the cube and ball, over both ladybugs and over the empty beads to color | Put the answers below the pictures | cosmetic |
| lessons/pk-patterns-in-the-environment/sheet.html | sheet Warm-up 3; slides 2, 3 | 2 picture looks unfinished | Balance: the dog head and the cat head float on the beam ends above the pans (heads only, no bodies) | Rest whole animals (or clear objects) in the pans | cosmetic |
| lessons/pk-play-with-and-build-doubles/sheet.html | sheet Exit 1; slide 14 | 6 picture not matching words | "Show double 4. Count it." gives no paper action: the frame already shows 4, there is no "draw 4 more" and nothing to circle for the count (same as the PK_CC_8-standard-pre-6 assessment item); the answer also adds an "If time" question not on the paper | "Draw 4 more counters. Circle how many." with number cards 6, 8, 10 | misleading |
| lessons/pk-play-with-and-build-doubles/index.html | slide 11 (We Do 3) | words | "1. Find double 1. 2. Find it on the caterpillar." inner step numbers sit right after the item badge 3 | Drop the inner numbers | cosmetic |
| lessons/pk-play-with-and-build-doubles/index.html | slide 5 (Check answers A) | 4 cut off or overlapping | "the first and the last towers (3 and 3)" is printed over the bottom of the towers | Put the answer below the towers | cosmetic |
| lessons/pk-recognise-and-name-3-d-shapes/sheet.html | sheet Check A; extra 1; slides 4, 5, 16 | unclear picture | The ball is a flat circle split into 4 colored quarters with no shading, so it reads as a 2-D circle or pie; Check B right beside it is "Circle the circle", and Extra 1 asks to match it to the shaded sphere (same drawing as the PK_G_4 assessment fault) | Add the highlight and curved seams so the ball looks round (as the red sphere does) | misleading |
| lessons/pk-recognise-and-name-3-d-shapes/sheet.html | sheet Exit 1; slide 15 | words | "1. Find the sphere. 2. Explain: roll or stack?" inner step numbers sit right after the item badge 1 | "Find the sphere. Does it roll or stack?" with no inner numbers | cosmetic |
| lessons/pk-recognise-and-name-3-d-shapes/index.html | slide 3 (Warm-up answers 2); slide 2 (Warm-up 3, 4) | 4 cut off or overlapping | "= the empty cup (on the right)" is printed over the cups; topic tags "Pattern" and "Number: doubles" overlap "banana" and "is a" | Put the answer below the cups; pad the questions from the tags | cosmetic |
| lessons/pk-replicate-and-build-scenes-and-constructions/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "1. Show the same scene with toys. 2. Explain where the cat is." is a hands-on and oral task printed on paper, with inner step numbers; there is nothing to mark on the paper | Make the paper task "Circle the cat behind the tree" (2 pictures), and keep the toy build in the teacher note | misleading |
| lessons/pk-replicate-and-build-scenes-and-constructions/sheet.html | sheet Check A; extra 2; slides 4, 5, 17 | 2 picture looks unfinished | The cats are heads only: the "on the bench" cat head floats above the seat and the "under" cat head hangs below it (same floating-head style as the PK_G_2 and PK_G_6 assessment items) | Draw a whole cat sitting on the bench and lying under it | cosmetic |
| lessons/pk-replicate-and-build-scenes-and-constructions/index.html | slide 3 (Warm-up answers 2, 3) | 4 cut off or overlapping | "= the tower of 5 (on the right)" and "= the left 2 plates (2 apples on each)" are printed over the towers and plates | Put the answers below the pictures | cosmetic |
| lessons/pk-represent-0-to-5/sheet.html | sheet Check A, Warm-up 4; slides 2-5 | 5 answer box | "Count the ducks." and "Show how many dots. Do not count." have no number cards or answer box, so there is nothing to circle on paper | Add number cards (2, 3, 4 and 4, 5, 6) to circle | cosmetic |
| lessons/pk-represent-0-to-5/index.html | slide 11 (We Do 3) | 6 picture not matching words | "Show the monkeys on the five frame" but no monkeys are drawn, only frames of 5, 2 and 0 counters | Say "Show 5, then 2, then 0 on the five frame", or draw the monkeys | cosmetic |
| lessons/pk-represent-0-to-5/sheet.html | sheet Warm-up 3; slides 2, 3 | 2 picture looks unfinished | Balance: the bricks sit on the low beam end above the pan and the leaf floats above the raised pan | Rest each object in its pan | cosmetic |
| lessons/pk-represent-1-2-and-3/sheet.html | sheet Check A, Check B; slides 4, 5 | 6 picture not matching words | "Look at the dots. Show how many on your fingers." and "Touch and count the bananas." are hands-on tasks printed on the paper check; there are no number cards, so nothing can be marked | Add number cards 1, 2, 3 to circle in both items | misleading |
| lessons/pk-represent-1-2-and-3/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Put 3 counters on the five frame" on paper; the verb asks for real counters, not a drawing | Say "Draw 3 counters on the five frame" (as in pk-represent-0-to-5 You Do 1) | cosmetic |
| lessons/pk-represent-1-2-and-3/index.html | slide 3 (Warm-up answers 2); slide 5 (Check answers A); sheet Warm-up 3 | 4 cut off or overlapping | "= the set on the right (5 buttons)" is printed over the buttons; "3 (shows 3 fingers)" is printed over the plate; on the balance the ball and bricks float above their pans | Put answers below the pictures; rest objects in the pans | cosmetic |
| lessons/pk-represent-4-and-5/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "How many counters? Show me the same number on your fingers." is a hands-on task on paper: no number cards to circle for "how many" | Add number cards 4, 5, 6 to circle; keep the finger show in the teacher note | misleading |
| lessons/pk-represent-4-and-5/sheet.html | sheet Warm-up 4; slides 2, 3 | 6 picture not matching words | "Circle the ball in the box": in the second picture the ball sits on top of the box (half above the rim), so it reads as "on the box"; the key is the second picture | Draw the ball clearly inside an open box (rim in front of the ball) | misleading |
| lessons/pk-represent-4-and-5/sheet.html | sheet Check A; slides 4, 5 | 5 answer box | "How many shells? Touch and count." has no number cards or answer box (key 5) | Add number cards 4, 5, 6 to circle | cosmetic |
| lessons/pk-represent-4-and-5/index.html | slide 3 (Warm-up answers 2) | 4 cut off or overlapping | "= the small apple (on the right)" is printed over the apples | Put the answer below the pictures | cosmetic |
| lessons/pk-represent-6-7-and-8/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "1. Build 7 on the ten frame. 2. Find how many in the top row." Two tasks with inner numbers after the item badge; "Build" asks for real counters and there is nothing to circle for "how many in the top row" | "Draw 7 counters on the ten frame. Fill the top row first." | misleading |
| lessons/pk-represent-6-7-and-8/sheet.html | sheet You Do 2; slides 13, 14 | too small | The 8-dot plate packs 8 small dots (about 2 mm) into 2 tight rows inside a 2 cm plate, hard for a 4 year old to count or subitize | Draw the plates and dots about twice as large | cosmetic |
| lessons/pk-represent-6-7-and-8/sheet.html | sheet Warm-up 3; slides 2, 3 | 2 picture looks unfinished | Balance: the bucket sits on the low beam end above the pan and the leaf floats above the raised pan; slide 3 answer "= the bucket (its side is down)" is printed over the picture | Rest each object in its pan; put the answer below | cosmetic |
| lessons/pk-represent-9-and-10/sheet.html | sheet Check B; slide 7 (I Do 1); extra 1; slides 4, 5, 16 | 1 wrong or unclear count | The new-style hands count the thumb: "4" is 3 fingers plus the thumb (little finger folded) and "3" is index, middle and the thumb. Tim's finger order is 4 = index to little finger with the thumb folded, 3 = index, middle, ring. A child who copies the picture learns a different finger pattern; a child who does not count the thumb gets 8 (not 9) and 7 (not 8). Counts with the thumb are right (9, 8, 9) | Redraw the second hand in Tim's finger order: 4 = 4 fingers, thumb folded; 3 = index, middle, ring | misleading |
| lessons/pk-represent-9-and-10/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Show me 10 on the ten frame. Then make it 9." is a hands-on task on paper (show, then take one away); the 10 and 9 cards beside the empty frame give nothing to circle | "Draw 9 counters on the ten frame." or mark it as a hands-on check in the teacher note | misleading |
| lessons/pk-represent-9-and-10/sheet.html | sheet Warm-up 2; slides 2, 3 | 2 picture looks unfinished | Balance: the bricks sit on the low beam end above the pan and the leaf floats above the raised pan | Rest each object in its pan | cosmetic |
| lessons/pk-represent-9-and-10/index.html | slide 3 (Warm-up answers 3); slide 2 (Warm-up 3) | 4 cut off or overlapping | "= the egg (right)" is printed over the egg card; topic tag "Order and sequence" overlaps "first: egg" | Put the answer below the cards; pad the question from the tag | cosmetic |
| lessons/pk-represent-maps-with-models/sheet.html | sheet You Do 1, You Do 2, Exit 1; extra 1; slides 13-17 | 4 cut off or overlapping | The models are drawn squeezed: the tree trunk stands in the pond, the pond covers the house corner and the tree covers the roof, while on the map they are apart; in You Do 2 both models crowd the sheep onto the house, so "same places" is hard to judge (same fault as the PK_G_6 assessment model items) | Draw each model with the same spacing as its map, nothing overlapping | misleading |
| lessons/pk-represent-maps-with-models/sheet.html | sheet Exit 1; slide 15 | words | "1. Find the house on the map. 2. Find it on the model." inner step numbers after the item badge; "find" gives no mark to make | "Circle the house on the map and on the model." | cosmetic |
| lessons/pk-represent-maps-with-models/index.html | slide 5 (Check answers A); slide 3 (Warm-up answers 4) | 4 cut off or overlapping | "the bottom picture (the cat is next to the box)" is printed over the bottom picture; "= the star (in the middle)" covers the choice cards | Put the answers below the pictures | cosmetic |
| lessons/pk-rotate-shapes/index.html | slide 10 (We Do 2) | 3 details don't match | Answer says "turn the triangle until its long side faces the mast", but the sail space has its short upright side on the mast and its long side facing away; the yellow piece must turn half way round so a short side lies on the mast | "Turn the triangle so its straight up side is on the mast" | misleading |
| lessons/pk-rotate-shapes/index.html | slides 7, 10, 12, 16, 17 (I Do 1, We Do 2, We Do 4, Extra 1, Extra 2) | 4 cut off or overlapping | The answer box covers the bottom of the picture: the base of the big triangle (I Do 1), the boat (We Do 2), the dashed boat space the shape must fit (We Do 4), the bottom row of shapes (Extra 1) and the rocket fins (Extra 2) | Put the answer below the picture or shrink the picture | cosmetic |
| lessons/pk-rotate-shapes/sheet.html | sheet Warm-up 4; slides 2, 3 | 2 picture looks unfinished | Balance: the bricks sit on the low beam end above the pan and the candy floats above the raised pan | Rest each object in its pan | cosmetic |
| lessons/pk-select-shapes-for-a-purpose/sheet.html | sheet Warm-up 2; slides 2, 3 | 3 details don't match | "3 cars are parked. 2 more come." but the picture shows 2 cars on the left, an arrow, then 3 cars in the parking box: the numbers are swapped (total 5 is still right) | Draw 3 cars in the parking box and 2 cars coming in with the arrow | misleading |
| lessons/pk-select-shapes-for-a-purpose/index.html | slides 7, 8 (I Do 1, 2); slide 3 (Warm-up answers 3) | 4 cut off or overlapping | The answer box covers the bottom of the big orange square and the turned square (I Do 1) and of the big circle (I Do 2); "= the red ribbon (at the bottom)" is printed over the red ribbon | Put the answers below the pictures | cosmetic |
| lessons/pk-shapes-in-the-environment/cards.html | card "orange"; sheet You Do 2 | 3 details don't match | The No-writing card labeled "orange" shows an orange rounded square, while You Do 2 matches the orange fruit to the circle; a child holding the card sees a square (same card fault as pk-3-d-shapes-in-the-environment) | Draw a round orange fruit on the card | misleading |
| lessons/pk-shapes-in-the-environment/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Point to a triangle. Point to a circle. Say: I can see a ___." is an oral task on paper; there is nothing to circle or write, so the Exit ticket cannot be marked | "Circle a triangle. Circle a circle." | misleading |
| lessons/pk-shapes-in-the-environment/index.html | slides 9, 11 (We Do 1, We Do 3); extra 1; slide 16 | 4 cut off or overlapping | The answer box covers the bottom of the house (We Do 1) and the two sort hoops (We Do 3); on Extra 1 the dashed "hat" is a bare triangle with a small ring on top, so it does not read as a hat | Put the answers below the pictures; draw a clear party hat outline (or say "Trace the 2 triangles") | cosmetic |
| lessons/pk-sharing/sheet.html | sheet You Do 1, You Do 2, Exit 1; extra 1, 2; slides 6-17 | 4 cut off or overlapping | Each teddy stands on the rim of its plate and covers the top of it; in You Do 2 the 4 plates are about 1.3 cm wide, leaving little room to draw 2 buttons in each (same drawing as the PK_CC_8 assessment items) | Put each teddy behind or beside its plate; draw the You Do 2 plates larger | cosmetic |
| lessons/pk-sharing/index.html | slides 7, 8, 12, 17 (I Do 1, 2, We Do 4, Extra 2) | 4 cut off or overlapping | The answer box covers the bottom of the plates, including the shells shared onto them in I Do 1 | Put the answer below the plates | cosmetic |
| lessons/pk-sharing/sheet.html | sheet Check B; slides 4, 5 | 5 answer box | "Count the shells." has no number cards or answer box to circle or write in (key 8) | Add number cards 7, 8, 9 to circle | cosmetic |
| lessons/pk-sort-objects-to-a-type/cards.html | cards "brown leaf", "red leaf" (We Do 1 sort: brown and not brown) | 1 wrong or unclear count | The cards labeled "brown leaf" and "red leaf" both show the same GREEN leaf, so a child sorting the cards by color puts them in the wrong group; the slide draws them brown and red | Draw the brown leaf brown and the red leaf red on the cards | wrong |
| lessons/pk-sort-objects-to-a-type/sheet.html | sheet Check A, Check B; slides 4, 5 | 6 picture not matching words | "Show same or different" and "Find the color of each leaf" are oral tasks on paper; there are no same/different or color cards to circle | Add "same" and "different" cards to circle in Check A; mark Check B as an oral check | misleading |
| lessons/pk-sort-objects-to-a-type/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Sort. Say: These are ___. These are not ___." has no hoops or boxes to sort into on paper and nothing to circle | Add 2 hoops and say "Draw a line from each toy to its hoop", or "Circle the cars" | misleading |
| lessons/pk-sort-objects-to-a-type/index.html | slide 3 (Warm-up answers 1) | 4 cut off or overlapping | "= the green crayon (on the right)" is printed over the crayon cards | Put the answer below the pictures | cosmetic |
| lessons/pk-subitise-0-to-5/cards.html | cards "4 dots", "1 dot" | 1 wrong or unclear count | The "4 dots" card shows ONE dot (same as the "1 dot" card), so the two cards look the same and the 4 card is wrong | Draw 4 dots on the "4 dots" card | wrong |
| lessons/pk-subitise-0-to-5/sheet.html | sheet Exit 1; slide 14 | 5 answer box | "Show how many dots." gives 2 plates (5 dots and empty, the answer is 5 then 0) but no number cards or box, so nothing can be marked on paper | "Circle how many dots." with number cards 0 to 5 under each plate | misleading |
| lessons/pk-subitise-0-to-5/sheet.html | sheet Check A; slides 4, 5 | 5 answer box | "Show how many dots. Do not count." has no number cards to circle (key 2) | Add number cards 1, 2, 3 to circle | cosmetic |
| lessons/pk-subitise-0-to-5/index.html | slide 3 (Warm-up answers 2) | 4 cut off or overlapping | "= the picture on the right (the moon)" is printed over the day and night pictures | Put the answer below the pictures | cosmetic |
| lessons/pk-subitise-1-2-and-3/cards.html | cards "2 dots", "3 dots", "1 dot" | 1 wrong or unclear count | All 3 No-writing cards show ONE dot; the "2 dots" and "3 dots" cards are wrong and look the same as the "1 dot" card, in a lesson about seeing 1, 2 and 3 at a glance | Draw 2 and 3 dots on those cards (dice patterns) | wrong |
| lessons/pk-subitise-1-2-and-3/sheet.html | sheet Exit 1, Check A; slides 4, 5, 15 | 6 picture not matching words | "Look at the dots. Show how many on your fingers." and "Count the stars. Show how many on your fingers." are hands-on tasks on paper with no number cards, so nothing can be marked | Add number cards 1, 2, 3 to circle (as in Extra 1) | misleading |
| lessons/pk-subitise-4-and-5/sheet.html | sheet Exit 1, Check A, Check B; slides 4, 5, 15 | 6 picture not matching words | "Look at the dots. Show how many on your fingers." (Exit, 2 plates, answers 4 then 5), Check A and "Touch and count the cars" are hands-on tasks on paper with no number cards, so nothing can be marked | Add number cards (3, 4, 5) under each plate to circle | misleading |
| lessons/pk-subitise-4-and-5/index.html | slide 3 (Warm-up answers 3); slide 5 (Check answers A) | 4 cut off or overlapping | "= the second picture (the ball is under the table)" is printed over the table pictures; "3 (shows 3 fingers)" is printed over the plate | Put the answers below the pictures | cosmetic |
| lessons/pk-take-away/sheet.html | sheet Check B; slides 4, 5 | too small | "5 fingers. Put 1 down. Circle the hand.": the 2 choice hands (4 and 3 fingers) are about 1.5 cm tall with the folded fingers as tiny bumps, so 4 and 3 are hard to tell apart on paper | Draw the choice hands at least as large as the open hand above them | cosmetic |
| lessons/pk-take-away/sheet.html | sheet Warm-up 3; slides 2, 3 | too small | "Count the counters. Circle the number.": 2 ten frames (10 red, 3 blue) are drawn about 2 cm wide, counters about 2 mm | Draw the frames at full card width | cosmetic |
| lessons/pk-take-away/index.html | slide 5 (Check answers B); slide 2 (Warm-up 3) | 4 cut off or overlapping | "the hand with 4 fingers (on the left)" is printed over the 2 hand cards; topic tag "Numbers to 20" overlaps "Circle the" | Put the answer below the cards; pad the question from the tag | cosmetic |
| lessons/pk-talk-about-time/index.html | slide 12 (We Do 4) | 3 details don't match | Answer says "the light toast (middle)" but the light toast is on the LEFT; the middle toast is the medium one, so a teacher who points to the middle shows the wrong toast | Say "the light toast (on the left)" | wrong |
| lessons/pk-talk-about-time/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Count your claps. Explain what you did yesterday." is two oral tasks on paper (a timer and a week strip); there is nothing to circle or write, so the Exit ticket cannot be marked | One paper task, e.g. "Circle yesterday" on the week strip (today is marked) | misleading |
| lessons/pk-talk-about-time/index.html | slide 5 (Check answers A); slide 3 (Warm-up answers 2) | 4 cut off or overlapping | "the picture with the moon (right)" is printed over the day and night pictures; "= the green pencil (top)" crowds the pencils | Put the answers below the pictures | cosmetic |
| lessons/pk-use-3-d-shapes-for-tasks/sheet.html | sheet You Do 1; slides 13, 14 | 6 picture not matching words | "Circle the shape that will roll down the ramp": the choices are a pyramid and a cylinder standing up on its flat face; the key says "the cylinder (lying down, it rolls)", but as drawn it would not roll (same as the PK_G_4 assessment ramp item) | Draw the cylinder lying on its side, and add a sphere or cube as a third choice | misleading |
| lessons/pk-use-3-d-shapes-for-tasks/sheet.html | sheet Exit 1; slide 15 | words | "Find a shape for a tower. Explain: I chose it because ___." gives no mark to make ("find") and 2 right answers (cube, cuboid) | "Circle a shape for a tower." | cosmetic |
| lessons/pk-use-3-d-shapes-for-tasks/index.html | slide 9 (We Do 1); slide 3 (Warm-up answers 2) | 4 cut off or overlapping | "Find the shapes that roll" (plural) but only the sphere rolls, and the answer box covers the bottom of the ramp; "= the picture on the right (the moon)" is printed over the day and night pictures | Say "Find the shape that rolls"; put the answers below the pictures | cosmetic |
| lessons/pk-verbal-counting-beyond-20/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Start at 18. Count on. Say what comes after 24." is an oral task on paper; the ? box gives no instruction (write or circle) and there are no number cards | "What comes after 24? Circle it." with cards 25 and 52 (as in Extra 2) | misleading |
| lessons/pk-verbal-counting-beyond-20/index.html | slide 3 (Warm-up answers 3, 4) | 4 cut off or overlapping | "= the red ribbon (at the bottom)" is printed over the red ribbon; "= 16 (10 and 6)" runs into the 10 card | Put the answers below the pictures | cosmetic |
| lessons/pk-verbal-counting-patterns/sheet.html | sheet Exit 1; slide 15 | 6 picture not matching words | "Say what comes after 19. Say what comes after 29." is oral; the 2 ? boxes give no paper action and there are no number cards, unlike every other item in the lesson | "Circle what comes next." with cards 20 and 30 under each track | misleading |
| lessons/pk-verbal-counting-patterns/index.html | slide 3 (Warm-up answers 2, 3, 4) | 4 cut off or overlapping | "= the dark sky with the moon (on the right)", "= the empty jug (in the middle)" and "= 16 (10 and 6)" are printed over the pictures and the 10 card | Put the answers below the pictures | cosmetic |
| lessons/pk-visualise-from-different-positions/sheet.html | sheet Exit 1, Check B; slides 4, 5, 14 | 6 picture not matching words | "Find the camel. Explain: The camel is ___ the log." (2 seats, 2 answers) and "Show the giraffe. Show the tree." are oral tasks on paper; nothing to circle, so neither can be marked | Exit: "Circle the seat where the camel is in front of the log."; Check B: "Circle the giraffe." | misleading |
| lessons/pk-visualise-from-different-positions/index.html | slides 7, 8, 9, 10 (I Do 1, 2, We Do 1, 2); slide 3 (Warm-up answers 3) | 4 cut off or overlapping | The answer box covers the "Ali sees / Sara sees" and "front / back" labels under the 2 pictures, so the viewer of each picture is hidden while the answer names them; "= the tower of 3 (on the right)" is printed over the towers | Put the answer below the labels | cosmetic |
|---|---|---|---|---|---|

## Hand locations

Every drawn hand found (finger-count hands, clapping or pointing hands). Emoji icons in the No-writing pop-up title lines are not listed.

**Second pass summary (37 lessons):** drawn hands appear in 14 of these lessons. Almost all use the simple style (fingers up, folded fingers as bumps, thumb as a small circle) and follow Tim's finger order, with counts that match the key. The exception is pk-represent-9-and-10 (I Do 1, Check B, Extra 1): a new-style hand with fingernails shows 3 and 4 with the thumb out and a finger folded, so the count is only right if the thumb counts (logged as a fault). pk-take-away Check B choice hands are too small to tell 4 from 3. All hands in this pass are one light skin tone; no brown or dark brown hands were seen.

| File / lesson | Where | What |
|---|---|---|
| lessons/tests/pk-3-d-shapes-patterns | PK_G_4-standard-pre-4 | clapping hands icons in the clap-clap-stomp pattern (4 cards) |
| lessons/tests/pk-numbers-0-to-5 | PK_CC_4-essential-post-4 (+2 same: priority, standard) | open hand showing 5 in a match card |
| lessons/tests/pk-numbers-0-to-5 | PK_CC_4-essential-pre-3 (+2 same) | hand showing 2 fingers as a choice card |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-pre-1 (+2 same) | hand showing 2 fingers as a choice card |
| lessons/tests/pk-numbers-1-2-3 | PK_CC_2-essential-pre-5 (+2 same) | open hand showing 5 (finger lines run down into the palm) |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-post-3 (+2 same) | 2 hands in match cards: 2 fingers and 5 (open hand) |
| lessons/tests/pk-numbers-4-5 | PK_CC_3-essential-pre-3 (+2 same) | 2 hands in match cards: 4 fingers and 5 (open hand) |
| lessons/tests/pk-numbers-6-7-8-doubles | PK_CC_5-essential-pre-1 (+2 same) | open hand showing 5 |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-essential-pre-1 (and copies) | open hand showing 5 |
| lessons/tests/pk-numbers-9-10-bonds-to-10 | PK_CC_6-essential-pre-2 (and copies) | 2 small hands in a choice card (5 and 2 fingers with the thumb out) |
| pk-1-less | sheet Warm-up 1; slides 2, 3 | hand showing 4 fingers (thumb folded) |
| pk-1-less | sheet Exit 1; slide 15; np slide 15 | open hand showing 5 (4 fingers and thumb) |
| pk-combine-2-groups | sheet Warm-up 1; slides 2, 3 | open hand showing 5 (4 fingers and thumb) |
| pk-compare-capacity-spring | sheet Warm-up 1; slides 2, 3 | hand showing 4 fingers (thumb folded) |
| pk-double-to-8-find-a-double | sheet Warm-up 1; slides 2, 3 | hand showing 3 fingers (with short 4th finger stub, thumb folded) |
| pk-double-to-8-find-a-double | sheet Check B; slides 4, 5 | thumbs-up and thumbs-down hands in green/red circles (yes/no) |
| pk-double-to-8-find-a-double | extra 1; slide 15 | thumbs-up and thumbs-down hands in green/red circles (yes/no) |
| pk-double-to-8-find-a-double | slide 7 (I Do 1) | 3 hands each showing 2 fingers (1 hand, arrow, 2 hands) |
| pk-double-to-8-find-a-double | np slides 7, 8, 9, 10, 11, 15 | thumbs-up / thumbs-down emoji used as yes/no choice cards (emoji, not drawn) |
| pk-even-and-odd-sharing | sheet Check A; slides 4, 5 | thumbs-up and thumbs-down hands in green/red circles (yes/no) |
| pk-explore-own-pattern-rules | sheet Warm-up 1; slides 2, 3 | hand showing 4 fingers (thumb folded) |
| pk-find-0-to-5 | sheet Check B; slides 4, 5 | hand showing 3 fingers (short 4th finger stub, thumb folded) |
| pk-find-0-to-5 | sheet You Do 2; slide 13 | hand showing 2 fingers (match card) |
| pk-find-0-to-5 | sheet Exit 1; slide 14 | hand showing 2 fingers (distractor card) |
| pk-find-0-to-5 | slide 9 (We Do 1) | closed fist (0) and hand showing 3 fingers, sort items |
| pk-find-0-to-5 | slide 11 (We Do 3); np slide 11 | hand showing 3 fingers (with short 4th finger stub) |
| pk-identify-units-of-repeating-patterns | slide 10 (We Do 2); np slide 10 | 4 clapping-hands cards in the clap, clap, jump pattern |
| pk-compare-circles-and-triangles | sheet Warm-up 1; slide 2; slide 3 | hand showing 3 fingers (count the fingers) |
| pk-compare-circles-and-triangles | np slide 8 (I Do 2); np slide 15 (Exit 1) | thumbs up / thumbs down yes-no choice cards |
| pk-double-to-8-make-a-double | sheet Check A; slide 4; slide 5 | thumb up (green) and thumb down (red) drawn answer icons |
| pk-double-to-8-make-a-double | np slide 4 (Check A) | thumbs up / thumbs down yes-no choice cards |
| pk-conceptual-subitising-to-5 | np slide 10 (We Do 2) | thumbs up / thumbs down yes-no choice cards |
| pk-explain-shape-arrangements | sheet Warm-up 1; slide 2; slide 3 | hand showing 4 fingers (count the fingers) |
| pk-explore-sharing | sheet Warm-up 1; slide 2; slide 3 | hand showing 5 fingers (count the fingers) |
| pk-explore-sharing | np slide 9 (We Do 1); np slide 10 (We Do 2); np slide 16 (Extra 1) | thumbs up / thumbs down yes-no choice cards |
| pk-find-1-2-and-3 | sheet You Do 3; slide 12-13 (You Do 3) | hand showing 2 fingers (count the fingers) |
| pk-find-1-2-and-3 | sheet Exit 1; slide 14; np slide 14 | hand showing 2 fingers (card in "cards that show 2") |
| pk-find-1-2-and-3 | slide 6 (Let's learn) | hand showing 2 fingers |
| pk-find-1-2-and-3 | slide 8 (I Do 2); np slide 8 | hand showing 2 fingers (card) |
| pk-find-1-2-and-3 | slide 9 (We Do 1); np slide 9 | hand showing 3 fingers (card) |
| pk-find-1-2-and-3 | slide 10 (We Do 2); np slide 10 | hand showing 1 finger (card) |
| pk-find-6-7-and-8 | extra 2; slide 17 (Extra 2) | two hands showing 5 and 2 (7) |
| pk-find-6-7-and-8 | slide 6 (Let's learn) | two hands showing 5 and 3 (8) |
| pk-find-6-7-and-8 | slide 9 (We Do 1) | two hands showing 5 and 2 (count the fingers) |
| pk-find-6-7-and-8 | np slide 8 (I Do 2) | thumbs up / thumbs down yes-no choice cards |
| pk-compare-numbers-to-10 | sheet Warm-up 1; slide 2 (Warm-up 1); slide 3 (Warm-up answers 1) | drawn hand showing 5 fingers ("Count the fingers") |
| pk-composition-of-1-2-and-3 | sheet Warm-up 1; slide 2 (Warm-up 1); slide 3 (Warm-up answers 1) | drawn hand showing 3 fingers ("Count the fingers"; thumb drawn as a loose circle) |
| pk-copy-and-continue-simple-patterns | sheet Warm-up 1; slide 2 (Warm-up 1); slide 3 (Warm-up answers 1) | drawn hand showing 2 fingers ("Count the fingers") |
| pk-copy-and-continue-simple-patterns | slide 7 (I Do 1); np slide 7 | clapping hands picture (3 cards in the clap, jump pattern) |
| pk-create-simple-patterns | slide 9 (We Do 1); np slide 9 | clapping hands picture (clap card in the action-pattern choice box) |
| pk-doubles-to-10-find-a-double | sheet Check A; slide 4; slide 5; np slide 4 | drawn hand showing 4 fingers ("Count the fingers") |
| pk-doubles-to-10-find-a-double | sheet Check B; slide 4; slide 5 | two drawn hands each showing 2 fingers (double 2) |
| pk-doubles-to-10-find-a-double | slide 6 (Let's learn) | two drawn hands each showing 4 fingers (double 4 example) |
| pk-doubles-to-10-find-a-double | slide 7 (I Do 1); np slide 7 | two drawn hands each showing 5 (double 5); fingers tool also draws two hands |
| pk-doubles-to-10-find-a-double | slide 8 (I Do 2); np slide 8 | drawn hand showing 4 (double 4); tool panel hands |
| pk-doubles-to-10-find-a-double | slide 9 (We Do 1); np slide 9 | drawn hand showing 3 (double 3) |
| pk-explore-capacity | np slide 10 (We Do 2) | thumbs-up and thumbs-down hand pictures on the yes / no answer cards |
| pk-explore-length | sheet Check B; slide 4; slide 5 | thumbs-up and thumbs-down hand icons used as yes / no choices |
| pk-explore-simple-patterns | sheet Check B; slide 4; slide 5 | clapping hands picture (two palms, "Copy me: clap, jump") |
| pk-explore-simple-patterns | slide 11 (We Do 3); np slide 11 | clapping hands picture (3 clap cards in the clap, jump pattern) |
| pk-find-9-and-10 | sheet You Do 2; slide 14 answer | two drawn hands showing 5 and 5 (10) on a choice card |
| pk-find-9-and-10 | sheet Exit ticket; slide 15 | two drawn hands showing 5 and 3 (8) on a choice card |
| pk-find-9-and-10 | slide 9 (We Do 1); np slide 9 | two drawn hands showing 5 and 3 (8) on a choice card |
| pk-find-9-and-10 | slide 10 (We Do 2); np slide 10 | two drawn hands showing 5 and 5 (10) on a choice card |
| pk-identify-and-name-shapes-with-4-sides | np slide 11 (We Do 3) | thumbs-up and thumbs-down hand pictures on the yes / no answer cards |
| pk-add-more | slide 7 (I Do 1) | two drawn hands: one showing 5, one showing 2 (adding 2 more to 5) |
| pk-compare-capacity | sheet Warm-up 1; slides 2-3 (Warm-up 1) | hand showing 2 fingers (count the fingers) |
| pk-compare-size | sheet Warm-up 1; slides 2-3 (Warm-up 1) | hand showing 2 fingers (count the fingers) |
| pk-create-sorting-rules | sheet Warm-up 4; slides 2-3 (Warm-up 4) | hand showing 4 fingers (count the fingers) |
| pk-doubles-to-10-make-a-double | sheet Warm-up 1; slides 2-3 (Warm-up 1) | hand showing 4 fingers (count the fingers) |
| pk-explore-even-and-odd | sheet Warm-up 4; slides 2-3 (Warm-up 4) | two hands each showing 4 fingers (double 4) |
| pk-explore-sorting-techniques | sheet Warm-up 2; slides 2-3 (Warm-up 2) | hand showing 2 fingers (count the fingers) |
| pk-identify-more-complex-patterns | slides 6-11 (Let us learn, I Do, We Do); sheet Exit 1; slide 15 | clapping hands cards in clap and stamp action patterns |
| pk-introduce-zero | sheet Warm-up 1; slides 2, 3 | open hand showing 5 (4 fingers and a stick thumb), count right (key 5) |
| pk-introduce-zero | extra 2; slide 16 (Extra 2) | closed fist for 0 (thumb drawn as a small circle on the side), right as zero |
| pk-make-pairs-odd-and-even | sheet Warm-up 1; slides 2, 3 | 2 hands: open hand (5) and a hand showing 1 (index up, 3 folded fingers, thumb circle); 6 is right |
| pk-match-pictures-and-objects | sheet Warm-up 2; slides 2, 3 | hand showing 2 (index and middle up, 2 folded fingers, thumb circle); key 2 is right |
| pk-represent-0-to-5 | slide 6 (Let's learn) | hand showing 3 (3 fingers up, little finger folded, thumb circle); matches the frame and the 3 card |
| pk-represent-0-to-5 | slide 7 (I Do 1) | hand showing 4 (4 fingers up, thumb folded as a circle); right |
| pk-represent-0-to-5 | slide 8 (I Do 2) | closed fist for 0; right |
| pk-represent-0-to-5 | sheet You Do 2; slides 13, 14 | hand showing 1 (index up, 3 folded fingers, thumb circle) as a distractor for 0; right |
| pk-represent-0-to-5 | extra 1; slide 16 | open hand showing 5 (4 fingers and a stick thumb) matched to 5; right |
| pk-represent-4-and-5 | slide 10 (We Do 2) | 3 hands: open hand (5), hand showing 3 (index, middle, ring up; little finger and thumb folded) and hand showing 2; right for 5 = 3 and 2 |
| pk-represent-9-and-10 | slide 7 (I Do 1) | 2 new-style hands (fingernails, thumb out): 5 and 4; the 4 is 3 fingers plus the thumb with the little finger folded (not Tim's finger order) |
| pk-represent-9-and-10 | sheet Check B; slides 4, 5 | 2 new-style hands: 5 and 3; the 3 is index, middle and the thumb (not Tim's finger order); key 8 right only if the thumb counts |
| pk-represent-9-and-10 | extra 1; slide 16 | 2 new-style hands: 5 and 4 (3 fingers plus thumb) = 9; key right only if the thumb counts |
| pk-rotate-shapes | sheet Warm-up 1; slides 2, 3 | hand showing 3 (index, middle, ring up; little finger and thumb folded), key 3 right |
| pk-sort-objects-to-a-type | sheet Warm-up 2; slides 2, 3 | hand showing 2 (index and middle up, 2 folded fingers, thumb circle); key 2 right |
| pk-subitise-0-to-5 | slide 7 (I Do 1) | hand showing 3 (index, middle, ring up; little finger and thumb folded) beside 3 candles; right |
| pk-subitise-0-to-5 | slide 8 (I Do 2) | closed fist for 0 beside a cake with no candles; right |
| pk-subitise-1-2-and-3 | slide 7 (I Do 1) | hand showing 2 (index and middle up, 2 folded fingers, thumb circle); right |
| pk-subitise-1-2-and-3 | slide 8 (I Do 2) | hand showing 3 (index, middle, ring up; little finger and thumb folded); right |
| pk-subitise-4-and-5 | slide 7 (I Do 1) | hand showing 4 (4 fingers up, thumb folded as a circle); right |
| pk-subitise-4-and-5 | slide 8 (I Do 2) | open hand showing 5; right |
| pk-subitise-4-and-5 | extra 1; slide 16 | 2 hands in match cards: 3 (index, middle, ring; thumb circle) and open 5; both right |
| pk-take-away | sheet Check B; slides 4, 5 | open hand (5) plus 2 small choice hands: 4 (4 fingers, thumb folded) and 3 (index, middle, ring; little finger and thumb folded); counts right, choice hands very small |
| pk-use-3-d-shapes-for-tasks | sheet Warm-up 1; slides 2, 3 | hand showing 3 (index, middle, ring up; little finger and thumb folded); key 3 right |

## Lessons checked

110 of 110 lessons checked by eye.

| Lesson | Images viewed | Faults |
|---|---|---|
| pk-1-less | 13 | 4 |
| pk-1-more | 12 | 4 |
| pk-3-d-shapes-in-the-environment | 13 | 8 |
| pk-add-more | 14 | 4 |
| pk-bonds-to-10-2-parts | 13 | 2 |
| pk-bonds-to-10-3-parts | 11 | 5 |
| pk-build-numbers-beyond-10-10-13 | 11 | 6 |
| pk-build-numbers-beyond-10-14-20 | 13 | 3 |
| pk-combine-2-groups | 13 | 4 |
| pk-combine-shapes-with-4-sides | 11 | 6 |
| pk-compare-amounts | 11 | 3 |
| pk-compare-capacity | 13 | 5 |
| pk-compare-capacity-spring | 13 | 3 |
| pk-compare-circles-and-triangles | 13 | 5 |
| pk-compare-height | 11 | 2 |
| pk-compare-length | 14 | 3 |
| pk-compare-mass | 13 | 5 |
| pk-compare-mass-spring | 11 | 3 |
| pk-compare-numbers-to-10 | 11 | 3 |
| pk-compare-size | 12 | 2 |
| pk-compose-shapes | 13 | 3 |
| pk-composition | 11 | 4 |
| pk-composition-of-1-2-and-3 | 11 | 5 |
| pk-composition-of-1-5 | 13 | 4 |
| pk-composition-of-4-and-5 | 13 | 3 |
| pk-composition-of-6-7-and-8 | 13 | 2 |
| pk-composition-to-10 | 11 | 3 |
| pk-conceptual-subitising | 13 | 2 |
| pk-conceptual-subitising-to-10 | 15 | 4 |
| pk-conceptual-subitising-to-5 | 10 | 4 |
| pk-continue-patterns-beyond-10-10-13 | 11 | 5 |
| pk-continue-patterns-beyond-10-14-20 | 14 | 4 |
| pk-copy-2-d-shape-pictures | 14 | 3 |
| pk-copy-and-continue-patterns | 12 | 4 |
| pk-copy-and-continue-simple-patterns | 11 | 4 |
| pk-create-own-maps-and-plans-from-story-situations | 14 | 5 |
| pk-create-own-maps-from-familiar-places | 15 | 8 |
| pk-create-own-pattern-rules | 12 | 4 |
| pk-create-simple-patterns | 10 | 3 |
| pk-create-sorting-rules | 14 | 2 |
| pk-decompose-shapes | 14 | 2 |
| pk-deepen-understanding | 13 | 2 |
| pk-describe-position | 12 | 6 |
| pk-describe-positions | 12 | 4 |
| pk-double-to-8-find-a-double | 14 | 2 |
| pk-double-to-8-make-a-double | 10 | 5 |
| pk-doubles-to-10-find-a-double | 9 | 5 |
| pk-doubles-to-10-make-a-double | 15 | 4 |
| pk-even-and-odd-sharing | 14 | 6 |
| pk-explain-shape-arrangements | 12 | 4 |
| pk-explore-capacity | 10 | 5 |
| pk-explore-even-and-odd | 13 | 2 |
| pk-explore-grouping | 15 | 3 |
| pk-explore-height | 12 | 4 |
| pk-explore-length | 11 | 2 |
| pk-explore-mapping | 11 | 5 |
| pk-explore-own-pattern-rules | 15 | 3 |
| pk-explore-sharing | 12 | 4 |
| pk-explore-simple-patterns | 11 | 5 |
| pk-explore-sorting-techniques | 13 | 4 |
| pk-find-0-to-5 | 13 | 4 |
| pk-find-1-2-and-3 | 12 | 4 |
| pk-find-2-d-shapes-within-3-d-shapes | 11 | 4 |
| pk-find-2-d-shapes-within-3-d-shapes-summer | 14 | 3 |
| pk-find-4-and-5 | 15 | 2 |
| pk-find-6-7-and-8 | 11 | 2 |
| pk-find-9-and-10 | 11 | 3 |
| pk-find-a-balance | 16 | 4 |
| pk-give-instructions-to-build | 15 | 6 |
| pk-grouping | 11 | 2 |
| pk-how-many-did-i-add | 11 | 5 |
| pk-how-many-did-i-take-away | 20 | 4 |
| pk-identify-a-set | 15 | 3 |
| pk-identify-and-name-circles-and-triangles | 20 | 3 |
| pk-identify-and-name-shapes-with-4-sides | 11 | 5 |
| pk-identify-more-complex-patterns | 20 | 3 |
| pk-identify-units-of-repeating-patterns | 15 | 1 |
| pk-introduce-zero | 19 | 3 |
| pk-make-arrangements-of-10 | 20 | 3 |
| pk-make-pairs-odd-and-even | 19 | 3 |
| pk-manipulate-shapes | 17 | 2 |
| pk-match-objects | 20 | 1 |
| pk-match-pictures-and-objects | 20 | 2 |
| pk-my-day-and-night | 19 | 3 |
| pk-order-and-sequence-time | 20 | 3 |
| pk-patterns-and-relationships | 19 | 2 |
| pk-patterns-in-the-environment | 20 | 3 |
| pk-play-with-and-build-doubles | 19 | 3 |
| pk-recognise-and-name-3-d-shapes | 19 | 3 |
| pk-replicate-and-build-scenes-and-constructions | 20 | 3 |
| pk-represent-0-to-5 | 19 | 3 |
| pk-represent-1-2-and-3 | 20 | 3 |
| pk-represent-4-and-5 | 20 | 4 |
| pk-represent-6-7-and-8 | 20 | 3 |
| pk-represent-9-and-10 | 20 | 4 |
| pk-represent-maps-with-models | 20 | 3 |
| pk-rotate-shapes | 20 | 3 |
| pk-select-shapes-for-a-purpose | 20 | 2 |
| pk-shapes-in-the-environment | 20 | 3 |
| pk-sharing | 20 | 3 |
| pk-sort-objects-to-a-type | 20 | 4 |
| pk-subitise-0-to-5 | 18 | 4 |
| pk-subitise-1-2-and-3 | 20 | 2 |
| pk-subitise-4-and-5 | 20 | 2 |
| pk-take-away | 20 | 3 |
| pk-talk-about-time | 20 | 3 |
| pk-use-3-d-shapes-for-tasks | 19 | 3 |
| pk-verbal-counting-beyond-20 | 20 | 2 |
| pk-verbal-counting-patterns | 20 | 2 |
| pk-visualise-from-different-positions | 19 | 2 |

## Appendix: key labels over pictures

Script check (bounding boxes of the red key note against the drawn shapes), confirmed by eye on 148 card screenshots.

| Key file | Item | Key note (start) |
|---|---|---|
| lessons/tests/pk-3-d-shapes-patterns/priority-post-key.html | 4 | Answer: cube to square, cylinder to circ |
| lessons/tests/pk-3-d-shapes-patterns/priority-post-key.html | 5 | Answer: the ball and the orange |
| lessons/tests/pk-3-d-shapes-patterns/priority-pre-key.html | 4 | Answer: cube to square, cylinder to circ |
| lessons/tests/pk-3-d-shapes-patterns/priority-pre-key.html | 5 | Answer: 1. The tin (and the purple cylin |
| lessons/tests/pk-3-d-shapes-patterns/standard-post-key.html | 2 | Answer: cube to square, cylinder to circ |
| lessons/tests/pk-addition-subtraction/essential-post-key.html | 3 | Answer: 2 (in the middle) |
| lessons/tests/pk-addition-subtraction/essential-post-key.html | 4 | Answer: 2 (on the left) |
| lessons/tests/pk-addition-subtraction/essential-pre-key.html | 5 | Answer: 3 were taken away. Then: first 8 |
| lessons/tests/pk-addition-subtraction/essential-pre-key.html | 6 | Answer: 2 (on the left) |
| lessons/tests/pk-addition-subtraction/priority-post-key.html | 3 | Answer: 2 (in the middle) |
| lessons/tests/pk-addition-subtraction/priority-post-key.html | 4 | Answer: 2 (on the left) |
| lessons/tests/pk-addition-subtraction/priority-pre-key.html | 6 | Answer: 3 were taken away. Then: first 8 |
| lessons/tests/pk-addition-subtraction/standard-post-key.html | 3 | Answer: 2 (in the middle) |
| lessons/tests/pk-addition-subtraction/standard-post-key.html | 4 | Answer: 2 (on the left) |
| lessons/tests/pk-addition-subtraction/standard-pre-key.html | 6 | Answer: 3 were taken away. Then: first 8 |
| lessons/tests/pk-circles-triangles-position/essential-pre-key.html | 1 | Answer: the middle shape: “It has 3 stra |
| lessons/tests/pk-circles-triangles-position/essential-pre-key.html | 3 | Answer: “Teddy is under the chair.” Then |
| lessons/tests/pk-circles-triangles-position/essential-pre-key.html | 4 | Answer: the bottom picture (the cat on t |
| lessons/tests/pk-circles-triangles-position/priority-post-key.html | 4 | Answer: orange to the circle, tent to th |
| lessons/tests/pk-circles-triangles-position/priority-pre-key.html | 5 | Answer: “Teddy is under the chair.” Then |
| lessons/tests/pk-circles-triangles-position/priority-pre-key.html | 6 | Answer: the bottom picture (the cat on t |
| lessons/tests/pk-circles-triangles-position/standard-post-key.html | 3 | Answer: circle to circle, triangle to tr |
| lessons/tests/pk-circles-triangles-position/standard-pre-key.html | 1 | Answer: the middle shape: “It has 3 stra |
| lessons/tests/pk-circles-triangles-position/standard-pre-key.html | 3 | Answer: yes: “It has 3 straight sides an |
| lessons/tests/pk-circles-triangles-position/standard-pre-key.html | 6 | Answer: “Teddy is under the chair.” Then |
| lessons/tests/pk-compare-size-mass-capacity-patterns/essential-pre-key.html | 1 | Answer: the left apple is bigger; the ri |
| lessons/tests/pk-compare-size-mass-capacity-patterns/essential-pre-key.html | 3 | Answer: any shirt named: stripy, spotty |
| lessons/tests/pk-compare-size-mass-capacity-patterns/essential-pre-key.html | 5 | Answer: blue, yellow, blue, yellow, then |
| lessons/tests/pk-compare-size-mass-capacity-patterns/priority-pre-key.html | 1 | Answer: the left apple is bigger; the ri |
| lessons/tests/pk-compare-size-mass-capacity-patterns/priority-pre-key.html | 6 | Answer: blue, yellow, blue, yellow, then |
| lessons/tests/pk-compare-size-mass-capacity-patterns/standard-pre-key.html | 1 | Answer: the left apple is bigger; the ri |
| lessons/tests/pk-compare-size-mass-capacity-patterns/standard-pre-key.html | 3 | Answer: the big cup. “The big cup holds |
| lessons/tests/pk-compare-size-mass-capacity-patterns/standard-pre-key.html | 4 | Answer: any shirt named: stripy, spotty |
| lessons/tests/pk-compare-size-mass-capacity-patterns/standard-pre-key.html | 5 | Answer: blue, yellow, blue, yellow, then |
| lessons/tests/pk-compare-size-mass-capacity-patterns/standard-pre-key.html | 6 | Answer: any AB pattern: red, yellow, red |
| lessons/tests/pk-compose-decompose-shapes/essential-post-key.html | 1 | Answer: 6 |
| lessons/tests/pk-compose-decompose-shapes/essential-post-key.html | 2 | Answer: the red shape and the green tria |
| lessons/tests/pk-compose-decompose-shapes/essential-post-key.html | 3 | Answer: the 2 rectangles (in the middle) |
| lessons/tests/pk-compose-decompose-shapes/essential-post-key.html | 4 | Answer: the big triangle |
| lessons/tests/pk-compose-decompose-shapes/priority-post-key.html | 1 | Answer: cube to square, cylinder to circ |
| lessons/tests/pk-compose-decompose-shapes/priority-post-key.html | 5 | Answer: 3 |
| lessons/tests/pk-compose-decompose-shapes/priority-post-key.html | 6 | Answer: the 2 triangles (on the left) |
| lessons/tests/pk-compose-decompose-shapes/standard-post-key.html | 1 | Answer: cube to square, cylinder to circ |
| lessons/tests/pk-compose-decompose-shapes/standard-post-key.html | 5 | Answer: 3 |
| lessons/tests/pk-compose-decompose-shapes/standard-post-key.html | 6 | Answer: the house on the right (round wi |
| lessons/tests/pk-compose-decompose-shapes/standard-pre-key.html | 6 | Answer: a triangle roof on top of the sq |
| lessons/tests/pk-length-height-time/essential-post-key.html | 4 | Answer: the child in green. “The girl is |
| lessons/tests/pk-length-height-time/priority-post-key.html | 4 | Answer: the child in green. “The girl is |
| lessons/tests/pk-length-height-time/priority-post-key.html | 5 | Answer: 3, 1, 2 (the tower of 1 is first |
| lessons/tests/pk-length-height-time/priority-pre-key.html | 4 | Answer: the blue tower |
| lessons/tests/pk-length-height-time/priority-pre-key.html | 6 | Answer: the flower (bottom right) |
| lessons/tests/pk-length-height-time/standard-post-key.html | 4 | Answer: the blue tower |
| lessons/tests/pk-length-height-time/standard-pre-key.html | 3 | Answer: tall: green tower; short: yellow |
| lessons/tests/pk-mass-capacity/essential-post-key.html | 3 | Answer: 4 |
| lessons/tests/pk-mass-capacity/essential-post-key.html | 4 | Answer: stones drawn up to the top of th |
| lessons/tests/pk-mass-capacity/priority-post-key.html | 3 | Answer: 4 |
| lessons/tests/pk-mass-capacity/priority-post-key.html | 4 | Answer: stones drawn up to the top of th |
| lessons/tests/pk-mass-capacity/standard-post-key.html | 4 | Answer: the big teddy to the big box; th |
| lessons/tests/pk-mass-capacity/standard-post-key.html | 6 | Answer: the glass colored blue right to |
| lessons/tests/pk-mass-capacity/standard-pre-key.html | 1 | Answer: “The book is heavier than the pe |
| lessons/tests/pk-mass-capacity/standard-pre-key.html | 3 | Answer: the big cup. “The big cup holds |
| lessons/tests/pk-match-sort-compare/essential-post-key.html | 1 | Answer: ball to ball, cat to cat, apple |
| lessons/tests/pk-match-sort-compare/essential-post-key.html | 4 | Answer: leaves to the leaf hoop, stones |
| lessons/tests/pk-match-sort-compare/essential-pre-key.html | 1 | Answer: the pencil (middle). “The pencil |
| lessons/tests/pk-match-sort-compare/essential-pre-key.html | 2 | Answer: the duck (middle) |
| lessons/tests/pk-match-sort-compare/essential-pre-key.html | 6 | Answer: lines from 2 spoons to 2 mugs; 2 |
| lessons/tests/pk-match-sort-compare/priority-post-key.html | 6 | Answer: lines from 2 spoons to 2 mugs; 2 |
| lessons/tests/pk-match-sort-compare/priority-pre-key.html | 1 | Answer: the pencil (middle). “The pencil |
| lessons/tests/pk-match-sort-compare/priority-pre-key.html | 2 | Answer: the ball card (last). “The ball |
| lessons/tests/pk-match-sort-compare/standard-post-key.html | 6 | Answer: lines from 2 spoons to 2 mugs; 2 |
| lessons/tests/pk-match-sort-compare/standard-pre-key.html | 1 | Answer: the pencil (middle). “The pencil |
| lessons/tests/pk-match-sort-compare/standard-pre-key.html | 2 | Answer: the ball card (last). “The ball |
| lessons/tests/pk-numbers-4-5/essential-post-key.html | 2 | Answer: 5 |
| lessons/tests/pk-numbers-4-5/essential-post-key.html | 3 | Answer: the cross of 5 to 5 fingers, the |
| lessons/tests/pk-numbers-4-5/essential-post-key.html | 4 | Answer: 5 candles drawn on the cake |
| lessons/tests/pk-numbers-4-5/essential-pre-key.html | 3 | Answer: the cross of 5 to 5 fingers, the |
| lessons/tests/pk-numbers-4-5/priority-post-key.html | 2 | Answer: 5 |
| lessons/tests/pk-numbers-4-5/priority-post-key.html | 3 | Answer: the cross of 5 to 5 fingers, the |
| lessons/tests/pk-numbers-4-5/priority-post-key.html | 4 | Answer: 5 candles drawn on the cake |
| lessons/tests/pk-numbers-4-5/priority-pre-key.html | 3 | Answer: the cross of 5 to 5 fingers, the |
| lessons/tests/pk-numbers-4-5/standard-post-key.html | 2 | Answer: 5 |
| lessons/tests/pk-numbers-4-5/standard-post-key.html | 3 | Answer: the cross of 5 to 5 fingers, the |
| lessons/tests/pk-numbers-4-5/standard-post-key.html | 4 | Answer: 5 candles drawn on the cake |
| lessons/tests/pk-numbers-4-5/standard-pre-key.html | 3 | Answer: the cross of 5 to 5 fingers, the |
| lessons/tests/pk-numbers-6-7-8-doubles/essential-pre-key.html | 3 | Answer: 2 (4 is a part and 2 is a part. |
| lessons/tests/pk-numbers-6-7-8-doubles/essential-pre-key.html | 4 | Answer: 6 is even (3 pairs, everyone has |
| lessons/tests/pk-numbers-6-7-8-doubles/priority-post-key.html | 6 | Answer: 6 (5 and 1) |
| lessons/tests/pk-numbers-6-7-8-doubles/priority-pre-key.html | 3 | Answer: 6 is even (3 pairs, everyone has |
| lessons/tests/pk-numbers-6-7-8-doubles/priority-pre-key.html | 5 | Answer: “2 and 3 make 5.” “There are 5 a |
| lessons/tests/pk-numbers-6-7-8-doubles/priority-pre-key.html | 6 | Answer: “6 is a part and 1 is a part. Th |
| lessons/tests/pk-numbers-6-7-8-doubles/standard-post-key.html | 6 | Answer: 6 (5 and 1) |
| lessons/tests/pk-numbers-6-7-8-doubles/standard-pre-key.html | 3 | Answer: 6 is even (3 pairs, everyone has |
| lessons/tests/pk-numbers-6-7-8-doubles/standard-pre-key.html | 5 | Answer: “2 and 3 make 5.” “There are 5 a |
| lessons/tests/pk-numbers-6-7-8-doubles/standard-pre-key.html | 6 | Answer: “6 is a part and 1 is a part. Th |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/essential-post-key.html | 1 | Answer: 11 (10 and 1) |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/essential-post-key.html | 3 | Answer: 15 |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/essential-pre-key.html | 4 | Answer: 13: “13 comes after 12 and befor |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/essential-pre-key.html | 6 | Answer: 20 and 30 |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/priority-post-key.html | 1 | Answer: 11 (10 and 1) |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/priority-post-key.html | 3 | Answer: 15 |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/priority-pre-key.html | 4 | Answer: 13: “13 comes after 12 and befor |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/priority-pre-key.html | 6 | Answer: 20 and 30 |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/standard-post-key.html | 1 | Answer: 11 (10 and 1) |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/standard-post-key.html | 3 | Answer: 15 |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/standard-pre-key.html | 4 | Answer: 13: “13 comes after 12 and befor |
| lessons/tests/pk-numbers-beyond-10-to-20-beyond/standard-pre-key.html | 6 | Answer: 20 and 30 |
| lessons/tests/pk-patterns-position-maps/essential-post-key.html | 1 | Answer: a loop around yellow, yellow, gr |
| lessons/tests/pk-patterns-position-maps/essential-post-key.html | 2 | Answer: green, red, blue; green, red, bl |
| lessons/tests/pk-patterns-position-maps/priority-post-key.html | 2 | Answer: blue, yellow, blue, yellow, blue |
| lessons/tests/pk-patterns-position-maps/priority-post-key.html | 5 | Answer: the playground (the orange place |
| lessons/tests/pk-patterns-position-maps/priority-pre-key.html | 2 | Answer: any rule repeated (e.g. red, red |
| lessons/tests/pk-patterns-position-maps/priority-pre-key.html | 5 | Answer: names a place (school, playgroun |
| lessons/tests/pk-patterns-position-maps/standard-post-key.html | 2 | Answer: purple, red, green |
| lessons/tests/pk-patterns-position-maps/standard-post-key.html | 4 | Answer: the playground (the orange place |
| lessons/tests/pk-patterns-position-maps/standard-pre-key.html | 4 | Answer: names a place (school, playgroun |
| lessons/tests/pk-patterns-position-maps/standard-pre-key.html | 5 | Answer: points to the house on both; “Th |
| lessons/tests/pk-shapes-with-4-sides-day-night/priority-post-key.html | 2 | Answer: orange to the circle, tent to th |
| lessons/tests/pk-shapes-with-4-sides-day-night/priority-pre-key.html | 2 | Answer: the wheel and the button |
| lessons/tests/pk-shapes-with-4-sides-day-night/standard-post-key.html | 2 | Answer: orange to the circle, tent to th |
| lessons/tests/pk-shapes-with-4-sides-day-night/standard-pre-key.html | 2 | Answer: the wheel and the button |
| lessons/tests/pk-sharing-grouping-doubles/essential-pre-key.html | 1 | Answer: 4 on each plate (8 altogether) |
| lessons/tests/pk-sharing-grouping-doubles/priority-post-key.html | 1 | Answer: no (2 and 1: one plate has more) |
| lessons/tests/pk-sharing-grouping-doubles/priority-pre-key.html | 1 | Answer: no (4 and 1: one plate has more) |
| lessons/tests/pk-sharing-grouping-doubles/priority-pre-key.html | 3 | Answer: 4 on each plate (8 altogether) |
| lessons/tests/pk-sharing-grouping-doubles/priority-pre-key.html | 4 | Answer: 2 cookies on each plate |
| lessons/tests/pk-sharing-grouping-doubles/standard-post-key.html | 1 | Answer: no (2 and 1: one plate has more) |
| lessons/tests/pk-sharing-grouping-doubles/standard-post-key.html | 5 | Answer: even (3 and 3, none left over) |
| lessons/tests/pk-sharing-grouping-doubles/standard-post-key.html | 6 | Answer: 2 spots drawn; double 2 is 4 |
| lessons/tests/pk-sharing-grouping-doubles/standard-pre-key.html | 1 | Answer: no (4 and 1: one plate has more) |
| lessons/tests/pk-sharing-grouping-doubles/standard-pre-key.html | 2 | Answer: 4 on each plate (8 altogether) |
| lessons/tests/pk-sharing-grouping-doubles/standard-pre-key.html | 5 | Answer: 2 counters on each plate (4 is e |
| lessons/tests/rung-addition-subtraction-pk/rung-post-key.html | 3 | Answer: 2 (on the left) |
| lessons/tests/rung-addition-subtraction-pk/rung-post-key.html | 4 | Answer: 2 counters colored yellow: 2 wer |
| lessons/tests/rung-addition-subtraction-pk/rung-pre-key.html | 2 | Answer: 8 (in the middle) |
| lessons/tests/rung-addition-subtraction-pk/rung-pre-key.html | 4 | Answer: 2 (in the middle) |
| lessons/tests/rung-counting-place-value-pk/rung-post-key.html | 7 | Answer: 11 (10 and 1) |
| lessons/tests/rung-counting-place-value-pk/rung-pre-key.html | 3 | Answer: 6 is even (3 pairs, everyone has |
| lessons/tests/rung-counting-place-value-pk/rung-pre-key.html | 4 | Answer: “2 and 5 make 7.” “There are 7 a |
| lessons/tests/rung-counting-place-value-pk/rung-pre-key.html | 6 | Answer: any two parts that make 10 (for |
| lessons/tests/rung-counting-place-value-pk/rung-pre-key.html | 7 | Answer: 10 and 3: “13 has 10 and 3.” |
| lessons/tests/rung-geometry-pk/rung-pre-key.html | 3 | Answer: the cylinder (lying down, it rol |
| lessons/tests/rung-geometry-pk/rung-pre-key.html | 6 | Answer: the picture on the right (the ba |
| lessons/tests/rung-measurement-pk/rung-post-key.html | 4 | Answer: 2 |
| lessons/tests/rung-measurement-pk/rung-pre-key.html | 3 | Answer: blue, yellow, blue, yellow, then |
| lessons/tests/rung-measurement-pk/rung-pre-key.html | 4 | Answer: 3: “The mass of the plum is 3 cu |
| lessons/tests/rung-multiplication-division-operations-pk/rung-post-key.html | 4 | Answer: even (3 and 3, none left over) |
| lessons/tests/rung-multiplication-division-operations-pk/rung-pre-key.html | 2 | Answer: 4 on each plate (8 altogether) |
| lessons/tests/rung-multiplication-division-operations-pk/rung-pre-key.html | 4 | Answer: 2 counters on each plate (4 is e |
