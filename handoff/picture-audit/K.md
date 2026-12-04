# K picture audit

Section 1: assessments and keys. Section 2: lesson findings by reviewer. Section 3: one checked list for all 119 lessons, and totals by severity and fault type. Example crops: `handoff/picture-audit/examples/k/`.

## 1. Assessments and keys

Checked: 474 K cut-outs (11 unit assessments x 3 pacings x pre/post, 5 K rungs) plus 42 K strand cut-outs; 377 unique images after removing exact duplicates, all viewed by eye. Keys: 16 key papers viewed (every K unit standard-pre key and every K rung pre key); the rest share the same template.

Item ids are the cut-out names in `lessons/tests/<unit>/paper/<id>.png`. A `*` means the same picture appears in other pacings or the rung copy.

| File | Item | Fault type | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| tests/strand-measurement/paper | MEA-K-A1, A2, A3, B1, B2, B3 | Picture not matching the words | All 6 K Measurement strand cut-outs show a different, older question than items.json and A.html/B.html. A1 png "Choose the bigger ball" vs item "How many cubes balance the apple?" (key 4); A2 "Choose the heavier fruit" vs "Choose the longer cube train" (B); A3 "Choose the longest ribbon" vs "Circle the container with the greater capacity" (B); B1 "Choose the smaller camel" vs "How many cubes balance the car?" (9); B2 "Choose the lighter one" (feather/book) vs "Choose the longer cube train" (A); B3 "Choose the tallest tower" vs "container with the greater capacity" (A). The Form would show the wrong picture with the wrong key. | Re-run paper_cutouts after the Measurement strand re-render (blocked on Tim's 29 Nov wording and the missing renderer). Check the other grades' MEA cut-outs too. | wrong |
| tests/k-mass-and-volume | K_MD_2-standard-post-4 "Circle the glass that is nearly full" (key B); also RUNG_measurement_K-rung-post-5 | Unclear picture | Glass A is filled to about 96% (just under the rim) and B to about 82%. A also reads as "nearly full", so two answers look right. | Draw A full to the brim (or overflowing) so only B is nearly full. | misleading |
| tests/k-shape | K_G_1-standard-pre-5 "Draw the next 2 shapes" (key circle, circle); also RUNG_geometry_K-rung-pre-7 | Picture gives a wrong cue | The two blanks are dashed SQUARES, which hints that the next shape is a square. | Use neutral blanks (dashed line or same-size dashed frame clearly not a pattern shape, e.g. a "?" box with rounded corners). | misleading |
| tests/k-shape | K_G_1-essential-post-7 "Circle the shape the 2 rectangles make" (key square) | Picture not matching the words | The two rectangles are long, flat bars drawn side by side ("[ ] + [ ] = ?"); side by side they make a long rectangle, not a square. Only the key note says "one on top of the other". | Draw them stacked (or show the joined outline). Use a rectangle distractor instead of circle. | misleading |
| tests/k-position-and-direction | K_G_3-essential-post-4 and K_G_3-priority-post-4 "The car moves to the dot" (key backwards) | Details don't match | The car faces left and carries a green arrow pointing LEFT, but the dot is to its RIGHT. The arrow reads as the direction of travel, away from the dot. | Drop the arrow (show facing with the headlight), or add a dashed path to the dot. | misleading |
| tests/k-addition-and-subtraction-within-10 | K_CC_1-essential-post-7, K_CC_1-essential-pre-7 * "Circle the words" (1 vs 2, 1 vs 3) | Overlapping / wrapping | The sentence "1 is [less than] [greater than] [equal to] 2." breaks: one choice sits inline after "1 is", the other two wrap to a new line, and "2." is orphaned at the bottom. It reads as if "less than" is already chosen. | Full sentence "1 is ___ 2." then lettered choices A, B, C in one row below. | misleading |
| tests/k-addition-and-subtraction-within-10 | K_OA_2-essential-post-2, K_OA_2-essential-pre-2 * "First 3 birds. Then 4 (5) more come. Circle the number you count on from." | Picture unfinished / not matching words | No birds are drawn; only two small boxes with tiny numerals (about a quarter of the equation's size). | Draw the birds (3 + 4) and make the two number cards full size. | misleading |
| tests/k-addition-and-subtraction-within-10 | K_OA_2-essential-pre-4 "Count the jumps from 8 to 4" | Picture not matching the words | No jumps are drawn, only circles on 4 and 8. | Draw 4 hops back from 8 to 4 (with a gap between hops), or reword to "Draw the jumps". | misleading |
| tests/k-place-value-within-20, k-place-value-within-50 | K_NBT_2-essential-pre-1, K_NBT_1-essential-pre-1, K_NBT_1-priority-pre-1, K_CC_2-essential-pre-2, K_CC_2-priority-pre-2 "Fill in the numbers" | Picture not matching the words | The track 14 to 20 is fully printed (no blanks), and the two answers (18, 19) are on it. | Blank out 18 and 19 on the track. | misleading |
| tests/k-place-value-within-100 | RUNG_counting-place-value_K-rung-post-8 "Circle another way to sort" | Picture not matching the words | The "kind" card shows an apple and a car, but the hoops hold only apples (red/green, big/small), so "kind" doesn't fit. Picture and labels are tiny (about 6 pt). | Show fruit kinds in the card, enlarge. | misleading |
| tests/k-shape | K_G_1-priority-post-4, K_G_1-standard-post-4, RUNG_geometry_K-rung-post-6 "Circle the label for this group" (key squares) | Wrong distractor; overlap | Every square is also a rectangle, so "rectangles" is also a true label. The turned yellow square also pokes through the bottom of the hoop. | Use "triangles" or "circles" as the distractor; keep the square inside the hoop. | misleading |
| tests/k-addition-and-subtraction-within-10 | K_OA_1-essential-post-8, K_OA_1-essential-pre-8 * ("Jo has 7/8 sweets ... fewer") and RUNG_addition-subtraction_K-rung-pre-4, -post-4 | Overlapping | The blue answer-cue circle on 7/8/9/3 overlaps the neighboring labels; "9 10" are crowded at the right end. | Smaller circle or wider label spacing. | cosmetic |
| tests/rung-addition-subtraction-k | RUNG_addition-subtraction_K-rung-post-3 (6 - 4), RUNG_addition-subtraction_K-rung-pre-5 (7 + 3) | Arrowheads / hops | Hop arrowheads touch the start of the next arc (Tim's hop rule). post-3 hops also already land on 2, giving away the answer. | Gap between hops; in post-3 leave hops for the child to draw or stop at the start. | cosmetic |
| tests/k-mass-and-volume, k-length-and-height | K_MD_1-essential-post-1, -post-2, -pre-1, -pre-2 * (count tables and hoops) | Answer boxes too small | Count/Total boxes are about 1 cm, half the K 2.0 cm size. | 2.0 cm digit boxes. | cosmetic |
| tests/k-place-value-within-20, -50 | K_CC_2-essential-post-3, K_CC_2-priority-post-3 (17 to 20), K_CC_2-essential-pre-3, -priority-pre-3 (8 to 13), K_NBT_1-priority-post-4 (halfway 20 to 40), CPV-K-A1 | Answer boxes too small | Small rounded boxes under the ticks (about 1 cm, shorter than the printed labels). | 2.0 cm boxes below the line. | cosmetic |
| tests/k-mass-and-volume, k-length-and-height, k-place-value-*, k-position-and-direction | K_MD_1-essential-pre-3, K_MD_2-essential-pre-1, K_MD_2-*-pre-1/post-1 (heavier/lighter, heavy/light/large/small), K_OA_3-essential-pre-2 (Yes/No), K_G_3-* (forwards/backwards, above/below) | Text too small | Choice words are about a third of the sentence size inside large boxes. | Same text size as the prompt; lettered choices. | cosmetic |
| tests (several) | K_NBT_2-essential-post-5, K_NBT_2-priority-post-6, K_NBT_1-essential-post-7, K_NBT_1-priority-post-8 ("parts of 36"), K_G_3-standard-pre-1, RUNG_geometry_K-rung-pre-1 (turns), K_G_1-essential-post-4 (triangle/rectangle), GEO-K-A1, GEO-K-B1, MEA-K-A2 | Stacked choices | Choices wrap 2 + 1 or stack vertically; in K_G_1-essential-post-4 and GEO-K-A1 the stacked boxes touch. "Parts of 36" has no picture at all and a big empty area. | Lettered A, B, C in one row at the bottom (Tim's choice layout). | cosmetic |
| tests/k-place-value-within-20 | K_CC_1-priority-post-6 (A 7, B 9), K_CC_1-priority-pre-6 (A 8, B 9); STA-K-A3 (A 7, B 4) | Hard to count | Balls touch or overlap in pairs (same fault as the reported K_CC_1-standard-pre-6, in further copies). 8 vs 9 is hard to check. | Space the balls apart. | cosmetic |
| tests/k-place-value-within-100, -50 | K_NBT_1-essential-pre-5, K_NBT_1-priority-pre-6 (groups of ten), RUNG_counting-place-value_K-rung-post-2, -post-3, -post-7, -pre-2, -pre-3, CPV-K-A3, CPV-K-B3, MDO-K-B2, RUNG_geometry_K-rung-pre-6, K_G_1-essential-pre-1, -pre-2, -pre-3, K_MD_2-standard-post-3, -pre-3 | Drawn too small | Pictures are tiny in a wide card (stars, balls and counters about 3 to 4 mm; cube towers about 1.5 cm; labels about 6 pt). Counts are right but hard for K to count. | Scale the picture to fill the card width. | cosmetic |
| tests/k-addition-and-subtraction-within-10, -20 | K_OA_3-essential-pre-3 (new copy of reported priority-pre-3), K_NBT_2-essential-post-4, K_NBT_2-essential-pre-4 | Wrapping | Answer sentence wraps mid-sentence ("There / are [ ] altogether", "This is equal / to [ ]"). | Shorten, or break before the sentence. | cosmetic |
| tests/k-addition-and-subtraction-within-10, k-length-and-height, k-position-and-direction, k-shape | K_OA_1-*-post-5/-6, K_OA_2-essential-post-3, -post-4, K_MD_1-essential-post-3, -post-4, K_G_3-essential-post-3 to -6, K_G_1-essential-post-8, K_OA_3-standard-post-3, -post-4 | Looks unfinished | Very tall cut-outs where the picture sits in a large empty area (up to two thirds blank); "I end / on [ ]" wraps. | Fixed card height; center the picture. | cosmetic |
| tests/k-mass-and-volume | K_MD_2-essential-post-3 and copies ("How much heavier is the book?"); K_MD_2-*-post-2/-pre-2 ("The scale is level") | Details don't match | "3 cubes / 6 cubes" labels sit off center, touching the fulcrum triangle; the can and cubes stand on the beam above the pans, not in them. | Center the labels under each pan; put objects in the pans. | cosmetic |
| tests/k-position-and-direction | K_G_3-standard-post-1, RUNG_geometry_K-rung-post-1 (quarter-turn dial) | Details don't match | The red end arrow and grey start arrow don't share one pivot, and the blue arc's arrowhead pokes outside the circle. | One pivot; keep the arc inside the dial. | cosmetic |
| tests/k-shape | K_G_1-essential-post-8 (triangles in square), K_G_1-essential-pre-8, -priority-post-6, -standard-post-7 (squares in rectangle) | Details don't match | The dashed diagonal starts inside the top-left corner; dashed dividers stop short of the top and bottom edges. | Run dashes corner to corner and edge to edge. | cosmetic |
| tests/k-position-and-direction | K_G_3-essential-pre-3, -pre-4 and copies | Overlapping | The car and bus touch or overflow their cell borders. | Shrink to fit the cell. | cosmetic |
| tests/k-shape | K_G_1-essential-post-2 | Unclear picture | Shape D (triangular prism) is small and skewed, hard to read as a solid. | Redraw as the standard prism used elsewhere. | cosmetic |
| all K unit and rung keys | e.g. k-addition-and-subtraction-within-10 standard-pre-key Q1, Q4, Q5, Q7, Q8; k-shape standard-pre-key Q2, Q6 | Keys not matching Tim's rule; overlap | Answers are only a red "Answer: ..." note in the card's bottom-right corner; the answer boxes stay empty. The note overlaps the answer box border (Q1, Q4, Q5, Q7, Q8) or the picture (k-shape Q2 runs across the cylinder). Lettered choices are circled in red (position Q1) but word and A/B choices are not. k-shape Q6 note says "4 sticks" where the question says "sides". | Red digits in the same boxes; circle the chosen option for every choice item; keep the note clear of the picture. | cosmetic |

Hands in the assessments: K_OA_3-standard-post-3 ("Make the same again", Double 2: four finger hands). No other K cut-out shows hands.

## 2. Lessons (all 119 lessons checked by Reviewers A to H)

### Reviewer A

| File | Where | Fault | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/k-1-more/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the bigger number: 3 or" wraps, leaving "8." orphaned on its own line | Keep "3 or 8." together (nowrap) or shorten the line | cosmetic |
| lessons/k-1-more/index.html | slide 24 We Do problem 4 | 6 picture not matching words | "Write the missing number" but the track 3, 4, 5, 6 has no missing cell; 5 is circled and the blank is in "1 more than [ ] is 5" (answer 4) | Blank the 4 cell in the track (or reword to "Fill the box") | misleading |
| lessons/k-1-more/extra.html | page 2 problem 6 | 6 picture not matching words | "Write the missing number" but track 6-10 shows every number; blank is only in "1 more than [ ] is 9" | Blank the 8 cell or reword | misleading |
| lessons/k-1-more/sheet.html | page 2 I Do 1 and 2, page 4 You Do 1 | 4 wrapping | "1 more than 4 / is [ ]." sentence split across two lines with "is" orphaned in front of the box | Smaller font or let the box sit on the same line | cosmetic |
| lessons/k-1-more/extra.html | page 1 problems 3, 4; page 2 problems 5, 6 | 4 wrapping | Same split: "1 more than 5 / is [ ]."; problem 6 splits as "1 more / than [ ] is 9." | Same as above | cosmetic |
| lessons/k-1-more/sheet.html | page 4 You Do 2 | 4 stacked choice boxes | Choices 6, 8 / 9 wrap onto 2 lines | Shrink boxes to fit one row | cosmetic |
| lessons/k-1-more-1-less/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the greater number: 6" wraps, leaving "or 9." orphaned | Keep "6 or 9." together | cosmetic |
| lessons/k-1-more-1-less/sheet.html | page 1 Check problem B | 1 unclear count | "34. How many tens?" base-ten picture is tiny (rods about 10 px wide, touching each other, unit cubes about 5 px), tens are hard to count; slide version is fine | Draw the rods and cubes at slide scale with gaps between rods | misleading |
| lessons/k-1-more-1-less/sheet.html | page 1 Check | 4 layout | Check problems are ordered C, then A, B (C on top full-width) | Order A, B, C | cosmetic |
| lessons/k-1-more-1-less/sheet.html | page 4 You Do 5 | 5 answer box too small | The 1 less / 1 more answer boxes under the table are about 57 x 32 px on a 794 px page (about 1.5 x 0.85 cm) for 2-digit answers 37 and 39 | Make boxes at least 2 cm tall and wide | misleading |
| lessons/k-1-more-1-less/extra.html | page 1 problem 2 | 4 wrapping / 6 mismatch | "1 more than [ ] is 24." and "1 less than [ ] is 27." each wrap over 3 lines ("1 more / than [ ] is / 24."); heading "Fill in the missing numbers" but the 22-28 track has no missing cells | Shorter sentence or wider box column; blank the track cells or reword | cosmetic |
| lessons/k-1-more-and-1-less/index.html | slides 02-06 Warm-up problem 4 | 4 overlapping | Corner tag "Parts and wholes" is drawn over the question text "How many" (letters collide) | Give the tag its own line or add top padding to the question | cosmetic |
| lessons/k-1-more-and-1-less/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the bigger number: 12" wraps, leaving "or 17." orphaned | Keep "12 or 17." together | cosmetic |
| lessons/k-1-more-and-1-less/sheet.html | page 1 Check A, B, C | 4 stacked choice boxes | Choices 17/19, 9/11, 5/7 stack vertically; C also wraps "Circle 1 more than / 6." | Put the two choices side by side; keep "than 6." together | cosmetic |
| lessons/k-1-more-and-1-less/sheet.html | page 2 I Do 1 and 2 | 4 wrapping | "1 more than 13 / is [ ]." split over two lines with "is" orphaned | Smaller font or wider column | cosmetic |
| lessons/k-1-more-and-1-less/extra.html | page 2 problem 4 | 5 answer box too small | 1 less / 1 more boxes in the table are about 52 x 30 px on a 794 px page, too small for 2-digit answers 14 and 16 | Boxes at least 2 cm in both directions | misleading |
| lessons/k-20-30-40-and-50/index.html | slide 22 We Do problem 3 | 2 unfinished / 6 mismatch | "How many bean bags are in the hoop?" but the hoop is drawn empty, no bean bags at all | Draw 5 bean bags in the hoop (each labeled 10 or not) | misleading |
| lessons/k-20-30-40-and-50/extra.html | page 1 problem 1 | 2 unfinished / 6 mismatch | Same empty hoop, no bean bags; "bean / bags" also wraps | Draw 5 bean bags; keep "bean bags" on one line | misleading |
| lessons/k-20-30-40-and-50/index.html | slide 21 We Do problem 2 | 4 overlapping | Right-hand ten rods in the Base 10 column stick out past the column line into the Number column (rows 1-3) | Shrink rods or widen the column so they stay inside the cell | cosmetic |
| lessons/k-20-30-40-and-50/sheet.html | page 3 We Do 2 | 4 overlapping | Same table: right rods cross the Base 10 / Number border | As above | cosmetic |
| lessons/k-20-30-40-and-50/index.html | slide 23 We Do problem 4 | 4 choice text breaking sentence | Choices rendered as plain words: "Yes No" and "20 is greater less than 19." reads as one garbled sentence, no boxes | Render Yes/No and greater/less as choice boxes | misleading |
| lessons/k-20-30-40-and-50/index.html | slide 18 I Do problem 1 | 1 touching objects | Several of the 30 scattered counters overlap each other (pairs in the middle columns), hard to count one by one | Space the scattered counters so none touch | cosmetic |
| lessons/k-20-30-40-and-50/extra.html | page 1 problem 2 | 6 picture not matching words | "Complete the sentences" but there are no sentences, only "[ ] ones" and "[ ] tens" under two ten frames | Add the sentence frame ("20 is __ ones. 20 is __ tens.") or reword to "Fill in the boxes" | cosmetic |
| lessons/k-20-30-40-and-50/extra.html | page 2 problem 5 | 1 unclear count | Picture choices are about 60 px tall; option D's 10 loose straws are hairlines and option C's ten frames are tiny, hard to count | Enlarge the four choice pictures | cosmetic |
| lessons/k-add-and-subtract-within-5-written-vertically-column-form/index.html | slides 02-06 Warm-up problem 4 | 4 overlapping | Corner tag "Number order" is printed over "49," in "Count forwards: 47, 48, 49,"; the inline answer box then drops to its own line | Move the tag clear of the prompt; keep the box on the line | cosmetic |
| lessons/k-add-and-subtract-within-5-written-vertically-column-form/index.html | slides 02-06 Warm-up problem 2 | 4 wrapping | "Circle the bigger number: 4 or" wraps, leaving "7." orphaned | Keep "4 or 7." together | cosmetic |
| lessons/k-add-and-subtract-within-5-written-vertically-column-form/index.html | slides 11-16 Check problem B | 4 wrapping | Equation split across lines: "Take away 1. 4 / - 1 = [ ]" | Keep "4 - 1 = [ ]" on one line (nowrap) | cosmetic |
| lessons/k-add-and-subtract-within-5-written-vertically-column-form/sheet.html | page 2 I Do 1, 2, 3; page 3 We Do 1, 2; page 4 You Do 1 and Exit ticket | 5 answer box too small | Column-form answer boxes under the line are about 44-58 px on a 794 px page (1.2-1.5 cm), under the 2 cm K rule; the We Do 3 / You Do 2 boxes are the right size, so sizes are inconsistent | Use the larger 2 cm box everywhere | cosmetic |
| lessons/k-add-and-subtract-within-5-written-vertically-column-form/extra.html | page 1 problems 1, 2; page 2 problem 7 | 5 answer box too small | Same small column boxes (problem 7 about 38 px, about 1 cm) | 2 cm boxes | cosmetic |
| lessons/k-add-and-subtract-within-5-written-vertically-column-form/sheet.html | page 1 Check C | 4 stacked choice boxes | Choices +, -, = stacked vertically | One row | cosmetic |
| lessons/k-add-and-subtract-within-5-written-vertically-column-form/extra.html | page 2 problem 6 | 4 wrapping | "4 take away / 1 is [ ]" splits the sentence | Smaller font or wider area | cosmetic |
| lessons/k-add-by-counting-on-within-20/index.html | slides 02-06 Warm-up problem 2 | 4 overlapping | Corner tag "Take away" overlaps "How" in "5 counters. Cross out 2. How many are left?" | Move the tag clear of the prompt | cosmetic |
| lessons/k-add-by-counting-on-within-20/index.html | slide 18 I Do problem 1 | 6 picture not matching words | "First 5 cars. Then 3 more cars" but the picture is red and yellow counters in a ten frame, no cars (sheet page 2 I Do 1 same) | Draw 5 + 3 cars, or say "counters" | cosmetic |
| lessons/k-add-by-counting-on-within-20/sheet.html | page 1 Check A and B | 5 answer box too small | The answer box at the end of each number line is about 37 x 25 px on a 794 px page (about 1 cm) | Make it at least 2 cm, or add a separate answer box | misleading |
| lessons/k-add-by-counting-on-within-20/sheet.html | page 1 Warm-up 3; page 2 I Do 2; page 3 We Do 1 | 4 wrapping | "7 + [ ] / = 10" splits the equation; "I count on / from [ ]."; "Find 6 + / 4." leaves "4." orphaned | Keep equations on one line (nowrap) | cosmetic |
| lessons/k-add-by-counting-on-within-20/extra.html | page 1 problem 1 | 4 wrapping | "Find 7 / + 2." splits the sum across lines | nowrap the sum | cosmetic |
| lessons/k-add-by-counting-on-within-20/extra.html | page 1 problem 3 | 4 stacked choice boxes | Choices 8, 9 / 10 wrap onto 2 lines | One row | cosmetic |
| lessons/k-add-equal-groups/index.html | slide 23 We Do problem 4 (also group.html) | 7 wrong answer / 6 mismatch | Jack's statement "2 + 2 + 2 + 2 = 8" is true arithmetic, but the key says False (because the picture shows plates of 2, 3, 2, 2 = 9). A child who checks the sum correctly circles True and is marked wrong | Reword to "Jack says: there are 8 sweets" or "these are equal groups of 2" | wrong |
| lessons/k-add-equal-groups/sheet.html | page 1 Warm-up 4 | 5 missing answer box | "7 + 2 =" has no answer box, only a grid area | Add a 2 cm box after "=" | cosmetic |
| lessons/k-add-equal-groups/index.html | slides 11-16 Check problem A | 1 unclear count | Sweets on the three plates are about 10 px and their wrapper tips touch, so 3, 3, 2 runs together and is hard to count (sheet page 1 Check A same) | Larger sweets with gaps | cosmetic |
| lessons/k-add-equal-groups/sheet.html | page 1 Check | 4 layout | Check problems ordered B, then A, C | Order A, B, C | cosmetic |
| lessons/k-add-equal-groups/sheet.html | page 3 We Do 1 | 1 unclear count | "Each rod is 10 cubes" rods are tiny (about 8 px wide) and touch, hard to count 3 | Draw rods at slide size with gaps | cosmetic |
| lessons/k-add-equal-groups/extra.html | page 2 problem 7 | 1 touching objects | Drawn hands: the 5 fingers on each hand overlap each other (hands are being replaced anyway) | Replace hands (see Hands) | cosmetic |
| lessons/k-add-ones-using-number-bonds/index.html | slides 02-06 Warm-up problem 3 | 4 overlapping | Corner tag "Number bonds" is printed over "is 5." in "One part is 5." | Move the tag clear of the prompt | cosmetic |
| lessons/k-add-ones-using-number-bonds/index.html | slide 23 We Do problem 4 | 4 choices run together | Choices shown as one plain line "14 + 2 15 + 2 10 + 6 13 + 3", which reads as "2 15", "2 10"; no boxes to circle | Render each addition as its own choice box (as on extra page 1 problem 2) | misleading |
| lessons/k-add-ones-using-number-bonds/sheet.html | page 1 Check A | 5 missing answer box | "4 + 5 =" has only a grid, no answer box | Add a 2 cm box after "=" | cosmetic |
| lessons/k-add-ones-using-number-bonds/extra.html | page 1 problem 1 | 5 missing answer box | "12 + 7 =" and "17 + 2 =" have no answer boxes, only grid | Add a box after each "=" | cosmetic |
| lessons/k-add-ones-using-number-bonds/extra.html | page 1 problem 4 | 4 stacked choice boxes | Choices a) 9, b) 19 / c) 20 wrap onto 2 lines | One row | cosmetic |
| lessons/k-add-ones-using-number-bonds/sheet.html | page 1 Check | 4 layout | Check problems ordered B, then A, C | Order A, B, C | cosmetic |
| lessons/k-add-or-subtract-1-or-2/index.html | slides 02-06 Warm-up problems 2 and 4 | 4 overlapping | Corner tag "Count to 50" is printed over "39,"; tag "Number bonds" over "is 4." | Move tags clear of the prompts | cosmetic |
| lessons/k-add-or-subtract-1-or-2/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the biggest number: 6," wraps, leaving "9, 3." on its own line | Keep the number list together | cosmetic |
| lessons/k-add-or-subtract-1-or-2/index.html | slides 19, 20, 22, 23 number lines | 4 overlapping | The blue ring around the start number overlaps the neighbor labels ("3(4)5", "5(6)7"), and "9 10" run together as "910" on slide 22 | Smaller ring or wider label spacing | cosmetic |
| lessons/k-add-or-subtract-1-or-2/sheet.html | page 2 I Do 2; page 3 We Do 2; page 4 You Do 1 and 2 | 4 / 1 too small | 0-10 number lines are squeezed into half-width boxes (ticks about 24 px apart, labels "9 10" touching, ring overlapping neighbors); You Do 2 "Draw 2 jumps back" gives too little room to draw jumps | Use full-width number lines like page 3 problem 3 | misleading |
| lessons/k-add-or-subtract-1-or-2/extra.html | page 1 problem 1 | 4 / 1 too small | Same tiny half-width number line; the ring on 7 covers parts of 6 and 8 | Full-width number line | cosmetic |
| lessons/k-add-or-subtract-1-or-2/sheet.html | page 1 Check A | 4 stacked choice boxes | Choices 5 / 7 stacked | One row | cosmetic |
| lessons/k-addition-add-more/index.html | slides 02-06 Warm-up problems 3 and 4 | 4 overlapping / wrapping | Tag "Tens and ones" overlaps "ones."; problem 3 leaves "or 4." orphaned; the 27 base-ten picture is small (unit cubes about 6 px) | Move tag, keep "7 or 4." together, enlarge the rods and cubes | cosmetic |
| lessons/k-addition-add-more/sheet.html | page 2 We Do 1 and 2; page 3 You Do 1 and 2; page 4 You Do 3 | 4 wrapping | Number sentence "[ ] + [ ] = [ ]" breaks over 3 lines ("[ ] +" / "[ ]" / "= [ ]"), so the sentence no longer reads as one addition | Smaller boxes or full-width row so the sentence stays on one line | cosmetic |
| lessons/k-addition-add-more/extra.html | page 1 problem 2 | 4 wrapping / overlapping | Same 3-line split of "[ ] + [ ] = [ ]"; coin label "1 dh" fills the coin and touches its rim, coins touch each other | One-line sentence; smaller label, gaps between coins | cosmetic |
| lessons/k-addition-add-more/sheet.html | page 4 You Do 4 and Exit ticket 2; extra page 1 problem 3 | 4 / 1 too small | "Start on 3. Jump 4 more" style number lines are squeezed in half-width boxes (ticks about 28 px apart), little room to draw jumps | Full-width number line | cosmetic |
| lessons/k-addition-add-together/index.html | slides 02-06 Warm-up problems 1, 3, 4 | 4 overlapping / wrapping | Tag "Counting" overlaps "15,"; tag "Tens and ones" overlaps "ones."; problem 3 leaves "or 18." orphaned | Move tags clear; keep "12 or 18." together | cosmetic |
| lessons/k-addition-add-together/sheet.html | page 2 We Do 1, 2; page 3 You Do 1, 2 | 4 wrapping | "[ ] + [ ] = [ ]" breaks over 3 lines in half-width boxes | Keep the sentence on one line | cosmetic |
| lessons/k-addition-add-together/extra.html | page 1 problem 1 | 5 answer box too small / 2 layout | "Write it in the top circle": the top circle is about 45 px (1.2 cm) and the ten frame is tiny, sitting in a mostly empty box | Enlarge the part-whole model (top circle at least 2 cm) and ten frame | misleading |
| lessons/k-addition-add-together/extra.html | page 1 problem 2; page 2 problem 3 | 4 wrapping | Same 3-line split of "[ ] + [ ] = [ ]" | One line | cosmetic |
| lessons/k-count-objects/index.html | slides 02-06 Warm-up problem 4 | 1 unclear count / 4 overlapping | "2 tens and 3 ones": the 3 one-cubes are about 7 px and stacked flush, so they read as one small red stick, not 3 ones; tag "Place value" overlaps "the" | Draw the 3 ones larger and spaced; move tag | cosmetic |
| lessons/k-count-objects/sheet.html | page 1 Warm-up 4 | 1 unclear count | Same base-ten picture even smaller (ones about 4 px) | Enlarge | cosmetic |
| lessons/k-count-objects/sheet.html | page 3 We Do 3; page 4 Exit ticket | 1 unclear count | Crayons are about 8 x 30 px, much smaller than the slide version; countable but tiny for K | Enlarge crayons | cosmetic |
| lessons/k-count-objects/extra.html | page 1 problem 4 | 1 unclear / 4 stacked choice boxes | Star groups (6, 7, 8) use stars about 15 px; choices A, B / C stack on 2 lines | Larger stars; choices on one row | cosmetic |
| lessons/k-count-objects-from-a-larger-group/index.html | slide 22 We Do problem 3 (also group.html) | 6 picture not matching words / 4 choices | "Tiny circles 1 frog. Circle True or False" but no frog is drawn circled, and there is no claim to judge (key: "False. Circle a group of 5"); True/False shown as plain text "True False", not boxes | Draw one frog circled and add a claim ("Tiny says: I am done"); render True/False as boxes | misleading |
| lessons/k-count-objects-from-a-larger-group/extra.html | page 2 problem 5 | 7 key unclear / 6 mismatch | "Jo takes all the cubes. Circle True or False": there is no claim to test; taken literally the sentence is True, but the key is False ("Jo needs only 4"); picture does not show what Jo took | Phrase as a claim: "Jo says: I counted out 4. Jo took all 7." and show the taken cubes | wrong |
| lessons/k-count-objects-from-a-larger-group/sheet.html | page 1 Warm-up 1 | 5 missing answer box | "3 + 1 =" has no answer box, only grid | Add a 2 cm box | cosmetic |
| lessons/k-count-objects-from-a-larger-group/sheet.html | page 1 Check | 4 layout | Check problems ordered B, then A, C | Order A, B, C | cosmetic |
| lessons/k-count-on-from-any-number/index.html | slides 11-16 Check problem C | 2 unfinished / 6 mismatch | "Circle the number 7." but no numbers are shown to circle; the card is empty below the words (sheet page 1 Check C has choices 1, 7, 4) | Show the choices 1, 7, 4 on the slide | misleading |
| lessons/k-count-on-from-any-number/index.html | slide 24 We Do problem 4 | 4 choices as plain text | "True False" rendered as one plain line, no boxes | Render as two choice boxes | cosmetic |
| lessons/k-count-on-from-any-number/extra.html | page 2 problem 7 | 2 unfinished | "Start at 7. Count on 3. Where do you end?" has no number track, unlike every other "Where do you end?" problem | Add the 0-10 track with 7 ringed | cosmetic |
| lessons/k-count-on-from-any-number/extra.html | page 1 problem 2 | 4 wrapping | "The number after / 4 is [ ]." splits the sentence | Keep "after 4" together | cosmetic |
| lessons/k-count-on-from-any-number/sheet.html | page 1 Check | 4 layout | Check problems ordered B, then A, C | Order A, B, C | cosmetic |
| lessons/k-count-within-20/index.html | slides 02-06 Warm-up problems 1, 2 | 4 overlapping / wrapping | Tag "Count" collides with "ten" in "How many counters on the ten frame?"; problem 2 leaves "7." orphaned after "3 or" | Move tag; keep "3 or 7." together | cosmetic |
| lessons/k-count-within-20/index.html | slides 07-16 | audit note | First pass captured slides 01-16 and thought slides 17+ were missing. The lesson has only 16 slides (16 / 16), so nothing was missed. Reviewer H re-checked slides 07-16 by eye; see the Reviewer H row for this lesson | none | note |
| lessons/k-count-within-20/sheet.html | page 1 Check C | 4 stacked choice boxes | Choices 1, 10 / 0 wrap onto 2 lines | One row | cosmetic |
| lessons/k-days-of-the-week/index.html | slides 02-06 Warm-up problem 2 | 4 overlapping | Tag "Before and after" is printed over "school or" in the prompt | Move tag clear of the prompt | cosmetic |
| lessons/k-days-of-the-week/index.html | slides 18-22 I Do 1, 2, We Do 1, 2, 3 | 4 choices as plain text | Choices shown as plain run-on text ("Monday Tuesday Friday", "Sunday Friday Monday Saturday", "True False"), no boxes, unlike the worksheet | Render choices as boxes | cosmetic |
| lessons/k-days-of-the-week/sheet.html | page 3 We Do 2 | 4 stacked choice boxes | Choices Sunday, Friday, Monday / Saturday wrap onto 2 lines | One row or smaller boxes | cosmetic |
| lessons/k-days-of-the-week/extra.html | page 2 problem 4 | 4 stacked choice boxes | Choices wrap: Sunday, Friday, Tuesday / Saturday, Thursday | One row or 2 even rows | cosmetic |
| lessons/k-describe-position-above-and-below/index.html | slides 02-06 Warm-up problem 3 | 1 unclear count / 4 overlapping | "1 full ten and 2 ones" ten frames are tiny (cells about 12 px, counters about 9 px); tag "Place value" overlaps "Write" | Enlarge the ten frames; move tag | cosmetic |
| lessons/k-describe-position-above-and-below/sheet.html | page 1 Warm-up 2 and 4 | 5 missing answer box | "6 + 4 =" and "10 - 3 =" have no answer box, only grid | Add a 2 cm box after each "=" | cosmetic |
| lessons/k-describe-position-above-and-below/index.html | slides 18-22 I Do / We Do | 4 choices as plain text | Choices shown as plain text "above below", "below behind", no boxes (sheet has boxes) | Render as choice boxes | cosmetic |
| lessons/k-describe-position-above-and-below/extra.html | page 2 problem 8 | 2 too little room | "Draw a square below the triangle": the drawing box is about 130 x 115 px and the triangle takes the top half, leaving about 60 px to draw in | Taller drawing box like problem 1 | cosmetic |

## Hands

- lessons/k-add-equal-groups/extra.html | page 2 problem 7 "Each hand has 5 fingers. How many fingers altogether?" | 4 drawn hands with 5 fingers each (fingers overlap)
- lessons/k-add-equal-groups/index.html | Extra Practice slide problem 7 (section 23, not screenshotted) | same 4 drawn hands
- lessons/k-add-equal-groups/group.html | problem 2 "Each hand has 5 fingers" (appears twice in the file) | same drawn hands
- All cards.html pages in these lessons use a hand emoji in the header ("No writing access cards"); not a drawn picture, listed only for completeness
- No other drawn hands found in the 17 lessons (other "finger"/"hand" hits are teacher-note text only)

## Lessons checked

| Lesson | Faults |
|---|---|
| k-1-more | 6 |
| k-1-more-1-less | 5 |
| k-1-more-and-1-less | 5 |
| k-20-30-40-and-50 | 8 |
| k-add-and-subtract-within-5-written-vertically-column-form | 7 |
| k-add-by-counting-on-within-20 | 6 |
| k-add-equal-groups | 6 |
| k-add-ones-using-number-bonds | 6 |
| k-add-or-subtract-1-or-2 | 6 |
| k-addition-add-more | 4 |
| k-addition-add-together | 4 |
| k-count-objects | 4 |
| k-count-objects-from-a-larger-group | 4 |
| k-count-on-from-any-number | 5 |
| k-count-within-20 | 2 (+1 by Reviewer H; the lesson has only 16 slides, all checked) |
| k-days-of-the-week | 4 |
| k-describe-position-above-and-below | 4 |

### Reviewer B

| File | Where | Fault | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/k-describe-position-forwards-and-backwards/index.html | slides 02-06 Warm-up problem 3 | 4 overlapping | "Place value" topic tag sits on top of the word "Write" in "1 full ten and 3 ones. Write the number." | Reserve right padding for the tag or wrap the question before it | cosmetic |
| lessons/k-describe-position-left-and-right/index.html | slides 02-06 Warm-up problem 3 | 4 overlapping | "Place value" topic tag overlaps the word "Write" in "1 full ten and 5 ones. Write the number." | Reserve right padding for the tag or wrap the question before it | cosmetic |
| lessons/k-describe-turns/index.html | slides 02-06 Warm-up problem 3 | 4 overlapping | "Place value" topic tag overlaps the word "Write" in "1 full ten and 4 ones. Write the number." | Reserve right padding for the tag or wrap the question before it | cosmetic |
| lessons/k-describe-turns/sheet.html | page 4 You Do problem 4 | 4 clipped/wrapping | Turn dial is drawn very small (about 70 px across vs about 170 px in problem 3), arrows and arc are hard to read; choice "c) three-quarter turn" breaks across two lines at the hyphen and the three choices are stacked | Draw the dial at the size used in problem 3; put choices in a row with smaller font so "three-quarter turn" stays on one line | misleading |
| lessons/k-describe-turns/sheet.html | page 3 We Do problem 1 | 4 stacked choices | "quarter turn" and "three-quarter turn" choice boxes stack on two lines | Shrink choice font or widen so they sit in one row | cosmetic |
| lessons/k-describe-turns/sheet.html | page 4 Exit ticket problem 1 | 4 stacked choices | a/b/c choices wrap to two lines | Fit in one row | cosmetic |
| lessons/k-describe-turns/extra.html | page 1 problems 1 and 3 | 4 stacked choices | a/b/c choice boxes stacked vertically in a narrow column | Smaller choice font or two-column layout | cosmetic |
| lessons/k-doubles/index.html | slides 02-06 Warm-up problem 4 | 4 overlapping | "Count to 100" topic tag overlaps "79." at the end of "Write the number after 79." | Reserve right padding for the tag | cosmetic |
| lessons/k-doubles/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the smaller number: 9, 6." wraps leaving "6." orphaned on its own line | Keep "9, 6." together (nowrap) or show 9 and 6 as boxes as on the sheet | cosmetic |
| lessons/k-doubles/sheet.html | page 4 You Do problem 2; page 3 We Do problem 2 | 1 touching | Domino pips next to the middle bar touch or nearly touch the divider (4-4 domino has pips on both sides of the bar almost merging into a cluster of 4) | Inset pips from the divider by at least one pip radius | cosmetic |
| lessons/k-doubles/sheet.html | page 2 I Do 1-2, page 3 We Do 1 | 4 wrapping | Sentences break into fragments: "Double 5" / "is [ ]." / "5 + 5" / "= [ ]" each on its own line, "is" orphaned | Smaller font or wider box so "Double 5 is [ ]." stays on one line | cosmetic |
| lessons/k-doubles/extra.html | page 1 problems 2-4 | 4 wrapping | Same fragmenting: "Double 3" / "is [ ].", "Double [ ]" / "is 10." | Keep each sentence on one line | cosmetic |
| lessons/k-estimate-on-a-number-line-to-20/index.html | slide 19 I Do problem 2 (also sheet.html page 2 I Do 2) | 6 picture vs words | "Use the top line. Estimate 13 and 19." but the top line is 0 to 10 with arrows at 3 and 9 (labels 0, 3, 5, 9, 10); the 10 to 20 line below has no arrows or ticks, so nothing shows 13 or 19 | Label the top line 10, 13, 15, 19, 20 (or put the arrows on the 10-20 line), or reword to "3 is like 13, 9 is like 19. Now mark 13 and 19 on the bottom line." | misleading |
| lessons/k-estimate-on-a-number-line-to-20/sheet.html | page 2 I Do problem 2 | 4 too small | The two number lines are drawn at about 40% width with tiny labels; "9" and "10" nearly collide | Draw at full panel width like problems 1 and 3 | cosmetic |
| lessons/k-estimate-on-a-number-line-to-20/index.html | slide 18 I Do problem 1 (also extra.html page 2 problem 6) | 4 clipped | Answer box under the halfway tick has its bottom edge cut off by the picture boundary (open-bottom box) | Increase the SVG height or move the box up so all 4 sides show | cosmetic |
| lessons/k-estimate-on-a-number-line-to-20/index.html | slide 22 We Do problem 2 | 5 answer boxes | "Write 2 numbers" shows "____ and [ ]": one answer is a line and the other a box (sheet has 2 boxes) | Use 2 matching boxes | cosmetic |
| lessons/k-estimate-on-a-number-line-to-20/sheet.html | page 1 Check A and B | 5 box too small | The only answer boxes are the small label boxes on the 0-10 lines (about 30 x 22 px on a 794 px page, under 1 cm) | Add a 2 cm answer box below each line (as in Warm-up) or enlarge the line box | misleading |
| lessons/k-estimate-on-a-number-line-to-50/sheet.html | page 1 Check A and B | 5 box too small | Answer boxes on the number lines are tiny: Check A box about 28 x 20 px, Check B about 16 x 20 px (under 0.5 cm wide), far below the 2 cm rule; the 41-46 and 0-10 lines are drawn very small | Draw the lines wider and add a 2 cm answer box under each | misleading |
| lessons/k-estimate-on-a-number-line-to-50/index.html | slides 11-16 Check B | 5 box too small | Halfway box on the 0-10 line is a narrow sliver (narrower than one digit) | Widen the box to at least digit width | cosmetic |
| lessons/k-estimate-on-a-number-line-to-50/sheet.html | page 1 Warm-up problem 4 | 4 wrapping | "1 more than 19" / "is [ ]" breaks with "is" orphaned on its own line | Keep "1 more than 19 is [ ]" on one line (smaller font) | cosmetic |
| lessons/k-fact-families-addition-facts/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the bigger number: 17, 12." wraps leaving "12." orphaned on its own line | Keep "17, 12." together or show 17 and 12 as boxes as on the sheet | cosmetic |
| lessons/k-fact-families-addition-facts/index.html | slide 19 I Do problem 2 | 5 answer box | Answer shown as a blank line "____ = 5 + 3" while every other slide and the sheet use a box | Use a box | cosmetic |
| lessons/k-fact-families-addition-facts/sheet.html | page 1 Check C | 4 stacked choices | "True" and "False" choice boxes stacked vertically | Put them in one row | cosmetic |
| lessons/k-fact-families-addition-facts/sheet.html | page 1 Check B | 4 wrapping | "3 + 1 =" splits so "=" and the box sit on a new line under "3 + 1" | Keep the equation on one line (smaller font) | cosmetic |
| lessons/k-make-equal-groups-grouping/index.html | slides 02-06 Warm-up problems 3 and 4 | 4 overlapping/wrapping | Problem 3 "14, 11." wraps leaving "11." orphaned; problem 4 "Count to 100" tag overlaps "88," and the "89, [ ]" wraps to a second line | Pad for the tag; keep number lists on one line | cosmetic |
| lessons/k-make-equal-groups-grouping/sheet.html | page 1 Check B (also slides 11-16 Check B) | 1 unclear count | Apples in the 3 groups are drawn about 12 px across inside thin ovals, too small for a K child to count reliably | Draw apples at about 3x size (2 rows if needed) | misleading |
| lessons/k-make-equal-groups-grouping/sheet.html | page 1 Check A | 4 wrapping | "Count in 2s. 2, 4, / 6," breaks so "6," sits alone on line 2 | Smaller font or keep the sequence on one line | cosmetic |
| lessons/k-make-equal-groups-grouping/extra.html | page 1 problem 1 | 1 touching | The 3 group ovals are stacked with their outlines touching, so the groups merge into one block | Add a gap between the ovals or lay them side by side | cosmetic |
| lessons/k-make-equal-groups-sharing/index.html | slides 02-06 Warm-up problems 3 and 4 | 4 overlapping/wrapping | Problem 3 "15, 18." wraps leaving "18." orphaned; problem 4 "Count to 100" tag overlaps "68," | Pad for the tag; keep number lists on one line | cosmetic |
| lessons/k-make-equal-groups-sharing/index.html | slide 21 We Do problem 3 (also sheet.html page 3 We Do 3) | 4 orphan word | "How many does each child get?" wraps leaving "get?" alone on line 2 | Shorten or let the line run full width | cosmetic |
| lessons/k-make-equal-groups-sharing/extra.html | page 2 problem 5 | 2/6 picture incomplete | "Share 20 balls into 5 boxes" shows the 20 balls but no boxes to share into (every other sharing item draws the plates/groups) | Draw 5 empty boxes with an arrow, as in problem 7 | misleading |
| lessons/k-make-equal-groups-sharing/extra.html | page 1 problem 4 | 6 picture vs words | "Share 8 counters into 4 groups" shows 4 empty plates but not the 8 counters; c) choice wraps onto a second row | Draw the 8 counters and an arrow as in problems 1 and 3; put a/b/c in one row | cosmetic |
| lessons/k-make-equal-groups-sharing/sheet.html | page 3 We Do 1, page 4 You Do 1 and Exit ticket; extra.html problems 1, 2, 3, 5, 6 | 4 wrapping | Answer sentences break badly in half-width panels: "[ ] in each" / "group", "[ ] on each" / "plate", "is [ ] in" / "each group.", "Equal is [ ]" / "in each group." | Reduce sentence font or put the box after the full sentence | cosmetic |
| lessons/k-measure-capacity/index.html | slides 02-06 Warm-up problem 2 (also sheet.html page 1 Warm-up 2) | 4 overlapping / 1 unclear | "Measure mass" tag overlaps "many" in "How many cubes?"; the balance is drawn tiny (about 90 px) so the 3 cubes are hard to count, and the apple and cubes sit on the beam above the pans instead of in them | Pad for the tag; draw the balance 2x larger with items resting in the pans | cosmetic |
| lessons/k-measure-capacity/index.html | slide 19 I Do problem 2 (also sheet.html page 2 I Do 2, extra.html page 1 problem 2) | 4 wrapping | Row of cups that equals the bucket wraps so 1 (or 2) cups sit alone on a second line under the first cup, making "= 6 / = 7 cups" read as two groups | Shrink cups to fit one row or arrange as 2 even rows | cosmetic |
| lessons/k-measure-capacity/sheet.html | page 3 You Do problem 1; extra.html page 2 problem 4 A | 6 unclear picture | The container is a plain blue rectangle (a tub) that the words never name; in extra problem 4 the 9-cup tub is drawn about the same size as the 4-cup jug | Name the container ("Count the full cups that fill the tub.") and draw the tub visibly bigger than the jug | cosmetic |
| lessons/k-measure-capacity/cards.html | page 2 "cup" card | 2 unfinished | The "bucket" card has a bucket picture but the "cup" card has no picture | Add a cup icon to match | cosmetic |
| lessons/k-measure-length-in-centimetres/index.html | slide 18 I Do 1 (also sheet.html page 2 I Do 1, page 4 Exit ticket) | 4 clipped | The last ruler label "15" runs into the ruler's right border so the "5" is cut by the edge; "10 11 12 13 14 15" labels are crammed with no gaps | Extend the ruler body past the last tick or shrink 2-digit labels | cosmetic |
| lessons/k-measure-length-in-centimetres/index.html | slides 21, 23 We Do (also sheet.html page 3 We Do 2, extra.html problems 4, 6, 8) | 4 clipped | Last ruler label "11" (or "12") touches/overlaps the ruler's right edge | Pad the ruler past the last tick | cosmetic |
| lessons/k-measure-length-in-centimetres/extra.html | page 2 problem 7 | 1 unclear | The two tower-and-ruler pictures are drawn about 15 x 85 px; ruler numbers 0-10 are unreadable at print size, so 9 cm and 5 cm cannot be read off the picture | Draw the towers at least 3x larger, or drop the rulers and label the towers "Mo 9 cm" and "Ron 5 cm" | misleading |
| lessons/k-measure-length-in-centimetres/sheet.html | page 1 Check C | 4 stacked choices | "8" and "9" choice boxes stacked vertically | Put them in one row | cosmetic |
| lessons/k-measure-length-in-centimetres/sheet.html | page 3 We Do 1, page 3 We Do 2; extra.html problems 1, 4, 5 | 4 wrapping | Answer sentences fragment: "The crayon" / "is [ ] cm" / "long.", "It is" / "about [ ] cm" / "long.", "about [ ]" / "cm"; A (green)/B (red) choices stacked | Smaller sentence font in half-width panels; choices in one row | cosmetic |
| lessons/k-measure-length-using-objects/extra.html | page 2 problem 6 | 1 unclear / too small | Car-with-3-paper-clips and crayon-with-3-cubes pictures are drawn about 50 px wide with 6 px labels "car"/"crayon"; the clips and cubes are hard to count and the point (same count, different units) is hard to see | Draw both rows at full panel width with readable labels | misleading |
| lessons/k-measure-length-using-objects/sheet.html | page 2 I Do 1-2, page 3 We Do 1, page 4 You Do 1-2; extra.html problems 2, 3 | 4 wrapping | Answer sentences split into "It is [ ]" / "cubes long." (or "paper clips long.") on separate lines in half-width panels | Smaller font so "It is [ ] cubes long." fits on one line | cosmetic |
| lessons/k-measure-mass/index.html | slides 02-06 Warm-up problem 3 (also sheet.html page 1 Warm-up 3 and Check A/B) | 4 overlapping / too small | "Heavier and lighter" tag overlaps "melon or" in the question; the balance pictures are tiny (about 90 px) so the melon and clip are hard to identify | Pad for the tag; draw the balances 2x larger | cosmetic |
| lessons/k-measure-mass/index.html | slide 22 We Do problem 3 (also sheet.html page 3 We Do 3, page 4 You Do 2) | 3 details don't match | Scale is drawn level with the car (or pencil) on one side and the other pan empty, which a balance cannot do; the pencil on sheet page 4 floats above the beam, not touching anything | Draw the scale tipped down on the object side (it levels once the cubes are drawn) and rest the pencil on the pan | misleading |
| lessons/k-measure-mass/extra.html | page 1 problem 4 | 1 too small | The two balances (apple vs 3 cubes, can vs 4 cubes) are about 120 px wide; the can and cube counts are hard to read | Draw each balance at half-panel width | cosmetic |
| lessons/k-measure-mass/cards.html | page 2 melon, clip, book cards | 2 unfinished | Only the "pencil" card has a picture; melon, clip and book cards are text only | Add matching icons to all 4 cards | cosmetic |
| lessons/k-measure-mass/sheet.html | page 2 I Do 1 (also slide 18) | 3 details don't match | Objects and cubes sit on top of the beam line rather than in the pans (pans hang empty below) | Seat objects in the pans | cosmetic |
| lessons/k-missing-number-problems/index.html | slides 11-16 Check A and B (also sheet.html page 1 Check A, B) | 1 touching | Counters in each row touch edge to edge (6 red; 4 red + 2 yellow), making them harder to count one by one | Add a small gap between counters | cosmetic |
| lessons/k-missing-number-problems/index.html | slide 16 Check answers C | 4 overlapping | Question text "3, 7 or 4." wraps to 4 lines at large size and the green answer "7" is jammed directly under "or 4." almost touching | Smaller question font so the answer sits in the reserved space | cosmetic |
| lessons/k-missing-number-problems/index.html | slide 21 We Do 2 (also sheet.html page 3 We Do 2, extra.html page 1 problem 1, sheet page 3 You Do 1) | 1 touching | The 5 counters inside the part circle are packed so they touch/overlap (and the 3 red counters in You Do 1 touch), hard to count at sheet size | Draw smaller counters with gaps, or show the numeral | cosmetic |
| lessons/k-missing-number-problems/sheet.html | page 1 Check C | 4 stacked choices | Choices 3, 7 / 4 wrap to two lines | Put them in one row | cosmetic |
| lessons/k-missing-number-problems/extra.html | page 1 problem 2 | 4 clipped | Thought-bubble text "I add 3 to my number." runs over the bubble outline on the left and right | Widen the bubble or shrink the text | cosmetic |
| lessons/k-months-of-the-year/index.html | slide 21 We Do problem 2 | 2 unfinished | "Circle the month before July." has no picture at all (every other month item shows the month cards with a "?" slot); only plain text "June August" | Add the month strip "[?] [July] [August]" and boxed choices as on the sheet | misleading |
| lessons/k-months-of-the-year/index.html | slides 15-16 Check answers B | 7 answer label | Answer shows "a) Thursday" but the slide question shows no a)/b) choices, so "a)" refers to nothing | Show the answer as "Thursday" or show the a)/b) choices on the slide | cosmetic |
| lessons/k-months-of-the-year/sheet.html | page 1 Warm-up problem 1 | 5 missing box | "3 + 2 =" has a grid workspace but no answer box | Add a 2 cm box after "=" | misleading |
| lessons/k-months-of-the-year/sheet.html | page 1 Check C | 5 box too small | "Count." number track 10, 11, [ ] is tiny: the answer cell is about 38 x 36 px on a 794 px page (under 1.5 cm) and the item has a large empty area above | Draw the track at full panel width, cells at least 2 cm | misleading |
| lessons/k-months-of-the-year/sheet.html | page 1 Check B; page 3 You Do 1; page 3 We Do 1; extra.html problem 2 | 4 stacked choices | Choices stack vertically ("a) / Thursday" even splits label from word; January/December, February/April, September/November) | Put choices in one row; keep "a) Thursday" on one line | cosmetic |
| lessons/k-near-doubles/index.html | slides 02-06 Warm-up problems 3 and 4 | 4 overlapping/wrapping | Problem 3 "Count to 100" tag overlaps "88,"; problem 4 "Circle the bigger number: 15, 51." wraps leaving "51." orphaned | Pad for the tag; keep numbers on one line or show them as boxes | cosmetic |
| lessons/k-near-doubles/index.html | slide 23 We Do problem 4 | 4 choices run together | Choices render as plain text "3 + 3 3 + 4 3 + 8" with no boxes or gaps, so it reads as one long string and the 3 sums cannot be told apart | Put each choice in its own box with spacing (as on the sheet) | misleading |
| lessons/k-near-doubles/index.html | slides 18-22 I Do/We Do (also sheet.html pages 2-4, extra.html problems 2, 4-7) | 1 touching | In the yellow row the counters touch each other and the dashed "1 more" ring overlaps the neighbouring counter; on sheet page 4 You Do 2 (8 + 9) and extra problem 5 (9 + 10) the small counters touch edge to edge, hard to count | Add gaps between counters and room for the ring | cosmetic |
| lessons/k-near-doubles/extra.html | page 2 problem 5 | 4 wrapping | "9 + 10" / "=" / box breaks onto three lines | Keep "9 + 10 = [ ]" on one line | cosmetic |

## Hands
- lessons/k-near-doubles/extra.html page 1 problem 1 ("Complete the sentences." 2 + 2, 3 + 2): two drawn hands, left showing 3 fingers, right showing 2 fingers (no thumbs).
- All cards.html pages checked (every lesson): the header uses a hand emoji before "No writing access cards" (not a drawn picture; listed for completeness).
- No other drawn hands in my 16 lessons (slides, sheets, extras, cards).

## Lessons checked
- k-describe-position-forwards-and-backwards: 1
- k-describe-position-left-and-right: 1
- k-describe-turns: 5
- k-doubles: 5
- k-estimate-on-a-number-line-to-20: 5
- k-estimate-on-a-number-line-to-50: 3
- k-fact-families-addition-facts: 4
- k-make-equal-groups-grouping: 4
- k-make-equal-groups-sharing: 5
- k-measure-capacity: 4
- k-measure-length-in-centimetres: 5
- k-measure-length-using-objects: 2
- k-measure-mass: 5
- k-missing-number-problems: 5
- k-months-of-the-year: 5
- k-near-doubles: 4

### Reviewer C

| file | location | fault | what is wrong | fix | severity |
|---|---|---|---|---|---|
| lessons/k-1-less/index.html | slide 24 We Do problem 4 | 4 clipped/overlap (choices) | "True False" shows as plain run-on text under the track, not as two circleable choice boxes like the worksheet | Render True and False as separate choice boxes | cosmetic |
| lessons/k-1-less/sheet.html | page 3 We Do problem 2 | 4 wrapping | "Count the cubes. Write 1 less." wraps leaving orphaned word "less." on line 2 | Shorten or allow the title to fit on one line (smaller font or wider box) | cosmetic |
| lessons/k-1-less/sheet.html | page 4 You Do problem 2 | 4 stacked choice boxes | Choices 11, 9, 8 wrap onto 2 lines (8 alone below) | Fit 3 choices on one row | cosmetic |
| lessons/k-1-less/extra.html | page 2 problem 6 | 4 wrapping | Sentence "[ ] is 1 less than 3." splits with "than 3." on its own line far below the box | Keep sentence on one line or put box at end ("1 less than 3 is [ ]") | cosmetic |
| lessons/k-1-less/extra.html | page 2 problem 5 | 5 answer box too small | Blank "1 less" table cells are about 45 px tall on a 794 px page (under 2 cm) | Make table rows at least 2 cm tall | cosmetic |
| lessons/k-number-bonds-to-10/index.html | slides 02-10 Warm-up problem 2 | 4 wrapping | "Circle the greater number: 12 or 17." wraps with "or 17." orphaned on line 2, and 12/17 are inline text, not choice boxes to circle (sheet has boxes) | Show 12 and 17 as two choice boxes under the prompt | cosmetic |
| lessons/k-number-bonds-to-10/index.html | slide 22 We Do problem 3 | 4 wrapping | "Yes No" shown as plain run-on text, not two choice boxes | Render Yes and No as separate choice boxes | cosmetic |
| lessons/k-number-bonds-within-10/index.html | slides 02-10 Warm-up problem 4 | 4 wrapping | "Circle the greater number: 4, 7." wraps with "7." orphaned on line 2; 4 and 7 are inline text, nothing to circle (sheet has choice boxes) | Show 4 and 7 as choice boxes under the prompt | cosmetic |
| lessons/k-number-bonds-within-10/index.html + sheet.html | slide 19 I Do problem 2; sheet page 2 problem 2 | 6 picture vs words | Key is 8 + 0 = 8, but the picture is a ten frame with 8 red and 2 empty cells, all one color; the 2 empty cells invite 8 + 2 = 10 and there is no visible second part | Show 8 counters with no frame (or 8 red in a row) so the 0 part is clear, or change key to a two-color bond | misleading |
| lessons/k-number-bonds-within-10/extra.html | page 2 problem 7 | 4 wrapping | "Circle yes or no." wraps leaving "no." orphaned on line 2 | Shorten prompt so it fits on one line | cosmetic |
| lessons/k-order-numbers-to-20/index.html | slides 11-16 Check problem A | 4 wrapping | "Circle the greater number: 14 or 16." is set in huge type that wraps onto 4 lines ("16." orphaned), with no 14/16 choice boxes to circle; answer 16 crowds against the "16." line | Use normal prompt size and add 14 and 16 choice boxes as on the sheet | cosmetic |
| lessons/k-order-numbers-to-20/index.html | slide 16 Check answers problem C | 4 overlap | Answer text "the 2nd tower (2 cubes)" is drawn on top of the cube towers, unreadable | Place answer below the towers or shorten to "the 2nd tower" in free space | cosmetic |
| lessons/k-order-numbers-to-20/index.html | slide 23 We Do problem 4 | 4 wrapping | "True False" shown as plain run-on text, not two choice boxes | Render True and False as separate choice boxes | cosmetic |
| lessons/k-order-numbers-to-20/sheet.html | page 1 Warm-up problem 3 | 4 wrapping | "5 birds. 1 more bird comes. How many now?" wraps leaving "now?" orphaned | Shorten or widen so the question stays together | cosmetic |
| lessons/k-order-numbers-to-20/sheet.html + extra.html | sheet page 2 I Do problem 1; extra page 2 problem 5 | 1 unclear count | Ten frames drawn very small (cells about 14 px, counters about 9 px) for counting 19, 8, 11, 9 and 17 in Kindergarten | Enlarge ten frames (about double) or stack them vertically | cosmetic |
| lessons/k-order-numbers-to-20/extra.html | page 2 problem 5 | 4 wrapping | "I drew [ ] counters." splits with "counters." on its own line | Keep sentence on one line | cosmetic |
| lessons/k-represent-objects/sheet.html | page 4 Exit ticket problem 1 | 6 picture vs words | "There are 7 cars. Draw 7 counters." but no cars are drawn, only an empty ten frame (the slide version shows 7 cars) | Draw the 7 cars above the ten frame | misleading |
| lessons/k-represent-objects/extra.html | page 2 problem 4 | 4 wrapping | "Circle Yes or No." wraps leaving "or No." orphaned on line 2 | Shorten the prompt to fit one line | cosmetic |
| lessons/k-sort-2d-shapes/index.html | slides 02-10 Warm-up problems 3 and 4 | 4 overlap | Topic labels "Number" and "Counting" print over the end of the prompt ("29:Number", "48,Counting"), and the inline answer box wraps alone onto line 2 | Shorten prompts (drop the duplicate "28, 29, [ ]" since the track shows it) or move the topic tag | cosmetic |
| lessons/k-sort-2d-shapes/sheet.html | page 1 Warm-up problem 1 | 5 answer box missing | "5 - 1 =" has no answer box, only a faint grid below | Add a 2 cm answer box after "=" | cosmetic |
| lessons/k-sort-2d-shapes/index.html + sheet.html | slides 18 and 23; sheet page 2 I Do 1; sheet page 4 You Do 2 | 3 colors named not drawn | Groups are labeled/keyed "red" and "blue" but the shapes are pale salmon-pink and pale blue; children may call them pink | Use clearly saturated red and blue fills when the rule is by color | misleading |
| lessons/k-sort-2d-shapes/index.html + sheet.html | slides 20 and 22; sheet page 3 We Do 1 and 3 | 4 overlap | Turned squares and the bottom triangle touch or cross the sorting-bowl outline | Shrink or move shapes so each sits fully inside its bowl | cosmetic |
| lessons/k-sort-2d-shapes/index.html | slides 20 and 23 We Do 1 and 4 | 4 wrapping | "by color by shape" shown as plain run-on text, not two choice boxes (sheet has boxes) | Render as two choice boxes | cosmetic |
| lessons/k-sort-2d-shapes/sheet.html | page 4 You Do problems 1 and 2 | 4 stacked choice boxes | Choice boxes "triangles/circles" and "by color/by shape" stack on 2 lines | Fit both choices on one row | cosmetic |
| lessons/k-sort-2d-shapes/extra.html | page 2 problem 6 | 7 key not unique | Group of 3 squares with labels "squares" and "rectangles"; every square is also a rectangle, so both labels are true but key says only "squares" | Replace "rectangles" with a clearly false label (e.g. "triangles") or accept both | misleading |
| lessons/k-sort-2d-shapes/extra.html | page 1 problems 1-4 | 4 overlap / too small | Problem 1 circles touch each other and the bowl edge; problems 2-4 shapes, letters and bowl labels are tiny (label text about 8 px) | Enlarge shapes and labels; space circles apart | cosmetic |
| lessons/k-sort-3-d-shapes/index.html | slide 18 I Do problem 1 | 2 unfinished / 6 picture vs words | "Sort the objects. Write the letters in the hoops." but no hoops are drawn on the slide, only objects A-D (sheet page 2 has the two labeled hoops) | Add the "only flat faces" and "curved surface" hoops to the slide | misleading |
| lessons/k-sort-3-d-shapes/index.html | slides 02-10 Warm-up problem 4; slides 11-16 Check A-C | 4 wrapping | "Circle the greater number: 15, 51." wraps with "51." orphaned and no choice boxes; Check prompts wrap "A or / B." | Put the choices in boxes or shorten prompts | cosmetic |
| lessons/k-sort-3-d-shapes/index.html | slides 20, 21, 22 We Do 2-4 | 4 wrapping | Choices "A B C", "a) by color b) by name c) by size", "True False" are plain run-on text, not choice boxes | Render as separate choice boxes | cosmetic |
| lessons/k-sort-3-d-shapes/sheet.html | page 1 Warm-up problem 2 | 5 answer box missing | "5 + 5 =" has no answer box, only a faint grid | Add a 2 cm answer box | cosmetic |
| lessons/k-sort-3-d-shapes/sheet.html + extra.html | sheet page 3 We Do 2; extra page 1 problems 1, 2, 4; extra page 2 problem 6 | 4 stacked choice boxes | Choice boxes wrap onto 2-3 lines (A B / C; a) / b) / c)) | Fit choices on one row (smaller boxes) | cosmetic |
| lessons/k-sort-3-d-shapes/extra.html | page 1 problem 3; page 2 problem 6 | 4 overlap | In the "spheres" group the two spheres touch and the cube overlaps them; in problem 6 the cube, cuboid and pyramid crowd together inside the small circle | Space the objects apart inside larger groups | cosmetic |
| lessons/k-sort-3d-shapes/index.html + sheet.html | slide 19 I Do 2; sheet page 3 problem 2 | 3 labels not matching | Hoops are labeled "flat faces" and "curved surface"; the cylinder (D) has flat faces as well as a curved surface, so it fits both hoops (the 3-D twin lesson uses "only flat faces") | Relabel the first hoop "only flat faces" | misleading |
| lessons/k-sort-3d-shapes/index.html | slides 02-10 Warm-up 3; slides 11-16 Check A-B | 4 wrapping | "Circle the bigger number: 7 or 9." wraps leaving "9." orphaned and has no choice boxes; Check prompts wrap "A, B / or C." and "A or / B." | Add 7/9 choice boxes; shorten prompts | cosmetic |
| lessons/k-sort-3d-shapes/index.html | slide 22 We Do 3 | 4 wrapping | "by name by color" shown as plain run-on text, not choice boxes | Render as two choice boxes | cosmetic |
| lessons/k-sort-3d-shapes/sheet.html | page 1 Warm-up problem 1 | 5 answer box missing | "4 + 1 =" has no answer box, only a faint grid | Add a 2 cm answer box | cosmetic |
| lessons/k-sort-3d-shapes/extra.html | page 1 problem 1; page 2 problem 6 | 4 stacked choice boxes | "by name / by color" and "curved or flat / by color" stack on 2 lines | Fit both choices on one row | cosmetic |
| lessons/k-sort-3d-shapes/index.html + extra.html | slide 23 We Do 4; extra page 1 problem 2 | 4 overlap | In the cones hoop the sphere touches a cone; the two cubes touch each other | Space the objects apart | cosmetic |
| lessons/k-sort-into-categories-count-each-group-and-find-the-total/index.html | slides 02-10 Warm-up problems 2-4 | 4 overlap / wrapping | Topic tags "Counting" and "Place value" print over the prompt text ("13," and "more."); "12 / or 18." wraps with no choice boxes; problem 4 ten frames are drawn very small (cells about 12 px) | Move tags clear of the prompt, add 12/18 choice boxes, enlarge the two ten frames | cosmetic |
| lessons/k-sort-into-categories-count-each-group-and-find-the-total/index.html | slide 22 We Do problem 3 | 4 wrapping | "cars bears" shown as plain run-on text, not choice boxes | Render as two choice boxes | cosmetic |
| lessons/k-sort-into-categories-count-each-group-and-find-the-total/sheet.html | page 1 Warm-up problem 1 | 5 answer box missing | "3 + 2 =" has no answer box, only a faint grid | Add a 2 cm answer box | cosmetic |
| lessons/k-sort-into-categories-count-each-group-and-find-the-total/sheet.html + extra.html | sheet page 2 We Do 1 and 2; extra page 2 problems 3 and 6 | 5 answer box too small | Count-table boxes and group-count boxes are about 35-45 px on a 794 px page (well under 2 cm); pictures in extra page 2 problem 3 are also tiny | Enlarge count boxes to 2 cm (widen table) | cosmetic |
| lessons/k-sort-into-categories-count-each-group-and-find-the-total/extra.html | page 2 problem 4 | 6 picture unclear | "bananas" are tiny yellow shapes that read as stars, not bananas; choice boxes "balloons/bananas" stack on 2 lines | Use a clear banana icon at larger size; put choices on one row | misleading |
| lessons/k-sort-into-categories-count-each-group-and-find-the-total/sheet.html | page 4 You Do problem 2 | 4 wrapping | "Color the cars red. Color the boats blue. Count each group." leaves "group." orphaned on line 2 | Shorten the prompt | cosmetic |
| lessons/k-sort-objects/index.html | slides 02-10 Warm-up problem 3 | 4 overlap | Topic tag "Compare" prints over the word "more" in "Circle the group with more apples." | Move the tag clear of the prompt | cosmetic |
| lessons/k-sort-objects/index.html + extra.html | slide 23 We Do 4; extra page 1 problem 2 | 1 unclear detail | Rule is "holes" (2 holes vs 4 holes) but the holes are tiny white dots (about 3-4 px; on the extra page almost invisible), so the sorting rule cannot be seen | Draw buttons much larger with clear holes | misleading |
| lessons/k-sort-objects/extra.html | page 1 problem 1 | 1 objects touching | The 8 shapes in the top row touch edge to edge (circle-triangle-circle...), making them hard to count and copy | Space the shapes apart and enlarge them | cosmetic |
| lessons/k-sort-objects/extra.html | page 1 problems 3, 4, 6 | 4 overlap / too small | Balls in the "red" hoop touch each other; problem 4 small balls and problem 6 shapes/labels are tiny (label text about 7 px) | Enlarge pictures and labels; space balls apart | cosmetic |
| lessons/k-subtract-ones-using-number-bonds/index.html | slide 22 We Do problem 3 | 4 wrapping | "True False" shown as plain run-on text, not two choice boxes | Render as two choice boxes | cosmetic |
| lessons/k-subtract-ones-using-number-bonds/sheet.html + extra.html | sheet page 1 Check B and C; sheet page 4 You Do 3; extra page 1 problem 3; extra page 2 problem 5 | 5 answer box missing | Equations "9 - 1 =", "5 - 3 =", "8 - 1 =", "18 - 1 =", "9 - 5 =", "19 - 5 =", "7 - 3 =", "17 - 3 =" have no answer box, only a faint grid | Add a 2 cm answer box after each "=" | cosmetic |
| lessons/k-subtract-ones-using-number-bonds/sheet.html | page 1 Warm-up problem 2 | 4 wrapping | "4 and [ ] make 10." splits with "10." orphaned on its own line | Keep the sentence on one line | cosmetic |
| lessons/k-subtract-ones-using-number-bonds/extra.html | page 1 problem 1 | 1 unclear count | The two ten frames for "19 - 8" are tiny (cells about 12 px), so the 8 crossed-out counters cannot be counted | Enlarge the ten frames to the size used in problem 2 | cosmetic |
| lessons/k-subtraction-counting-back/extra.html | page 2 problems 5 and 7 | 6 picture vs words | "Count the jumps. Complete." / "Count the jumps from 8 to 4." but no jumps are drawn, only the start and end circles (slide 24 draws the 4 jumps) | Draw the back-jump arcs from 10 to 4 and from 8 to 4, or reword to "Draw the jumps" | misleading |
| lessons/k-subtraction-counting-back/index.html | slide 23 We Do problem 3 | 4 wrapping | "True False" shown as plain run-on text, not two choice boxes | Render as two choice boxes | cosmetic |
| lessons/k-subtraction-counting-back/sheet.html | page 1 Warm-up problem 2 | 4 wrapping | "Double 5 is 5 + 5 = [ ]" splits after "5", leaving "+ 5 =" on line 2 | Keep the equation on one line | cosmetic |
| lessons/k-subtraction-counting-back/sheet.html + extra.html | sheet page 1 Warm-up 4; extra page 1 problems 2-4 | 1 too small | Number lines are tiny (labels about 9-10 px, ticks about 20 px apart) for children to draw jumps on | Enlarge the number lines to the size used on sheet page 3 | cosmetic |
| lessons/k-subtraction-find-a-part/index.html | slide 21 We Do problem 2 | 4 wrapping | The two choices run together as one line "5 - 2 = 3 2 - 5 = 3", which reads as a single wrong statement; no choice boxes | Render as two separate choice boxes | misleading |
| lessons/k-subtraction-find-a-part/index.html | slides 02-10 Warm-up problem 3 | 4 wrapping | "Circle the smaller number: 14 or 11." wraps leaving "or 11." orphaned; no choice boxes to circle | Add 14/11 choice boxes | cosmetic |
| lessons/k-subtraction-find-a-part/sheet.html | page 1 Check B; page 3 We Do 2 | 4 stacked choice boxes | Choices 9 / 5 / 4 stack in a column of 3 lines; "5 - 2 = 3" and "2 - 5 = 3" stack on 2 lines | Fit choices on one row | cosmetic |
| lessons/k-subtraction-finding-the-difference/extra.html | page 1 problem 4; page 1 problem 2; page 2 problem 6 | 1 too small to count | Crayons for Tom (12) and Max (15) are about 6 x 14 px; cube towers (3/6, 6/10) have cells about 6 px with 7 px labels, too small for Kindergarten to count | Enlarge crayons and towers (or use dots/cubes at the size of problem 3) | misleading |
| lessons/k-subtraction-finding-the-difference/index.html + sheet.html | slide 18 I Do 1; sheet page 2 I Do 1 | 3 colors vs words | Fay's "apples" are drawn bright blue, which does not look like apples | Use green apples (or a second real fruit) for Fay | cosmetic |
| lessons/k-subtraction-finding-the-difference/index.html | slides 02-10 Warm-up 3 and 4 | 4 overlap / wrapping | Topic tag "Count to 100" prints over "58,"; "17, / 12." and "59, [ ]" wrap with orphans; no 17/12 choice boxes | Move tag, shorten prompt, add choice boxes | cosmetic |
| lessons/k-subtraction-finding-the-difference/index.html | slide 21 We Do problem 3 | 4 wrapping | "True False" shown as plain run-on text, not two choice boxes | Render as two choice boxes | cosmetic |
| lessons/k-subtraction-finding-the-difference/sheet.html + extra.html | sheet page 3 We Do 1 and 2; extra page 1 problems 2-4; extra page 2 problems 5 and 6 | 4 wrapping | Sentences with an answer box split across lines ("Ben has [ ] / fewer than Jo.", "The difference between / 7 and 4 is [ ].", "Kay has [ ] / marbles.") | Use a smaller font or shorter frame so each sentence stays on one line | cosmetic |
| lessons/k-subtraction-finding-the-difference/sheet.html | page 1 Check | 4 layout | Check problem C is placed first, above A and B | Order the Check boxes A, B, C | cosmetic |
| lessons/k-subtraction-finding-the-difference/sheet.html | page 4 You Do problem 2 | 4 stacked choice boxes | Choices a) 4, b) 14 / c) 5 wrap onto 2 lines | Fit 3 choices on one row | cosmetic |
| lessons/k-subtraction-on-a-number-line/index.html | slides 02-10 Warm-up problems 3 and 4 | 4 overlap / wrapping | Topic tags "Counting" and "Number line" print over "29," and "is"; "Write the number the arrow is / on." leaves "on." orphaned | Move tags clear of prompts; shorten prompt | cosmetic |
| lessons/k-subtraction-on-a-number-line/index.html | slide 22 We Do 2; slide 23 We Do 3 | 4 wrapping / 5 box mismatch | "True False" is plain run-on text, not choice boxes; slide 23 frame is "___ - [ ] = [ ]" with a blank line instead of a box for the first number | Render True/False as boxes; use 3 matching boxes | cosmetic |
| lessons/k-subtraction-on-a-number-line/index.html + sheet.html | slides 11-16 Check B; sheet page 1 Check B | 1 too small | "Circle 6 on the number line" line is tiny (ticks about 15 px apart, 7-9 px labels) | Enlarge the number line | cosmetic |
| lessons/k-subtraction-on-a-number-line/sheet.html + extra.html | sheet pages 2-4 I Do 1-2, We Do 1-2, You Do 1-2; extra page 1 problems 1-4 | 1 too small | Number lines for drawing/reading jumps are small (ticks about 25 px apart on a 794 px page, labels about 11 px); hop arcs are hard to count | Draw the lines full width like sheet page 3 problem 3 | cosmetic |
| lessons/k-subtraction-on-a-number-line/sheet.html | page 2 I Do 1 and 2 | 4 wrapping | "I land on [ ]." splits as "I land / on [ ]." | Keep the sentence on one line | cosmetic |
| lessons/k-subtraction-take-away-cross-out-how-many-left/sheet.html | page 4 You Do problem 2 | 6 picture vs words | In a take-away lesson the picture is two separate groups (5 red cubes, minus sign, 4 blue cubes), so "5 - 4" shows two sets side by side, not 4 taken from 5 (key 5 - 4 = 1) | Show 5 cubes with 4 crossed out, or reword to "How many more red cubes?" | misleading |
| lessons/k-subtraction-take-away-cross-out-how-many-left/index.html | slides 02-10 Warm-up 3; slide 21 We Do 2 | 4 wrapping | "Circle the biggest number: 13, / 20, 8." wraps with no choice boxes; "True False" shown as plain run-on text | Add choice boxes | cosmetic |
| lessons/k-subtraction-take-away-cross-out-how-many-left/sheet.html + extra.html | sheet pages 2-3 I Do 1-2, We Do 1; extra page 1 problems 1-4 | 4 wrapping | "Now there are [ ]." splits as "Now there / are [ ]." | Smaller font or shorter line so the sentence stays together | cosmetic |
| lessons/k-subtraction-take-away-cross-out-how-many-left/sheet.html + extra.html | sheet page 3 We Do 1 and 2; extra page 1 problem 4; extra page 2 problem 5 | 1 too small | Children, cars, apples (9) and candies (8) are drawn about 15-25 px wide with crossed-out ones hard to read | Enlarge the pictures to the size used in You Do 1 | cosmetic |

## Hands

No drawn hand or fingers appears in any rendered screenshot (slides, sheet, extra or cards pages) for these 16 lessons. Places that will still need checking when hands are replaced:
- Every lessons/<lesson>/cards.html header (all 16 lessons) shows a raised-hand emoji (&#9995;) before "No writing access cards".
- index.html for these lessons includes `"k": "fingers"` pictures in the no-writing access data (not shown in the normal slide screenshots), at these problem keys:
  - k-1-less: warm-3 (3 fingers), youdo-3 (10), exit-1 (9)
  - k-number-bonds-to-10: pre-0 (10), ido-1 (10), wedo-0 (10), wedo-2 (10), youdo-0 (10), youdo-1 (10), youdo-2 (5), exit-0 (3)
  - k-number-bonds-within-10: ido-1 (8)
  - k-represent-objects: pre-1 (5), youdo-1 (3), youdo-5 (8), exit-1 (5)
  - k-sort-2d-shapes: warm-0 (5)
  - k-sort-3-d-shapes: warm-0 and warm-1 (10)
  - k-sort-3d-shapes: warm-0 (5)
  - k-sort-into-categories-count-each-group-and-find-the-total: warm-0 (5)
  - k-subtract-ones-using-number-bonds: warm-1 (4), pre-0 (6), pre-1 (9), pre-2 (5), ido-0 (8), youdo-0 (7)
  - k-subtraction-counting-back: warm-1 (10)
  - k-subtraction-on-a-number-line: warm-0 (10)
  - No fingers data: k-order-numbers-to-20, k-sort-objects, k-subtraction-find-a-part, k-subtraction-finding-the-difference, k-subtraction-take-away-cross-out-how-many-left

## Lessons checked
- k-1-less: 5 (0 wrong, 0 misleading, 5 cosmetic)
- k-number-bonds-to-10: 2 (0 wrong, 0 misleading, 2 cosmetic)
- k-number-bonds-within-10: 3 (0 wrong, 1 misleading, 2 cosmetic)
- k-order-numbers-to-20: 6 (0 wrong, 0 misleading, 6 cosmetic)
- k-represent-objects: 2 (0 wrong, 1 misleading, 1 cosmetic)
- k-sort-2d-shapes: 8 (0 wrong, 2 misleading, 6 cosmetic)
- k-sort-3-d-shapes: 6 (0 wrong, 1 misleading, 5 cosmetic)
- k-sort-3d-shapes: 6 (0 wrong, 1 misleading, 5 cosmetic)
- k-sort-into-categories-count-each-group-and-find-the-total: 6 (0 wrong, 1 misleading, 5 cosmetic)
- k-sort-objects: 4 (0 wrong, 1 misleading, 3 cosmetic)
- k-subtract-ones-using-number-bonds: 4 (0 wrong, 0 misleading, 4 cosmetic)
- k-subtraction-counting-back: 4 (0 wrong, 1 misleading, 3 cosmetic)
- k-subtraction-find-a-part: 3 (0 wrong, 1 misleading, 2 cosmetic)
- k-subtraction-finding-the-difference: 7 (0 wrong, 1 misleading, 6 cosmetic)
- k-subtraction-on-a-number-line: 5 (0 wrong, 0 misleading, 5 cosmetic)
- k-subtraction-take-away-cross-out-how-many-left: 4 (0 wrong, 1 misleading, 3 cosmetic)

### Reviewer D

| File | Where | Fault | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/k-before-and-after/index.html | slides 11-16 Check problem A (and sheet.html page 1 Check A) | 6 picture/words unclear | "What do we do first: go to bed or wake up?" has no anchor (a day can start at either); key says "wake up" but "bed" is equally defensible, and the bed card is shown first | Ask "What do we do first in the morning: wake up or eat breakfast?" or anchor with "in the morning" | misleading |
| lessons/k-before-and-after/index.html | slides 18, 20, 21, 22, 23 We Do/I Do problems | 4 choices run together | Choices rendered as plain run-on text: "breakfast school", "wake up school", "True False", "morning afternoon evening", and "I brush my teeth before after bed." reads as one garbled sentence; nothing to circle | Render each choice as its own box (as on sheet.html) | misleading |
| lessons/k-before-and-after/index.html | slide 21 We Do problem 2 | 4 wrapping | "Circle True or / False." wraps leaving "False." orphaned | Keep "True or False." together | cosmetic |
| lessons/k-before-and-after/sheet.html | page 1 Check A | 4 stacked choice boxes | Choices "bed" / "wake up" stacked vertically | One row | cosmetic |
| lessons/k-before-and-after/sheet.html | page 4 You Do problem 3 | 5 answer boxes too small | The three 1/2/3 write boxes are about 40 px (about 1.1 cm), well under 2 cm | Enlarge to 2 cm squares | cosmetic |
| lessons/k-before-and-after/sheet.html | page 2 I Do problem 2 | 5 answer boxes too small | 1/2/3 write boxes about 1.5 cm | Enlarge to 2 cm | cosmetic |
| lessons/k-before-and-after/extra.html | page 2 problems 5 and 7 | 5 answer boxes too small | 1/2/3 write boxes about 1.3 cm | Enlarge to 2 cm | cosmetic |
| lessons/k-before-and-after/extra.html | page 1 problems 1 and 2 | 4 stacked choice boxes | morning / afternoon / evening wrap, "evening" alone on a second row | One row (smaller boxes) | cosmetic |
| lessons/k-addition-problems/sheet.html | page 1 Warm-up problem 3 | 4 wrapping | "60, 61, 62, ... Circle the next" wraps, leaving "number." orphaned on line 2 | Shorten to "Circle the next number." on its own line | cosmetic |
| lessons/k-build-and-draw-shapes/index.html | slides 02-06 Warm-up problems 3 and 4 | 4 overlap | Corner tags "Counting" and "Place value" print on top of the prompt text ("18," and "more."); problem 3 answer box drops to its own line | Move tags above the prompt or shorten prompts | cosmetic |
| lessons/k-build-and-draw-shapes/sheet.html | page 1 Warm-up problem 1 | 5 missing answer box | "4 + 1 =" has no answer box, only a grid area (other warm-ups have boxes) | Add a 2 cm box after "=" | cosmetic |
| lessons/k-build-and-draw-shapes/index.html | slides 18, 20, 21 I Do/We Do problems | 4 choices run together | Choices shown as plain text "triangle square" / "rectangle triangle", nothing to circle | Render as choice boxes | misleading |
| lessons/k-build-and-draw-shapes/sheet.html | page 2 I Do 1; page 3 We Do 1 and 2 | 4 stacked choice boxes | triangle/square and rectangle/triangle choices stacked vertically | One row | cosmetic |
| lessons/k-build-and-draw-shapes/extra.html | page 1 problem 3 | 4 stacked choice boxes | triangle/square stacked | One row | cosmetic |
| lessons/k-compare-any-two-numbers/index.html | slides 23 and 24 We Do problems 3 and 4 | 4 choices run together | "True False" and "a) 51 < 24 b) 51 > 24 c) 51 = 24" shown as one plain line, nothing to circle; slide 23 also wraps leaving "False." orphaned | Render choices as boxes; keep "True or False." together | misleading |
| lessons/k-compare-any-two-numbers/sheet.html | page 1 Warm-up problem 4 | 5 missing answer box | "4 + 3 =" has no answer box, only a grid | Add a 2 cm box | cosmetic |
| lessons/k-compare-any-two-numbers/sheet.html | page 1 Check | 4 layout | Check problems appear in order C, A, B (C full-width on top) | Put A and B first, then C | cosmetic |
| lessons/k-compare-any-two-numbers/extra.html | page 1 problem 1 | 4 stacked choice boxes | a), b), c) stacked vertically | One row or keep but smaller | cosmetic |
| lessons/k-compare-capacity/index.html | slides 02-06 Warm-up problems 3 and 4 | 4 overlap / 2 tiny picture | "Place value" tag prints over "Write"; problem 3 balance is about 100 px wide and the melon floats on the beam instead of sitting in its pan | Move tag; enlarge balance and seat the melon in the pan | cosmetic |
| lessons/k-compare-capacity/index.html | slides 18-23 I Do/We Do | 4 choices run together | Choices shown as plain "A B" and "Yes No" text, nothing to circle | Render as choice boxes | misleading |
| lessons/k-compare-capacity/index.html | slide 23 We Do problem 4 (and extra.html page 1 problem 1) | 6 picture vs words | Words say "A holds 6 marbles. B holds 4 cubes" but both containers are drawn identical and full of water; no marbles or cubes shown | Draw 6 marbles under A and 4 cubes under B | misleading |
| lessons/k-compare-capacity/sheet.html | page 1 Warm-up problem 2 | 5 missing answer box | "5 + 2 =" has no answer box, only a grid | Add a 2 cm box | cosmetic |
| lessons/k-compare-capacity/sheet.html | page 1 Check A and C | 4 stacked choice boxes | A/B and 5/3 choices stacked vertically | One row | cosmetic |
| lessons/k-compare-capacity/cards.html | page 2 | 2 unfinished | "cube" card has a picture, "melon" card is word only | Add a melon picture | cosmetic |
| lessons/k-compare-groups-by-matching/index.html | slides 02-06 Warm-up problem 4 | 4 overlap | "Place value" tag prints over "Write" | Move tag above the prompt | cosmetic |
| lessons/k-compare-groups-by-matching/index.html | slides 18-23 I Do/We Do | 4 choices run together | "Yes No" shown as plain text, nothing to circle | Render as choice boxes | cosmetic |
| lessons/k-compare-groups-by-matching/index.html | slide 22 We Do 3; sheet.html page 3 We Do 3; extra.html page 2 problem 6 | 1 objects touching | Birds packed so each beak touches the next bird, which makes counting and drawing lines harder | Space the birds out to match the worm spacing | cosmetic |
| lessons/k-compare-groups-by-matching/sheet.html | page 1 Warm-up problem 2 | 5 missing answer box | "4 + 3 =" has no answer box, only a grid | Add a 2 cm box | cosmetic |
| lessons/k-compare-lengths-and-heights/index.html | slides 18-23 I Do/We Do | 4 choices run together | Choices shown as plain text "longer shorter", "Sara Mo", "A B", "Yes No"; nothing to circle | Render as choice boxes | cosmetic |
| lessons/k-compare-lengths-and-heights/index.html | slide 18 I Do 1 (and sheet.html page 2 I Do 1) | 6 picture vs words | The "pen" is drawn as a sharpened pencil, identical in shape to the "pencil" | Draw the pen with a pen cap/clip and nib | cosmetic |
| lessons/k-compare-lengths-and-heights/sheet.html | page 4 You Do 3 and Exit ticket 1 | 6 picture vs words | "Circle all the words for the elephant/butterfly" offers short/long/large/small with no comparison object drawn; whether the elephant is "long" or the butterfly "short" has no clear answer from the picture | Add a reference object (e.g. a mouse next to the elephant) or limit choices to heavy/light/large/small | misleading |
| lessons/k-compare-lengths-and-heights/sheet.html | page 1 Check C; page 2 I Do 1 | 4 stacked choice boxes | tall/long and longer/shorter stacked vertically | One row | cosmetic |
| lessons/k-compare-lengths-and-heights/extra.html | page 1 problems 2 and 4 | 4 stacked choice boxes | longer/shorter stacked vertically | One row | cosmetic |
| lessons/k-compare-lengths-and-heights/cards.html | page 3 | 2 unfinished | "large" card has no icon while all other word cards have one | Add an icon (big dot, matching "small") | cosmetic |
| lessons/k-compare-mass/index.html | slides 02-06 Warm-up problem 4 | 4 overlap / 1 tiny picture | "Difference" tag prints over "The"; the 8 and 5 cube towers are about 40 px tall with 6 px labels, cubes not countable | Move tag; draw towers at least 3x larger | cosmetic |
| lessons/k-compare-mass/index.html | slides 18-23 I Do/We Do | 4 choices run together | Choices as plain text "heavier lighter", "pear crayon", "car ball", "True False" | Render as choice boxes | cosmetic |
| lessons/k-compare-mass/index.html | slides 11-16 Check C (and sheet.html page 1 Check C) | 3 details don't match | On the tipped balance the pencil floats above the raised pan instead of resting in it | Seat the pencil in the pan | cosmetic |
| lessons/k-compare-mass/sheet.html | page 1 Check B and C; page 2 I Do 1; page 4 You Do 2 | 4 stacked choice boxes | 5/8, book/pencil, heavier/lighter choices stacked vertically | One row | cosmetic |
| lessons/k-compare-mass/sheet.html | page 3 We Do 2; extra.html page 2 problem 4 | 1 unclear count | Balance pictures drawn about half size (labels "2 cubes"/"1 cube" in tiny type), single cube and small ball hard to see | Draw at the same size as the other balances | cosmetic |
| lessons/k-compare-mass/cards.html | page 3 | 2 unfinished | "large" and "book" cards have no picture while "pencil", "small", "light" do | Add icons | cosmetic |
| lessons/k-compare-numbers/index.html | slide 16 Check answers problem C | 7 wrong answer shown | Answer displays the raw HTML entity "&lt;" instead of the sign "<" | Unescape the answer text so it shows "<" | wrong |
| lessons/k-compare-numbers/index.html | slides 15-16 Check answers problem B | 4 overlap | Answer "the 2nd tower (7 cubes)" is printed on top of the two towers | Place the answer below the picture | cosmetic |
| lessons/k-compare-numbers/index.html | slides 02-10 Warm-up problem 3 (and sheet.html page 1 Warm-up 3) | 6 picture vs words | "4 frogs. 1 more frog comes. How many now?" shows only the 4 frogs; the arriving frog is not drawn (answer 5) | Add a 5th frog set apart with a "+1" arrow | misleading |
| lessons/k-compare-numbers/index.html | slide 19 I Do 2 | 4 wrapping | "Write <, > or" wraps leaving "=." orphaned on line 2 | Keep "<, > or =." together | cosmetic |
| lessons/k-compare-numbers/sheet.html | page 1 Check C; page 3 You Do 1; extra.html page 1 problem 3 | 4 stacked choice boxes | "=" drops to a second row; "greater than"/"less than" and "equal to"/"greater than" boxes stack and split the sentence ("4 is [greater than] / [less than] 5.") | Put choices on one row after the sentence | cosmetic |
| lessons/k-compare-numbers-to-20/index.html | slides 20 and 21 We Do problems 1 and 2 | 4 choices run together | Choices rendered inline as plain text: "18 is greater than less than 10." and "Twenty is equal to greater than 20." read as garbled sentences with nothing to circle | Render the two phrases as choice boxes | misleading |
| lessons/k-compare-numbers-to-20/index.html | slide 18 I Do 1 | 4 choices run together | "Sam Max" as plain text under the frames | Choice boxes | cosmetic |
| lessons/k-compare-numbers-to-20/index.html | slides 15-16 Check answers problem B | 4 overlap | Answer "the 2nd tower (8 cubes)" printed over the towers | Place the answer below the picture | cosmetic |
| lessons/k-compare-numbers-to-20/index.html | slides 02-06 Warm-up problem 3 | 4 overlap | "1 less" tag prints over "How" | Move tag above the prompt | cosmetic |
| lessons/k-compare-numbers-to-20/extra.html | page 2 problem 7 | 4 choices run together | Answer line reads "14 is greater · less than" with "8." stranded two lines below; no choice boxes | Use two choice boxes "greater than"/"less than" on one line with "8." | misleading |
| lessons/k-compare-numbers-to-20/sheet.html | page 3 We Do 1 and 2; page 4 You Do 2 | 4 stacked choice boxes | "greater than"/"less than" (and "equal to") boxes stack and split the sentence | One row after the sentence | cosmetic |
| lessons/k-compare-numbers-with-the-same-number-of-tens/index.html | slide 16 Check answers problem C | 7 wrong answer shown | Answer displays "2 &lt; 7" (raw HTML entity) instead of "2 < 7" | Unescape the answer text | wrong |
| lessons/k-compare-numbers-with-the-same-number-of-tens/index.html | slides 02-06 Warm-up problem 3 | 4 overlap / 1 tiny picture | "Place value" tag prints over "Is it"; the 34 rods-and-cubes picture is about 50 px tall, ones not countable; answer slides 09-10 say "= a) 34" though the slide shows no a/b/c labels | Move tag; enlarge picture; answer "= 34" | cosmetic |
| lessons/k-compare-numbers-with-the-same-number-of-tens/sheet.html | page 1 Warm-up problems 3 and 4; Check | 1 tiny picture / 5 missing box / 4 layout | Warm-up 3 base-ten picture is about 45 px tall (cubes not countable); Warm-up 4 "5 + 4 =" has no answer box; Check problems appear in order C, A, B | Enlarge picture; add 2 cm box; order A, B, C | cosmetic |
| lessons/k-compare-numbers-with-the-same-number-of-tens/extra.html | page 1 problem 1 | 4 stacked choice boxes | a) 74, b) 79 / c) 77 wrap onto 2 rows | One row | cosmetic |
| lessons/k-compare-volume/index.html | slides 02-10 Warm-up problem 2 | 6 picture vs words | Key says "nearly full" but the glass is drawn only about 64% full (barely over half); the sheet version of the same glass is about 80% full | Raise the water to about 85-90% as on the sheet | misleading |
| lessons/k-compare-volume/index.html | slides 02-06 Warm-up problems 2, 3, 4 | 4 overlap / 1 tiny picture | "Full and empty" and "Difference" tags print over the prompt text; the balance (problem 3) and 9/6 cube towers (problem 4) are about 40-70 px, cubes not countable | Move tags; draw pictures larger | cosmetic |
| lessons/k-compare-volume/index.html | slides 18-23 I Do/We Do | 4 choices run together | Choices shown as plain "more less", "A B C", "A B C D", "True False" | Render as choice boxes | cosmetic |
| lessons/k-compare-volume/sheet.html | page 1 Check B; page 3 We Do 2; page 4 You Do 2; extra.html page 1 problem 3 | 4 stacked choice boxes | nearly empty/nearly full stacked; A B / C D and A B / C wrap onto 2 rows | One row | cosmetic |

### Reviewer E

| File | Where | Fault | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/k-fact-families-the-eight-facts/index.html | slides 02-06 Warm-up problem 3 | 4 overlapping | Corner tag "Add more" is drawn over "How" in "6 apples. 3 more come. How many apples now?" | Reserve right padding for the tag or move it above the prompt | cosmetic |
| lessons/k-fact-families-the-eight-facts/index.html | slides 11-16 Check problem A (also sheet.html page 1 Check A) | 1 touching objects | The 8 counters (7 red, 1 yellow) are drawn edge to edge in one strip, so the red ones run together and are hard to count one by one | Add a small gap between counters | cosmetic |
| lessons/k-fact-families-the-eight-facts/index.html | slides 11-16 Check problem C | 4 wrapping | "7 counters. Take away / 1. How many are left?" breaks after "away", so line 2 starts with "1." and reads like a numbered list item | Keep "away 1." together (nowrap) | cosmetic |
| lessons/k-fact-families-the-eight-facts/index.html | slide 23 We Do problem 4 | 4 choices | "True False" shows as plain run-on text, not two circleable choice boxes like extra.html | Render True and False as separate choice boxes | cosmetic |
| lessons/k-fact-families-the-eight-facts/sheet.html | page 1 Check problem C | 4 wrapping | Answer line "[ ] are / left" wraps so "left" sits alone on the next line under the box | Shrink the font or keep "are left" together beside the box | cosmetic |
| lessons/k-fact-families-the-eight-facts/sheet.html | page 3 You Do problem 2 | 4 wrapping | Title "Finish the subtract / facts." leaves "facts." orphaned on line 2 | Shorten to "Finish the facts." or allow the line to fit | cosmetic |
| lessons/k-fewer-more-same/index.html | slides 02-10 Warm-up problem 2 | 2 unfinished | "Circle the number 7." has no numbers drawn at all (empty cell); answer slide just says "= 7". Sheet page 1 shows 1, 7, 4 choices | Add the 1 / 7 / 4 choice boxes to the slide cell | misleading |
| lessons/k-fewer-more-same/index.html | slides 02-10 Warm-up problem 3 | 1 unclear count | Tower of 8 cubes is drawn about 12 px wide with cubes stacked edge to edge; the 8 cubes cannot be counted from the back of the room | Draw the tower much larger (or as a row) with visible cube borders | misleading |
| lessons/k-fewer-more-same/index.html | slides 02-06 Warm-up problem 4 | 4 overlapping | Corner tag "1 more" is drawn over "many" in "4 balls and 1 more. How many now?" | Reserve right padding for the tag | cosmetic |
| lessons/k-fewer-more-same/index.html | slide 21 We Do problem 1 (also sheet.html page 3 We Do 1) | 1 touching objects | Box B: the middle ball and the bottom-middle ball touch / overlap their neighbors, so the 8 balls are hard to count | Space the balls so none touch | cosmetic |
| lessons/k-fewer-more-same/index.html | slides 18, 19, 22, 24 I Do 1-2, We Do 2 and 4 | 4 choices | Choices ("fewer more", "fewer more same", "Mo Sam") show as plain run-on text, not circleable boxes like the sheet | Render the choices as separate boxes | cosmetic |
| lessons/k-fewer-more-same/sheet.html | page 2 I Do 2, page 3 We Do 2 | 4 stacked choices | fewer / more / same choice boxes wrap onto 2 lines | Shrink boxes so the 3 fit on one row | cosmetic |
| lessons/k-fewer-more-same/sheet.html | page 4 You Do problems 1 and 2 | 1 touching objects | Box B stars: the 2 bottom-right stars overlap; box A apples: the 2 middle apples touch | Space the objects so none touch | cosmetic |
| lessons/k-fewer-more-same/sheet.html | page 1 Warm-up problem 3 | 1 unclear count | Cube tower (8 cubes) is a thin strip about 14 px wide, cubes hard to count | Draw larger cubes | cosmetic |
| lessons/k-fewer-more-same/extra.html | page 1 problem 2 | 1 unclear count | Sweets are tiny (about 20 px) and packed wrapper to wrapper; 9 vs 6 is hard to count on paper (slide version is fine) | Draw sweets at slide scale with gaps | cosmetic |
| lessons/k-fewer-more-same/extra.html | page 1 problem 4, page 2 problem 9 | 4 stacked choices | fewer / more / same wraps onto 2 lines on page 1 problem 4 | Fit the 3 boxes on one row | cosmetic |
| lessons/k-fewer-more-same/extra.html | page 2 problem 8 | 1 touching objects | Box B: balls in the lower group touch each other | Space the balls | cosmetic |
| lessons/k-fewer-more-same/cards.html | page 2 "same" card | 6 picture not matching words | "same" icon is just 2 open circles, it does not show two equal groups; "more" icon dots are touching | Show two matching rows (e.g. 3 and 3 dots) for "same"; space the "more" dots | cosmetic |
| lessons/k-find-a-half-of-a-quantity/index.html | slides 08-10 Warm-up answers problem 2 | 4 overlapping | Answer text "= the rectangle (in the middle)" is drawn on top of the circle / rectangle / triangle picture and wraps so "middle)" sits on a second line | Shorten to "= the rectangle" and place it below the shapes | cosmetic |
| lessons/k-find-a-half-of-a-quantity/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the smaller number: 13, / 16." leaves "16." alone on line 2 | Keep "13, 16." together or show 13 and 16 as choice boxes | cosmetic |
| lessons/k-find-a-half-of-a-quantity/sheet.html | page 1 Check C; page 4 You Do 1 and 2 | 4 wrapping | "Double 3 / is [ ]", "Half of 4 / is [ ]" and "Find half of 12. Circle / it." split with the word "is" / "it." orphaned on its own line | Smaller font or nowrap so the sentence and box stay on one line | cosmetic |
| lessons/k-find-a-half-of-a-quantity/sheet.html | page 1 Check B; page 4 You Do 2 | 4 stacked choices | Yes / No stacked vertically; a) 6 b) 10 c) 2 wraps to a second row | Fit the choices on one row | cosmetic |
| lessons/k-find-a-half-of-a-quantity/sheet.html | page 4 You Do problem 1 | 1 unclear count | The 4 cookies are tiny (about 14 px) and touch each other in a row; too small to share onto the plates | Draw cookies at plate scale with gaps | cosmetic |
| lessons/k-find-a-half-of-a-quantity/extra.html | page 1 problems 2 and 3, page 2 problems 4 and 5 | 4 wrapping | "Half of 10 / is [ ]", "Half of 16 / is [ ]", "5 is half / of [ ]", "Half of 8 / is [ ]" all split, orphaning "is" / "of" | Smaller font or nowrap | cosmetic |
| lessons/k-find-a-half-of-an-object-or-a-shape/index.html | slide 23 We Do problem 4 (also extra.html page 1 problem 1) | 3 details off grid | "Draw the other half of the triangle" on a grid, but the bottom-left vertex sits in the middle of a grid square (base is 2.5 squares), so students cannot count squares to mirror it | Put the vertex on a grid intersection (base 2 or 3 squares) | misleading |
| lessons/k-find-a-half-of-an-object-or-a-shape/index.html | slides 02-06 Warm-up problem 3 | 5 answer boxes / 4 overlapping | "Count backwards: 20, 19, 18, [ ]" has an answer box in the sentence AND an empty 4th cell in the 20 19 18 track (2 boxes for 1 answer); the sentence box wraps onto its own line and the "Counting" tag overlaps "18," | Keep only the track cell; reserve padding for the tag | cosmetic |
| lessons/k-find-a-half-of-an-object-or-a-shape/index.html | slides 02-06 Warm-up problem 4 | 4 wrapping | "Circle the bigger number: 6 or / 9." leaves "9." alone on line 2 | Keep "6 or 9." together or show choice boxes | cosmetic |
| lessons/k-find-a-half-of-an-object-or-a-shape/sheet.html | page 1 Warm-up problem 1 | 5 missing answer box | "6 + 4 =" has no answer box; the cell shows an empty squared grid instead | Add a 2.0 cm answer box after "=" | misleading |
| lessons/k-find-a-part/index.html | slides 02-06 Warm-up problem 3 (also sheet.html page 1 Warm-up 3) | 5 answer boxes | "Count in 10s. 10, 20, [ ], 40" has a box in the sentence AND an empty cell in the 10 20 _ 40 track on the slide: 2 boxes for 1 answer | Keep only the track cell | cosmetic |
| lessons/k-find-a-part/index.html | slides 11-16 Check problem B (also sheet.html page 1 Check B) | 1 touching objects | The 5 red counters are drawn edge to edge in one strip, hard to count one by one | Add gaps between counters | cosmetic |
| lessons/k-find-a-part/index.html | slide 19 I Do problem 2 (also sheet.html page 2 I Do 2) | 1 touching objects | The 6 counters in the part circle touch each other and the circle outline; on the sheet they are about 12 px each | Space the counters and enlarge the part circle | cosmetic |
| lessons/k-find-a-part/sheet.html | page 3 We Do problem 2 | 6 picture not matching words | "7 children. 2 wear glasses." but no children are drawn, only a bare number bond | Draw 7 children, 2 with glasses (or drop the context) | cosmetic |
| lessons/k-find-a-quarter-of-a-quantity/index.html | slides 02-06 Warm-up problem 1 | 4 overlapping | Corner tag "Subtract within 5" is drawn right over "5 - 1 =" so the number sentence is hard to read; the answer box drops onto its own line above the tower | Reserve padding for the tag; keep the box on the sentence line | cosmetic |
| lessons/k-find-a-quarter-of-a-quantity/index.html | slides 02-06 Warm-up problems 2 and 3 | 4 wrapping | "Circle the smaller number: 12 / or 8." orphans "or 8."; "6 + 2 = / [ ]" puts the box alone on the next line | Keep the numbers / box on one line | cosmetic |
| lessons/k-find-a-quarter-of-a-quantity/index.html | slides 02-10 Warm-up problem 4 (also sheet.html page 1 Warm-up 4) | 1 touching | Domino pips next to the middle bar (left bottom-right pip, right top-left pip) almost touch the divider | Inset pips from the divider | cosmetic |
| lessons/k-find-a-quarter-of-a-quantity/index.html | slides 11-13 Check problem B | 4 wrapping | "Half of 8 is / [ ]." answer box orphaned on its own line | Keep the box on the sentence line | cosmetic |
| lessons/k-find-a-quarter-of-a-quantity/index.html | slide 23 We Do problem 4 (also extra.html page 1 problem 3) | 7 answer shown | Bar model already shows the answer (5 in the first quarter of 20; 4 in the first quarter of 16) and then asks "A quarter of 20 is [ ]" | Leave all 4 parts blank (or put "?" in the first part) | misleading |
| lessons/k-find-a-quarter-of-a-quantity/index.html | slide 22 We Do problem 3 | 4 choices | "True False" shown as plain run-on text, not choice boxes | Render True and False as separate boxes | cosmetic |
| lessons/k-find-a-quarter-of-a-quantity/extra.html | page 1 problem 1 | 4 wrapping | "There are [ ] / in each group." splits the sentence across 2 lines with a big gap | Smaller font or one line | cosmetic |
| lessons/k-find-a-quarter-of-an-object-or-a-shape/index.html | slides 02-06 Warm-up problem 4 | 5 answer boxes | "Count back. 18, 17, 16, [ ]" has a box in the sentence AND an empty 4th cell in the track: 2 boxes for 1 answer | Keep only the track cell | cosmetic |
| lessons/k-find-a-quarter-of-an-object-or-a-shape/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the bigger number: 12 / or 15." orphans "or 15." | Keep "12 or 15." together or use choice boxes | cosmetic |
| lessons/k-find-a-quarter-of-an-object-or-a-shape/index.html | slide 22 We Do problem 3 | 4 choices | "True False" shown as plain run-on text, not choice boxes | Render True and False as separate boxes | cosmetic |
| lessons/k-find-a-quarter-of-an-object-or-a-shape/sheet.html | page 1 Warm-up problem 1 | 5 missing answer box | "4 + 4 =" has no answer box; the cell shows an empty squared grid instead | Add a 2.0 cm answer box after "=" | misleading |
| lessons/k-find-a-quarter-of-an-object-or-a-shape/sheet.html | page 1 Check B and C | 4 stacked choices | Yes / No boxes stacked vertically | Put Yes and No side by side | cosmetic |
| lessons/k-find-a-quarter-of-an-object-or-a-shape/extra.html | page 1 problem 1 | 4 stacked choices | Yes / No then "equal" and "not equal" stacked on 2 separate rows (3 rows of choices) | Put equal / not equal side by side | cosmetic |
| lessons/k-find-and-make-number-bonds-to-20/sheet.html | page 1 Check B and C | 5 missing answer box | "2 + 8 =" and "7 + 3 =" have no answer box, only an empty squared grid below | Add a 2.0 cm answer box after each "=" | misleading |
| lessons/k-find-and-make-number-bonds-to-20/sheet.html | page 4 You Do problem 3 | 5 missing answer box | "Complete. 5 + 5 =" and "5 + 15 =" have no answer boxes, just a large squared grid | Add a 2.0 cm answer box after each "=" | misleading |
| lessons/k-find-and-make-number-bonds-to-20/sheet.html | page 1 Check A; page 2 I Do 1 and 2; page 3 We Do 1-2, You Do 1-2 | 4 wrapping | Sentences break badly: "6 / and [ ] / make 10." (3 lines), "16 + 4 / = [ ]", "12 + 8 / = [ ]", "15 and [ ] / make 20." | Smaller font so each sentence and its box fit on one line | cosmetic |
| lessons/k-find-and-make-number-bonds-to-20/index.html | slide 21 We Do problem 2 (also sheet.html page 3 We Do 2) | 3 details not matching | Bar model 18 + ? = 20: the "18" part is drawn only about 72% of the bar, so the empty part looks like 5 or 6, not 2 | Draw the 18 part at 90% of the width | cosmetic |
| lessons/k-find-and-make-number-bonds-to-20/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the greater number: 17, / 13." orphans "13." | Keep "17, 13." together or use choice boxes | cosmetic |
| lessons/k-find-and-make-number-bonds-to-20/index.html | slide 22 We Do problem 3 | 4 choices | "True False" shown as plain run-on text, not choice boxes | Render True and False as separate boxes | cosmetic |
| lessons/k-find-and-make-number-bonds-to-20/extra.html | page 2 problems 5 and 6 | 4 stacked choices / wrapping | a) b) c) choices stacked in a column; 4 sums in problem 6 on 3 rows; "Which makes 20? Circle / 1." orphans "1." | Lay choices in one row; keep "Circle 1." together | cosmetic |
| lessons/k-find-and-make-number-bonds-to-20/extra.html | page 1 problem 2 | 1 unclear count | Ten frames are tiny (about 1.8 cm wide, counters about 14 px), hard to count 17 on paper | Draw the frames at sheet scale like problem 1 | cosmetic |
| lessons/k-full-and-empty/index.html | slides 20 and 22 I Do 3 / We Do 2 | 4 choices | Word choices print as one run-on line ("nearly empty nearly full", "empty nearly empty nearly full full"), so a child cannot tell where one choice ends ("empty nearly" reads as a pair) | Render each choice in its own box | misleading |
| lessons/k-full-and-empty/index.html | slides 18, 19, 21, 23 I Do 1-2, We Do 1 and 3 | 4 choices | Choices "A B", "empty full", "True False" shown as plain run-on text, not choice boxes | Render each choice as a separate box | cosmetic |
| lessons/k-full-and-empty/index.html | slides 02-06 Warm-up problem 4 | 4 overlapping | Corner tag "Heavier and lighter" is drawn over "bucket" in "Which is heavier: the bucket or the spoon?" | Reserve padding for the tag | cosmetic |
| lessons/k-full-and-empty/index.html | slides 02-10 Warm-up problems 2 and 4 (also sheet.html page 1 Warm-up 2 and 4) | 1 unclear count | Balance pictures are tiny (about 100 px wide): the 4 cubes in the pear tower are about 10 px each and the bucket/spoon are barely visible | Draw the balance at 2-3x size | cosmetic |
| lessons/k-full-and-empty/index.html | slide 18 I Do problem 1 (also sheet.html page 2 I Do 1) | 6 picture not matching words | "Which can hold more?" A is drawn as a flat shallow tray (bath) about as big as bottle B on the sheet; it does not obviously hold more | Draw the bath deeper and clearly larger than the bottle | misleading |
| lessons/k-full-and-empty/sheet.html | page 1 Check A; page 3 We Do 2; page 4 You Do 3 | 4 stacked choices | A / B / C, and empty / nearly empty / nearly full / full choices wrap onto 2-4 rows (We Do 2 is a vertical stack of 4) | Fit choices in one row or a 2x2 grid | cosmetic |
| lessons/k-full-and-empty/extra.html | page 1 problems 2 and 3, page 2 problem 6 | 4 stacked choices | Four word choices stacked vertically; A B / C and A B / C D wrap | Fit choices in one row | cosmetic |
| lessons/k-full-and-empty/cards.html | page 2 "spoon" card | 2 unfinished | The "spoon" card has no picture while "bucket", "full" and "empty" each have one | Add a spoon icon | cosmetic |
| lessons/k-groups-of-tens-and-ones/index.html | slides 18, 19, 20 I Do 1-2, We Do 1 | 5 answer boxes | Answer frame "___ tens and [ ] ones" uses a blank line for tens but a box for ones (the sheet uses 2 boxes) | Use a box for both blanks | cosmetic |
| lessons/k-groups-of-tens-and-ones/index.html | slides 11-16 Check problem A (also sheet.html page 1 Check A) | 1 unclear count | The two ten frames (14 counters) are tiny (about 80 px wide, counters about 12 px); 14 is hard to count | Draw the ten frames at the size used on slide 20 | cosmetic |
| lessons/k-groups-of-tens-and-ones/sheet.html | page 2 I Do 2; page 3 We Do 3; page 4 You Do 1 | 1 unclear count | Base-ten rods and unit cubes are drawn tiny (rods about 8 px wide, cubes about 9 px), so a child cannot check that a rod is 10 or count the ones | Draw rods and cubes at least 2x larger (as on slide 19) | misleading |
| lessons/k-groups-of-tens-and-ones/extra.html | page 2 problems 4 and 5 | 4 wrapping | "2 tens and / 10 ones = / [ ]" and "The number / is [ ]." break into 3 lines with orphaned "is" | Smaller font so the sentence fits | cosmetic |

### Reviewer F
| file | location | fault | what | fix | severity |
|---|---|---|---|---|---|
| lessons/k-ordinal-numbers/extra.html | page 2 problem 5 | 4 wrapping (stacked choices) | Choice boxes "a) 2nd b) 3rd" on one line, "c) 4th" wraps to a second line | Shrink choice boxes or allow the column more width so all 3 sit on one line | cosmetic |
| lessons/k-part-whole-model/index.html | slides 11-16 Check problems A, B, C | 1 count unclear (touching) | Counters in all three cards touch each other in a tight row (6 red; 4 red + 3 yellow), hard for a K child to point and count | Add a gap between counters (e.g. 6-8 px) | cosmetic |
| lessons/k-part-whole-model/sheet.html | page 1 Check problems A, B, C | 1 count unclear (touching) | Same counter rows as the slides: 6 red counters and 4 red + 3 yellow counters touch edge to edge | Space the counters apart | cosmetic |
| lessons/k-partition-into-tens-and-ones/index.html | slides 02-06 Warm-up problem 3 | 4 overlap | The word "half" in "Is it a quarter turn or a half" runs into the "Position" topic tag (letters touch/overlap) | Reserve right padding for the tag or move the tag above the prompt | cosmetic |
| lessons/k-partition-into-tens-and-ones/index.html | slide 18 I Do problem 1 | 5 answer boxes | "___ is a part and [ ] is a part." mixes a blank line and a box for two answers of the same kind | Use a box for both parts | cosmetic |
| lessons/k-partition-into-tens-and-ones/index.html | slide 22 We Do problem 3 | 4 wrapping | "Circle True or" / "False." wraps with "False." orphaned; "True False" below is plain text, not two circle-able choices | Keep "True or False." together; show True and False as two separate boxes | cosmetic |
| lessons/k-partition-into-tens-and-ones/sheet.html | page 2 I Do problem 1 | 4 wrapping | "[ ] is a part and [ ] is a" then "part." orphaned on its own line | Shrink the boxes/font or break before "[ ] is a part." | cosmetic |
| lessons/k-partition-into-tens-and-ones/extra.html | page 2 problems 3 and 4 | 4 wrapping (stacked choices) | Problem 3 choices stack in 3 rows; problem 4 "c) both" wraps under a) and b) | Smaller choice boxes or full-width layout | cosmetic |
| lessons/k-patterns-with-2d-and-3d-shapes/index.html | slide 19 I Do problem 2 | 2 unfinished / 6 picture vs words | "Which 2 shapes come next? Circle A, B or C." but no A, B, C option pictures are drawn; only the plain text "A B C" under the pattern. Key says "A (pyramid, sphere)" which the class cannot see | Draw the three labeled pairs (as on sheet page 4 problem 3) under the pattern | misleading |
| lessons/k-patterns-with-2d-and-3d-shapes/index.html | slides 18 and 20 (I Do 1, We Do 1) | 4 layout | "Circle the next shape." choices shown as one plain text line "square triangle" / "cylinder cone", reads as a caption, nothing to circle | Render as two separate choice boxes like the sheet | cosmetic |
| lessons/k-patterns-with-2d-and-3d-shapes/cards.html | page 2 "cube" card | 3 details don't match / 6 | The "cube" card shows a flat red square (a 2D shape), in a lesson that teaches 2D vs 3D | Use the 3D cube drawing used on the slides | wrong |
| lessons/k-patterns-with-2d-and-3d-shapes/cards.html | page 2 "sphere" card | 2 unfinished | "sphere" card has no picture while "cube" and "cone" cards do | Add the red sphere drawing | cosmetic |
| lessons/k-patterns-with-2d-and-3d-shapes/sheet.html | page 1 Check problem B; extra page 1 problem 2 | 4 wrapping (stacked choices) | cube/sphere/cone choices stack in 3 rows; extra p1 q2 "C" wraps under A and B | Smaller boxes or one row | cosmetic |
| lessons/k-patterns-with-2d-and-3d-shapes/sheet.html | page 2 Learn "Say it" | 4 wrapping | "The next shape is a" then "____." orphaned on a new line | Shorten the frame or keep the last blank with its words | cosmetic |
| lessons/k-patterns-with-2d-and-3d-shapes/extra.html | page 1 problem 3 | 4 layout | Pattern shapes (cube, cylinder) drawn very small (about 35 px) floating mid-panel with a large empty area above | Scale the shapes up to match problem 2 | cosmetic |
| lessons/k-recognise-a-half-of-a-quantity/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the greater number: 12," then "21." orphaned on its own line | Keep "12, 21." together or show 12 and 21 as choice boxes like the sheet | cosmetic |
| lessons/k-recognise-a-half-of-a-quantity/sheet.html | page 1 Check B; page 3 We Do 2; page 4 You Do 4 | 4 wrapping (stacked choices) | Yes/No stack vertically in Check B; "C" choice wraps under A and B in We Do 2 and You Do 4 | One row of smaller boxes | cosmetic |
| lessons/k-recognise-a-half-of-a-quantity/extra.html | page 2 problem 5 | 4 wrapping | Answer frame breaks badly: a lone box on one line, "and [ ] are" on the next, "not equal." on a third | Put "[ ] and [ ] are not equal." on one line (smaller boxes) or full-width row | cosmetic |
| lessons/k-recognise-a-half-of-an-object-or-a-shape/sheet.html | page 2 I Do 2; page 3 We Do 2 | 4 wrapping (stacked choices) | I Do 2: "equal" and "not equal" stack on two separate lines under Yes/No; We Do 2: "both" wraps under Kim/Max | One row per answer set, smaller boxes | cosmetic |
| lessons/k-recognise-a-half-of-an-object-or-a-shape/extra.html | page 2 problem 7 | 4 wrapping | "Circle True or" then "False." orphaned on the next line | Keep "True or False." together | cosmetic |
| lessons/k-recognise-a-quarter-of-a-quantity/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the smaller number: 19," then "14." orphaned on its own line | Keep "19, 14." together or use choice boxes | cosmetic |
| lessons/k-recognise-a-quarter-of-a-quantity/sheet.html | page 1 Check problem B | 4 wrapping | "Complete. Half of 8" then "is" orphaned on the left of the next line with the box | Put "Half of 8 is [ ]" on one line (smaller font or box) | cosmetic |
| lessons/k-recognise-a-quarter-of-a-quantity/sheet.html | page 1 Check A; page 3 We Do 2 | 4 wrapping (stacked choices) | Yes/No stack vertically in Check A; "C" wraps under A and B in We Do 2 | One row of smaller boxes | cosmetic |
| lessons/k-recognise-a-quarter-of-a-quantity/sheet.html | page 4 You Do problem 2 | 1 count unclear | 12 stars drawn tiny (about 12 px each) in a thin row inside a tall empty panel; hard for K children to count each group | Scale stars up (2-3x) to fill the panel | cosmetic |
| lessons/k-recognise-a-quarter-of-a-quantity/extra.html | page 2 problem 4 | 4 wrapping | Frame "The groups are" / "not [very wide box]." splits across lines; the box is far wider than one word | Keep "The groups are not [ ]." on one line with a normal 2 cm box | cosmetic |
| lessons/k-recognise-a-quarter-of-an-object-or-a-shape/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the smaller number: 16," then "12." orphaned on its own line | Keep "16, 12." together or use choice boxes | cosmetic |
| lessons/k-recognise-a-quarter-of-an-object-or-a-shape/sheet.html | page 3 We Do 1, 2 and You Do 3, 4 | 4 layout (too small) | Shapes drawn tiny (about 45-50 px, labels A/B/C about 8 px) in large panels; the thin dividing lines are hard for K children to judge as equal or not | Scale pictures 2x like page 4 problem 5 | cosmetic |
| lessons/k-recognise-a-quarter-of-an-object-or-a-shape/sheet.html | page 2 I Do 2; page 3 We Do 1, 2 and You Do 4 | 4 wrapping (stacked choices / layout) | "equal" and "not equal" stack on separate lines under Yes/No; picture C wraps under A and B | One row per answer set | cosmetic |
| lessons/k-recognise-and-name-2d-shapes/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the bigger number: 6 or" then "8." orphaned on its own line | Keep "6 or 8." together or use choice boxes | cosmetic |
| lessons/k-recognise-and-name-2d-shapes/sheet.html | page 4 You Do problem 3 | 4 wrapping | Color key sentence breaks with a large gap: "Triangles red. Squares blue. Rectangles green." then "Circles yellow." alone far below | Keep the key as one block (or a 4-chip legend) directly under the swatches | cosmetic |
| lessons/k-recognise-and-name-2d-shapes/sheet.html | page 3 You Do 2; extra page 2 problem 4 | 4 wrapping (stacked choices) | Name choices "rectangle"/"triangle" stack vertically instead of side by side | One row of choice boxes | cosmetic |
| lessons/k-recognise-and-name-3d-shapes/cards.html | page 2 second "cube" card | 3 details don't match / 6 | Card labeled "cube" shows a flat red square (2D), contradicting the lesson's 3D vs flat distinction; it also duplicates the line-drawn "cube" card above | Replace with a 3D cube drawing (or "dice"/"box" object to match the problem pairs) | wrong |
| lessons/k-recognise-and-name-3d-shapes/sheet.html | page 3 We Do 1, You Do 1, You Do 2; extra page 1 problem 3 | 4 layout (too small) | 3D shapes drawn about 40 px with tiny A-D labels in large empty panels; at this size a K child can barely tell a pyramid from a cone (extra 3 A/B/C) or a cube from a cylinder top | Scale the shapes 2-3x to fill the panel, like We Do 3 | cosmetic |
| lessons/k-recognise-and-name-3d-shapes/index.html | slides 02-06 Warm-up problem 3 | 4 layout (too small) | Glass labels A, B, C are about 8 px under small glasses; hard to read from the class | Enlarge glasses and labels | cosmetic |
| lessons/k-recognise-coins/sheet.html | page 1 Check problems A, B, C | 4 wrapping (stacked choices) | All three Check choice pairs (52/25, 5/50, 10/1) stack vertically and touch each other | One row of smaller boxes with a gap | cosmetic |
| lessons/k-recognise-equal-groups/index.html | slides 02-06 Warm-up problem 4 | 4 wrapping | "Circle the smaller number: 12," then "21." orphaned on its own line | Keep "12, 21." together or use choice boxes | cosmetic |
| lessons/k-recognise-equal-groups/index.html | slide 19 I Do 2; slide 20 We Do 1 | 1 count unclear (touching) | Slide 19: the 6 counters in a row on the big plate touch edge to edge; slide 20: the 4 group ovals touch/overlap each other so group borders merge | Add spacing between counters and between group ovals | cosmetic |
| lessons/k-recognise-equal-groups/sheet.html | page 2 I Do 2; page 3 We Do 1; page 4 You Do 2 | 4 wrapping | Frame "[ ] equal groups of [ ]" splits as "[ ] equal" / "groups of [ ]" | Smaller boxes/font so the frame stays on one line (as on extra page 2 problem 8) | cosmetic |
| lessons/k-recognise-equal-groups/extra.html | page 1 problems 2 and 3 | 1 count unclear (touching) | Group ovals stacked so they touch each other; extra 3 apples drawn small (about 20 px) | Add a gap between ovals and enlarge the items | cosmetic |
| lessons/k-recognise-notes-us-dollars-cents/index.html | whole lesson | 6 picture vs words | Folder/lesson slug is "US dollars and cents" but every slide, sheet and extra page shows QR riyal notes ("Recognize notes (QR riyals)") | Confirm which lesson belongs at this URL; either redraw with US bills/cents or rename the slug | misleading |
| lessons/k-recognise-notes-us-dollars-cents/index.html | slides 14-16 Check answers A and C | 4 overlap | Green answer "10" sits directly under the prompt's last line "10." with no gap, so it reads as "10. 10" | Shrink the prompt font or reserve space for the answer line | cosmetic |
| lessons/k-recognise-notes-us-dollars-cents/index.html | slides 11-16 Check problem B | 4 wrapping | "Count in 5s: 5, 10, 15," with the box orphaned on its own line | Keep the box on the same line | cosmetic |
| lessons/k-recognise-notes-us-dollars-cents/index.html | slide 21 We Do 1 | 5 answer boxes / 2 unfinished | "Order the notes. Write the smallest first." shows the 4 notes but no answer boxes or frame (the sheet has 4 boxes) | Add the "[ ], [ ], [ ], [ ]" frame under the notes | cosmetic |
| lessons/k-recognise-notes-us-dollars-cents/extra.html | page 2 problem 7 | 6 picture vs words | Notes are labeled "Tiny" and "Mo" but the words never mention Mo, and the claim is about notes in general ("2 QR 5 notes ... 1 QR 10 note") | Drop the owner labels or add Mo to the sentence | cosmetic |
| lessons/k-recognise-notes-us-dollars-cents/extra.html | page 1 problems 1 and 2; sheet page 2 I Do 1 and 2 | 4 wrapping | Frames split over 2-3 lines in large font: "2 QR 5 notes are / the same as 1 / QR [ ] note.", "This is a / QR [ ] note.", "There are [ ] / QR 5 notes." | Smaller frame font so each sentence fits one or two clean lines | cosmetic |
| lessons/k-recognise-notes-us-dollars-cents/sheet.html | page 1 Check A and C | 4 wrapping (stacked choices) | 5/10 and 50/10 choice boxes stack vertically and touch | One row with a gap | cosmetic |

### Reviewer G

| File | Where | Fault | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/k-subtraction-take-away-how-many-left/index.html | slides 02-06 Warm-up problem 2 | 4 wrapping | "Circle the smaller number: 16" wraps, leaving "or 13." orphaned on line 2 | Keep "16 or 13." together (nowrap) | cosmetic |
| lessons/k-subtraction-take-away-how-many-left/index.html | slides 02-06 Warm-up problem 4 | 4 overlapping | Small "Part-whole" tag is drawn over "5." at the end of "One part is 5." | Reserve right padding for the tag or move it above the text | cosmetic |
| lessons/k-subtraction-take-away-how-many-left/index.html | slides 18, 19, 20, 22, 23 | 5 answer boxes too small | Answer boxes in "__ - [ ] = [ ]" are tiny (about half the text height wide), much smaller than the question text | Scale the sentence and boxes to match the slide text size | cosmetic |
| lessons/k-subtraction-take-away-how-many-left/extra.html | page 2 problem 5 | 4 wrapping | Ron's number sentence "3 - 7 = 4" is split across lines ("Ron writes 3 / - 7 = 4.") | Keep the number sentence on one line (nowrap) | cosmetic |
| lessons/k-systematic-number-bonds-within-10/index.html | slides 02-06 Warm-up problems 3 and 4 | 4 wrapping / overlapping | P3 "Circle the smaller number: 8," wraps leaving "5." alone; P4 "What comes before 7? [ ], 7," wraps leaving "8" alone and the "1 less" tag crowds the end of the line | Keep the number list on one line; reserve space for the tag | cosmetic |
| lessons/k-systematic-number-bonds-within-10/sheet.html | page 2 I Do 2; page 3 We Do 1; page 4 Exit ticket 1 | 5 answer boxes too small | Bond boxes [ ]+[ ]=[ ] are about 45-55 px (exit ticket about 30 px) on a 794 px page, well under 2.0 cm; on We Do 1 and Exit 1 the two rows of boxes touch each other | Draw each box at least 2.0 cm and leave a gap between rows | misleading |
| lessons/k-systematic-number-bonds-within-10/extra.html | page 2 problem 3 | 5 answer boxes too small | Same stacked touching boxes for the last 2 bonds to 6, about 57 px | Bigger boxes with a gap between the rows | cosmetic |
| lessons/k-systematic-number-bonds-within-10/extra.html | page 1 problem 1; page 2 problem 4 | 2 unfinished / 6 mismatch | Rows of plain empty circles (3 and 5) with no instruction; nothing says to color them, so the picture looks unfinished and does not relate to "Has Tiny found them all?" / "Find the missing bond" | Pre-color counters showing the bonds, or add "Color the counters" | misleading |
| lessons/k-tell-the-time-to-the-half-hour/index.html | slides 02-06 Warm-up problems 2 and 3 | 4 wrapping / overlapping | P2 "Position" tag overlaps the end of "...or a half" and "turn?" wraps; P3 "Circle the bigger number: 9 or" leaves "4." orphaned | Reserve space for the tag; keep "9 or 4." together | cosmetic |
| lessons/k-tell-the-time-to-the-half-hour/index.html | slides 11-16 Check A, slide 20 We Do 1 | 4 overlapping | On the clocks with minute ticks, the numerals 10, 11, 12, 1, 2 sit on top of the tick marks (ticks run through the digits) | Pull the numerals inward or shorten the ticks | cosmetic |
| lessons/k-tell-the-time-to-the-half-hour/sheet.html | page 2 I Do 1; page 3 I Do 2, We Do 1, We Do 2 | 4 picture too small | Clocks are only about 70-90 px across while the answer text is huge; numerals and hands hard to read, the half-past hour hand position (the point of the lesson) is barely visible | Draw the clocks at least 4-5 cm wide; shrink the sentence | misleading |
| lessons/k-tell-the-time-to-the-half-hour/extra.html | page 2 problem 7 | 5 answer space too small | "Draw the hands. Show half past 11." on a clock about 90 px wide; too small for a Kindergarten child to draw two hands | Make the drawing clock at least 5 cm (as on sheet page 3 problem 3) | misleading |
| lessons/k-tell-the-time-to-the-half-hour/sheet.html | page 3 We Do 2; page 4 You Do 1 | 4 wrapping | "It is half / past [ ]." split across two lines in the half-width cells | Smaller font or full-width cell | cosmetic |
| lessons/k-tell-the-time-to-the-half-hour/extra.html | page 1 problem 2 | 4 overlapping | Half past 6: hour hand lies almost on top of the minute hand, so the short hand is hard to see | Thinner minute hand or offset color/length so both are visible | cosmetic |
| lessons/k-tell-the-time-to-the-hour/index.html | slides 02-06 Warm-up problems 2 and 3 | 4 overlapping | "Shape" tag is drawn over the end of "square"; "Place value" tag is drawn over "the" in "Write the" | Reserve right padding for the tags | cosmetic |
| lessons/k-tell-the-time-to-the-hour/index.html | slide 16 Check answers C | 4 overlapping | Revealed answer "breakfast" sits directly under "lunch?" with no gap, reads as one block of text | Shrink the question text or move the answer lower | cosmetic |
| lessons/k-tell-the-time-to-the-hour/index.html | slide 20 We Do 1 | 4 overlapping | Clock numerals 10, 11, 12, 1, 2 sit on top of the minute ticks | Pull numerals inward | cosmetic |
| lessons/k-tell-the-time-to-the-hour/sheet.html | page 1 Check B and C | 4 stacked choice boxes | "blue hand / black hand" and "breakfast / lunch" choice boxes stack vertically; Check B clock is only about 80 px wide | Put choices side by side; enlarge the clock | cosmetic |
| lessons/k-tell-the-time-to-the-hour/sheet.html | page 3 I Do 2; page 4 Exit ticket 1 | 5 answer space too small / 4 picture too small | "Draw the hands. Show 10 o'clock." clock is about 100 px; exit-ticket clock about 75 px, too small to read or draw on | Draw clocks at least 4-5 cm wide | misleading |
| lessons/k-tell-the-time-to-the-hour/sheet.html | page 3 We Do 2; page 4 You Do 1 | 4 wrapping | "It is [ ] / o'clock." breaks so "o'clock." sits alone on the next line | Smaller font or full-width cell | cosmetic |
| lessons/k-tell-the-time-to-the-hour/extra.html | page 2 problems 4 and 6 | 4 picture too small | Clocks A/B and Kay/Ben are about 60 px across; numerals unreadable at print size | Enlarge clocks to at least 4 cm | misleading |
| lessons/k-tell-the-time-to-the-hour/extra.html | page 2 problem 4 clock B | 3 details | 12 o'clock drawn with the hour hand fully hidden under the minute hand, so only one hand is visible | Offset/outline the hands so both show | cosmetic |
| lessons/k-tens-to-100/index.html | slides 02-06 Warm-up problem 3 | 4 wrapping | "Circle the bigger number: 36" wraps, leaving "or 63." on its own line | Keep "36 or 63." together | cosmetic |
| lessons/k-tens-to-100/index.html | slide 22 We Do 3 | 4 clipped / overlapping | Base-10 rods in the "Base 10" column run past the right cell border into the "Number" column | Scale the rods to fit inside the cell | cosmetic |
| lessons/k-tens-to-100/sheet.html | page 4 You Do 1 | 1 unclear count | "How many apples?" three trays of 10 apples drawn very small (each apple about 10 px) in a big empty cell; hard to count at print size | Enlarge the trays to fill the cell | cosmetic |
| lessons/k-tens-to-100/sheet.html, extra.html | sheet page 3 We Do 1, page 4 You Do 1 and Exit 1; extra page 1 problems 1, 2; page 2 problems 4, 5 | 4 wrapping | Answer sentences break into 3 lines in half-width cells ("[ ] tens / and 5 / is [ ]."; "There are [ ] / tens. This is / equal to [ ]."; "There are [ ] / sweets.") | Smaller sentence font or full-width cells | cosmetic |
| lessons/k-the-number-line/sheet.html | page 1 Check B and C | 4 wrapping | "1 more / than 8 / is [ ]" and "1 less than / 3 / is [ ]" break over three lines in narrow cells, with the number orphaned | Widen the cells or shrink the text so the phrase stays on one line | cosmetic |
| lessons/k-the-number-line-to-100/index.html | slides 02-06 Warm-up problems 1, 2, 3 | 4 overlapping / wrapping | "Number bonds to 10" tag is drawn over "many more"; "Add more" tag over "How"; P2 "Circle the bigger number: 18" leaves "or 12." orphaned | Reserve space for tags; keep "18 or 12." together | cosmetic |
| lessons/k-the-number-line-to-100/sheet.html | page 1 Check C | 5 answer box too small | Number line 26-29 is tiny and its answer box is about 38 px wide | Enlarge the line and make the box at least 2.0 cm | misleading |
| lessons/k-the-number-line-to-100/sheet.html | page 4 You Do 3 | 2 unfinished | "Complete the number line" 63-73: ticks 66, 68, 69 and 71 have neither a number nor a box, while 67, 70, 72 have boxes; looks half-drawn and the child cannot "complete" the blank ticks | Give every unlabeled tick a box, or label the ticks that are not asked | misleading |
| lessons/k-the-number-line-to-20/index.html, sheet.html | slide 21 We Do 1; sheet page 3 We Do 1 | 2 unfinished / 6 mismatch | "Write the missing numbers" on 10-20: only 13 and 17 have boxes; ticks 12, 14, 16 and 18 are left with no number and no box, so the line looks half-labeled and it is unclear which numbers to write | Put a box under every unlabeled tick (or label 12, 14, 16, 18) | misleading |
| lessons/k-the-number-line-to-20/index.html | slides 11-13 Check C | 5 missing answer box | "Write seventeen." has no answer box on the slide (sheet has one) | Add a box under the prompt | cosmetic |
| lessons/k-the-number-line-to-20/sheet.html | page 1 Check A and B | 4 stacked choice boxes / wrapping | Choices 16 / 61 stack vertically; "1 less than / 13 / is [ ]" wraps over three lines | Put choices side by side; keep the phrase together | cosmetic |
| lessons/k-the-number-line-to-50/index.html | slides 11-16 Check A and B | 4 wrapping | "36, 37, 38, [ ] / : 39 or 40?" and "0, 10, 20, [ ] : / 21 or 30?" wrap so a line starts with a bare colon or the colon is stranded | Reword as "Circle 39 or 40" on its own line, or keep together | cosmetic |
| lessons/k-the-number-line-to-50/sheet.html | page 1 Check A, B, C | 4 stacked choice boxes | Choices 39/40, 21/30, 26/28 stack vertically | Put the two choices side by side | cosmetic |
| lessons/k-the-number-line-to-50/extra.html | page 1 problems 1, 2, 3 | 5 answer boxes too small | Arrow-label answer boxes are about 60 x 30 px and the number lines are small (half page width) | Widen the lines to full width and make boxes at least 2.0 cm | misleading |
| lessons/k-understand-10/index.html | slide 10 Warm-up answers problem 4 | 4 overlapping | Revealed answer "= the rectangle (in the middle)" wraps and is printed on top of the circle/rectangle/triangle picture | Put the answer below the shapes or shorten it to "= the rectangle" | cosmetic |
| lessons/k-understand-10/index.html | slides 02-06 Warm-up problems 2 and 3 | 4 wrapping | "Circle the greater number: 6" leaves "or 9." orphaned; "6 - 2 =" answer box drops alone onto the next line above the apples | Keep "6 or 9." together; keep the box on the sentence line | cosmetic |
| lessons/k-understand-10/sheet.html, extra.html | sheet page 2 I Do 1; extra page 2 problem 5 | 4 wrapping / stacked choices | "There / are [ ]." splits after one word; extra problem 5 choices A, B / C stack onto two lines | Smaller font or wider cell; one row of choices | cosmetic |
| lessons/k-understand-11-12-and-13/index.html | slides 02-06 Warm-up problems 1, 3, 4 | 4 overlapping | "Subtract within 5" tag is printed right on top of "5 - 2 =" (the sum itself is hard to read); "Number bonds" tag over "is 5."; "Difference" tag over "The" | Reserve right padding for the tags or move them above the text | misleading |
| lessons/k-understand-11-12-and-13/extra.html | page 1 problem 2 | 4 wrapping / 5 box mismatch | "[ ] ten [ ] ones" wraps so the first box sits alone, the second box sits after "ten", and "ones" is left with no box; the labels no longer match the boxes | Keep "[ ] ten [ ] ones" on one line, or stack "tens [ ]" / "ones [ ]" as labeled rows | misleading |
| lessons/k-understand-11-12-and-13/sheet.html | page 2 I Do 1, page 3 We Do 1 and 2, page 4 Exit 1 | 4 wrapping | Sentences break into 3 lines in half cells ("11 has [ ] / ten and [ ] / one."; "1 ten and [ ] / ones. There / are [ ]."), splitting the phrase from its box | Smaller sentence font or full-width cells | cosmetic |
| lessons/k-understand-11-12-and-13/sheet.html | page 4 You Do 2 | 4 stacked choice boxes | Choices 31, 13 / 103 wrap onto two lines | One row of choices | cosmetic |
| lessons/k-understand-14-15-and-16/index.html | slides 02-06 Warm-up problem 3 | 4 overlapping | "Subtract" tag is drawn over the "=" of "7 - 3 =", and the answer box drops to its own line | Reserve space for the tag; keep the box on the line | cosmetic |
| lessons/k-understand-14-15-and-16/index.html | slide 16 Check answers C | 4 overlapping | Revealed answer "2" is jammed against the two red cubes (touches the first cube) | Place the answer lower, clear of the picture | cosmetic |
| lessons/k-understand-14-15-and-16/extra.html | page 1 problem 1 | 4 wrapping / 5 box mismatch | "[ ] ten [ ] ones" wraps: first box alone, "ten [ ]", then "ones" with no box; boxes do not line up with their labels | Keep on one line or use labeled rows | misleading |
| lessons/k-understand-14-15-and-16/extra.html | page 2 problem 5 | 4 picture too small | Choices A (part-whole) and B (rod + 6 cubes) are drawn about 60 px tall; digits in the part-whole circles and the ones cubes are hard to read at print size | Enlarge the three pictures to fill the cell | cosmetic |
| lessons/k-understand-14-15-and-16/sheet.html, extra.html | sheet page 2 I Do 1; extra page 1 problem 2; extra page 2 problems 3, 4 | 4 wrapping / stacked choices | "14 is made of 1 / full ten / and [ ] ones."; "15 is 10 / and [ ]."; choices 51, 15 / 105 stack | Smaller font or full-width cells; one row of choices | cosmetic |
| lessons/k-understand-17-18-and-19/index.html | slides 02-06 Warm-up problem 3 | 4 overlapping | "Mass" tag overlaps the end of "the book or" | Reserve right padding for the tag | cosmetic |
| lessons/k-understand-17-18-and-19/sheet.html | page 1 Check section | 4 layout | Check C is printed first (full width) above A and B, so the order reads C, A, B | Place A and B before C | cosmetic |
| lessons/k-understand-17-18-and-19/sheet.html | page 1 Check A; page 3 We Do 2 | 1 unclear count | Check A ten frames are about 70 px wide (counters about 10 px); We Do 2 string of 18 beads has beads about 10 px across, the 8 white beads are very hard to count at print size | Enlarge the frames and the bead string to full cell width | misleading |
| lessons/k-understand-17-18-and-19/extra.html | page 1 problem 3; page 2 problem 5 | 4 stacked choices / wrapping | Choices a) 71, b) 17 / c) 107 stack; "It / shows [ ]." splits after one word | One row of choices; keep the sentence together | cosmetic |

<!-- H-START -->
### Reviewer H (finishing pass)

Lessons not covered by Reviewers A to G. Every slide except the title, every sheet, extra and cards page viewed by eye at 1366 x 768 with all answers shown. Faults already logged as global or shared (warm-up topic tags, plain-text choices on slides) are still listed once per lesson here because Reviewers A to G did the same.

| File | Where | Fault | What is wrong | Suggested fix | Severity |
|---|---|---|---|---|---|
| lessons/k-compose-shapes-from-smaller-shapes/index.html | slide 06 Let's learn picture | 3 details don't match | Picture reads "triangle + triangle + square": the second sign is "+" where it should be "=", so it looks like 3 shapes are added | Change the second "+" to "=" | misleading |
| lessons/k-compose-shapes-from-smaller-shapes/sheet.html, index.html | sheet page 4 You Do 1; slides 13-14 | 6 picture not matching words | "Circle the shape the 2 rectangles make" (key square, "one rectangle on top of the other"), but the 2 rectangles are drawn side by side, which makes a long rectangle | Draw them stacked, or show the joined outline | misleading |
| lessons/k-compose-shapes-from-smaller-shapes/index.html | slide 20 Extra Practice 5 | 4 cut off | Choices "True False" are pushed to the bottom edge of the slide as plain text and are cut off and covered by the answer pill | Give the choices boxes inside the slide, above the answer pill | misleading |
| lessons/k-compose-shapes-from-smaller-shapes/index.html, sheet.html, extra.html | slides 08, 10, 16, 21, 22; matching sheet and extra pictures | 2 lines stop short | Dashed dividers stop short of the outline (gaps at the top and bottom edges and at the corners) | Run the dashes edge to edge and corner to corner | cosmetic |
| lessons/k-compose-shapes-from-smaller-shapes/index.html | slides 02-06 Warm-up 2 and 4 | 4 wrapping / overlapping | "Circle the smaller number: 19 / or 14." wraps; "Place value" tag overlaps "more." | Keep "19 or 14." together; reserve room for the tag | cosmetic |
| lessons/k-compose-shapes-from-smaller-shapes/sheet.html | page 1 Warm-up 1; page 3 We Do 1 | 5 missing answer box / 4 stacked choices | "5 - 1 =" has no answer box (grid only); choices "rectangle / triangle" stack | Add a 2 cm box; one row of choices | cosmetic |
| lessons/k-count-backwards-within-10/index.html | slide 18 Extra Practice 3 | 4 choices run together | Choices print as plain text "10 8 7" with no boxes, so "10 8" can read as 108 | Put each choice in its own box (as on extra.html) | misleading |
| lessons/k-count-backwards-within-10/index.html | slides 12, 16, 20 | 4 choices as plain text | "True False" shown as plain run-on text, no boxes | Render as choice boxes | cosmetic |
| lessons/k-count-backwards-within-10/index.html | slides 02-06 Warm-up 4 | 4 overlapping | "Addition" tag overlaps "How" | Reserve room for the tag | cosmetic |
| lessons/k-count-backwards-within-10/sheet.html | page 2 I Do 1 | 1 hard to count | Cube towers 5, 4, 3, 2, 1 are drawn with cubes about 18 px tall, much smaller than the slide | Draw the towers at slide scale | cosmetic |
| lessons/k-count-by-making-groups-of-tens/sheet.html | page 3 I Do 2 and We Do 2; page 4 You Do 2 and Exit 1 | 1 hard to count | Frogs (about 18 px), balls (about 10 px, 41 of them) and crayons (about 6 px wide) are far smaller than on the slides, so circling and counting groups of ten is hard | Draw the objects at slide scale with gaps between groups | misleading |
| lessons/k-count-by-making-groups-of-tens/index.html | slide 15 Exit 1 | 1 hard to count | The 34 crayons are about 6 px wide in a small card, hard to count from the board | Enlarge the crayons | cosmetic |
| lessons/k-count-by-making-groups-of-tens/sheet.html, extra.html | sheet page 3 We Do 1, 2; page 4 You Do 2; extra problems 1, 2, 4, 5 | 4 wrapping | "[ ] in / total" splits, with "total" alone on a new line in very large type | Smaller font or keep "in total" together | cosmetic |
| lessons/k-count-by-making-groups-of-tens/index.html, sheet.html | slides 02-06 Warm-up 3; sheet page 1 Warm-up 3 | 1 too small / 2 unfinished | Cup and book balance is about 85 px wide; the pans float apart from the beam ends | Enlarge; hang the pans from the beam ends | cosmetic |
| lessons/k-count-by-making-groups-of-tens/sheet.html | page 1 Warm-up 4; Check | 5 missing answer box / 4 layout | "5 - 2 =" has no answer box; Check order prints B first, then A and C | Add a 2 cm box; order A, B, C | cosmetic |
| lessons/k-count-by-making-groups-of-tens/index.html | slides 11, 18, 21 | 4 choices as plain text | "a) 207 b) 27 c) 72", "a) Kim b) Max c) the same" and "True False" shown as plain text, no boxes (sheet has boxes; extra problems 3 and 6 stack the choices 2 + 1) | Render as one row of choice boxes | cosmetic |
| lessons/k-count-from-20-to-50/index.html | slides 12 We Do 4 and 23 Extra Practice 8 | 6 answer box not matching words | Ron counts back from 43; the answer box is labeled "After 40: [ ]", but the lesson teaches "after = 1 more" (41, Ron's wrong number), while the key wants 39 | Label the box "Counting back, after 40 comes: [ ]" or "Before 40: [ ]" | misleading |
| lessons/k-count-from-20-to-50/index.html | slides 02-06 Warm-up 3 | 4 overlapping | "Compare groups" tag overlaps "fewer" | Reserve room for the tag | cosmetic |
| lessons/k-count-from-20-to-50/index.html, sheet.html | slides 09, 10, 21 (plain text "49 29 19 39", "14 41 40", "Yes No"); sheet page 3 We Do 1, 2 | 4 choices as plain text / stacked | Slide choices have no boxes; sheet choices stack 2 + 2 and 2 + 1 | One row of choice boxes | cosmetic |
| lessons/k-count-from-50-to-100/sheet.html, index.html | sheet page 3 You Do 1, page 4 You Do 2; slides 14-15 | 6 picture not matching words | "Ron counts forwards from 50. Write the next 3 numbers" but the track already prints 50, 51, 52 and the key is 53, 54, 55 (the next 3 after 50 are 51, 52, 53). Same for "Kim counts backwards from 85" (track 85, 84, 83, key 82, 81, 80) | Print only the start number, or reword to "Write the next 3 numbers on the track" | misleading |
| lessons/k-count-from-50-to-100/index.html | slide 22 Extra Practice 6 | 4 overlapping | "After 79 comes [ ]" line is covered by the answer pill ("After 79 co"); "True False" plain text | Move the answer pill clear of the sentence; boxed choices | cosmetic |
| lessons/k-count-from-50-to-100/index.html, sheet.html, extra.html | slides 10, 11, 19 (plain text "58 99 17 80 70 85 76 64", "17 70", "50 59 16 84 48 60 56 100"); sheet page 3 We Do 1; extra problem 3 | 4 choices as plain text / stacked | Slide choices have no boxes; sheet and extra stack 8 choices in a 2 x 4 column | Boxed choices in one or two even rows | cosmetic |
| lessons/k-count-from-50-to-100/index.html | slides 02-06 Warm-up 3; slide 04 Check A | 4 wrapping | "Circle the bigger number: 14 / or 19." and "43: 43, 44, 45, / [ ]" wrap | Keep the end of the line together | cosmetic |
| lessons/k-count-in-10s/index.html | slides 10 We Do 3 and 19 Extra Practice 6 | 4 choices run together | Choices print as plain text "12 40 30 28 20 45 10 0", so the last two ("10 0", both answers) read as 100 | Put each choice in its own box | misleading |
| lessons/k-count-in-10s/index.html | slides 17 and 20 Extra Practice 4, 7 | 4 overlapping / cut off | "Tom has [ ] balloons." and "There are [ ] counters." sit at the slide's bottom edge under the answer pill (only "T" and "There are [ ] counters" show, half covered) | Leave room for the sentence above the answer pill | cosmetic |
| lessons/k-count-in-10s/index.html | slides 04-05 Check C; slides 16, 17, 18 | 4 layout / choices as plain text | Check C reads "10, 20, 30, [ ] / : 31 or 40?" with the colon starting a line; choices "41 50 60", "Yes No" are plain text | Boxed choices on their own line | cosmetic |
| lessons/k-count-in-10s/sheet.html | page 3 You Do 1 | 1 hard to count | Muffins in the trays are about 10 px across | Enlarge the trays | cosmetic |
| lessons/k-count-in-2s/index.html, sheet.html, extra.html | slide 08 I Do 2, slide 19 Extra Practice 4; sheet page 2 I Do 2; extra problem 4 | 3 arrowheads | Each +2 hop's arrowhead touches the start of the next hop, so the hops run together (Tim's hop rule: a gap between hops) | Stop each arc just short of the tick, leave a gap before the next arc | cosmetic |
| lessons/k-count-in-2s/index.html | slide 18 Extra Practice 3 | 4 cut off / overlapping | "There are [ ] shoes altogether." is cut off by the answer pill (only the tops of the letters show) | Leave room for the sentence above the answer pill | cosmetic |
| lessons/k-count-in-2s/sheet.html | page 3 We Do 1, You Do 1 | 1 hard to count | Socks (about 12 px) and faces (about 30 px) are much smaller than on the slides; on page 4 You Do 2 the bike wheels are fine | Enlarge the pairs to slide scale | cosmetic |
| lessons/k-count-in-2s/index.html | slides 02-03 Warm-up 3 | 4 wrapping | "Circle the smaller number: 31 / or 13." wraps | Keep "31 or 13." together | cosmetic |
| lessons/k-count-in-5s/index.html, sheet.html, extra.html | slides 04-05 Check A, 06, 07, 20; sheet page 1 Check A, page 2 I Do 1, page 3 You Do 1; extra problem 6 | 3 details don't match (hands) | Every "5 fingers" hand draws the thumb as a short stub tucked low across the palm edge, so the open hand reads as 4 fingers (the guide even warns "Watch for writing 4, missing the thumb"). All hands are one light tone | Draw the 5 hand fully open with the thumb clearly out to the side; mix light, brown and dark brown tones (see Hands) | misleading |
| lessons/k-count-in-5s/index.html | slides 08, 16, 20, 21 | 5 answer box missing | "____ altogether" uses a short blank line instead of an answer box (the sheet has a box) | Use a 2 cm answer box | cosmetic |
| lessons/k-count-in-5s/index.html | slides 11, 15, 18 | 4 choices as plain text | "True False" and "a) 23 b) 30 c) 34" shown as plain text, no boxes | Boxed choices | cosmetic |
| lessons/k-count-in-5s/sheet.html | page 3 You Do 1 | 1 hard to count | The 4 hands are about 50 px tall, fingers about 6 px wide | Enlarge to the I Do size | cosmetic |
| lessons/k-count-in-coins/index.html | slides 07 I Do 1, 08 We Do 1, 15 Extra Practice 2 | 4 cut off / overlapping | The "____ dirhams" answer line sits under the answer pill and is cut off ("dirha", "dirhams" half hidden); the slide has no answer box, only a blank line | Use an answer box above the pill | cosmetic |
| lessons/k-count-in-coins/index.html | slides 09, 16, 17, 18 | 4 choices as plain text | "3 dirhams 5 dirhams", "20 dirhams 15 dirhams", "10 dirhams 4 dirhams" and "Yes No" run together as plain text; "10 dirhams 4 dirhams" can read as one amount | Boxed choices (as on the sheet) | misleading |
| lessons/k-count-in-coins/index.html, sheet.html | slides 04-05 Check A, B; sheet page 1 Check A, B | 4 layout / stacked choices | "10, 20, 30, [ ] / : 31 or 40?" starts a line with a colon; on the sheet the 2 choices stack vertically | Put the choices on their own line in one row | cosmetic |
| lessons/k-count-in-coins/index.html, sheet.html, extra.html | all coin pictures | 3 details don't match | 1 dh, 5 dh and 10 dh coins are the same plain grey circle; only the label tells them apart (on extra problem 3 and slide 18 the 1 dh coins are drawn the same size as 5 dh) | Use distinct coin sizes or colors that match real dirham coins | cosmetic |
| lessons/k-heavier-and-lighter/index.html | slides 17 Extra Practice 1 and 20 Extra Practice 4 | 4 overlapping | With the answer shown, the pill covers the second scale's "B" label, so only "A" is labeled; the choices "A B" are plain text under the pill | Keep the pill clear of the picture labels; boxed choices | cosmetic |
| lessons/k-heavier-and-lighter/index.html | slides 09, 11, 12, 13, 18, 19, 21, 22, 23 | 4 choices as plain text / overlapping | Choices run together as plain text ("the same not the same", "heavy light large small", "can melon"); on slides 11, 12, 18, 23 "True False" sits under the answer pill and is cut off | Boxed choices above the answer pill | cosmetic |
| lessons/k-heavier-and-lighter/index.html, sheet.html, extra.html | all balance scale pictures | 3 details don't match | Objects stand on the beam above the pans, not in the pans (same fault as the assessment scales) | Put the objects in the pans | cosmetic |
| lessons/k-heavier-and-lighter/sheet.html, extra.html | sheet page 2 I Do 1-3, page 4 You Do 4 and Exit 1; extra problems 1, 3, 4, 5 | 1 too small | Scale pictures are about 120-150 px wide (car about 30 px, pencil about 25 px) in large cells, so the tilt is hard to see; extra problems 1 and 4 have large empty areas | Draw the scales at full cell width | cosmetic |
| lessons/k-heavier-and-lighter/sheet.html | page 4 You Do 3, You Do 4 | 4 stacked choices / wrapping | "the same / not the same" stack; "The car is [heavier] / [lighter] than the ball." splits the 2 choices over 2 lines | One row of choices after the sentence start | cosmetic |
| lessons/k-hours-minutes-and-seconds/index.html, extra.html | slide 19 Extra Practice 4; extra problem 4 | 4 cut off | The "m" and "s" labels under "00 : 12" sit on the bottom edge of the display window and are cut in half | Move the labels up inside the window, or below it | cosmetic |
| lessons/k-hours-minutes-and-seconds/index.html | slides 07-11, 15, 17, 18, 20, 21 | 4 choices as plain text | "seconds minutes hours", "1 minute 1 hour", "True False", "Ali Sara Omar" are plain run-on text, no boxes; "1 minute 1 hour" reads as one phrase | Boxed choices | misleading |
| lessons/k-hours-minutes-and-seconds/index.html | slides 12 and 16 | 4 overlapping | The choices line "Ali Sara" is covered by the answer pill (only "Ali" shows) | Boxed choices above the pill | cosmetic |
| lessons/k-hours-minutes-and-seconds/sheet.html, extra.html | sheet pages 1-4 (Check A, C; I Do 1, 2; We Do 1, 2; You Do 1, 2); extra problems 2, 3 | 4 stacked choices | Choices "seconds / minutes / hours", "1 minute / 1 hour", "lunch / breakfast" stack in a column with the boxes touching | One row of separate boxes | cosmetic |
| lessons/k-introduce-parts-and-wholes/index.html, extra.html | slide 21 Extra Practice 6; extra page 2 problem 6 | 6 picture not matching words | "All 6 balls went in the hoop" (answer 6 and 0) shows only 1 hoop, with no "out of the hoop" place, so there is no picture of the 0 part. The slide's guide note talks about "7 red and 2 yellow is 9", which belongs to Extra Practice 5 | Draw an empty "out" area next to the hoop (as in the 7 apples / 0 pears problem); fix the guide note | misleading |
| lessons/k-introduce-parts-and-wholes/index.html | slide 15 Exit 1 | 4 overlapping / too small | The answer pill covers "Then tick: I can do this ..."; the birds are about 15 px | Move the pill; enlarge the birds | cosmetic |
| lessons/k-introduce-parts-and-wholes/index.html | slides 02-03 Warm-up 3; slide 20 | 4 wrapping / choices as plain text | "Circle the greater number: 6, / 9." wraps; "Yes No" plain text | Keep "6 or 9" together; boxed choices | cosmetic |
| lessons/k-introduce-parts-and-wholes/index.html, sheet.html | slides 09-12, 16, 17; sheet page 3 We Do 1, 2 | 1 too small | Bean bags, fruit, children, dogs and cat inside the hoops are about 12-20 px on the slides (frogs and birds the same), hard to count from the board | Enlarge the objects inside the hoops | cosmetic |
| lessons/k-less-than-greater-than-equal-to/index.html | answer pills on slides 09, 10, 11, 12, 14, 15, 16, 19, 23 | 3 answer not matching (broken sign) | The answer shows the raw code instead of the sign: "Answer: 7 &lt; 9", "4 &gt; 3", "0 &lt; 3 · 9 &lt; 10", "5 &gt; 2"; You Do answers "5 &gt; 3", "8 &gt; 2". In a lesson about the signs, the key never shows < or > | Decode the HTML entities in the answer text | wrong |
| lessons/k-less-than-greater-than-equal-to/index.html | slide 05 Check A answer | 4 overlapping | "the 1st tower (5 cubes)" is printed on top of the green and yellow towers | Put the answer below the picture | cosmetic |
| lessons/k-less-than-greater-than-equal-to/index.html | slides 07, 18, 20 | 4 overlapping / choices as plain text | "2 is less than greater tha[n equal to]" and "True F[alse]" are plain text cut off by the answer pill | Boxed choices above the pill | cosmetic |
| lessons/k-less-than-greater-than-equal-to/sheet.html, extra.html | sheet page 2 I Do 1; extra problem 3 | 4 wrapping / stacked choices | "2 is [less than] / [greater than] 3." splits the choices over 2 lines; on extra problem 3 the "equal to" box is followed by "4." alone on a third line | One row of choices; keep the sentence together | cosmetic |
| lessons/k-less-than-greater-than-equal-to/sheet.html | page 3 We Do 1 | 1 too small | Ten frames for 7 and 9 are about 130 px wide (counters about 12 px), much smaller than on the slide, in a tall empty cell | Enlarge to the cell width | cosmetic |
| lessons/k-less-than-greater-than-equal-to/index.html, extra.html | slide 21 Extra Practice 6; extra problem 6 | 4 choices as plain text | "3 7 9 6" as plain text on the slide (boxed on extra) | Boxed choices | cosmetic |
| lessons/k-make-arrays/index.html | slides 07, 08, 16, 17 | 4 overlapping | The answer pill covers the sentences "There are [ ] rows of [ ]. There are [ ] altogether." (only "There are [" shows) | Keep the sentence frames above the pill | cosmetic |
| lessons/k-make-arrays/index.html | slides 09, 16, 17, 18, 19 | 5 answer box missing | Slides use short blank lines ("____ columns", "____ rows") where the sheet has answer boxes; slide 19 shows a lone line with no label | Use the same answer boxes as the sheet | cosmetic |
| lessons/k-make-arrays/sheet.html, extra.html | sheet page 3 I Do 2; extra problems 2, 3, 4 | 4 wrapping | "There are [ ] columns / of [ ]." and "[ ] rows / of 10" split over 2 or 3 lines in very large type | Smaller font so each sentence stays on one line | cosmetic |
| lessons/k-make-arrays/extra.html | page 1 problem 1, page 2 problem 5 | 2 too little room | The drawing box for "Draw the array" (10 birds; 3 rows of 2) is about 290 x 145 px inside a much taller empty cell | Make the drawing box fill the cell | cosmetic |
| lessons/k-make-doubles/index.html, sheet.html | slides 04-05 Check C "Count the fingers" (answer 7); slide 07 I Do 1; sheet page 1 Check C, page 2 I Do 1, page 4 You Do 1 | 3 details don't match (hands) | Hands have no thumb: 5 identical finger rods, with the folded fingers drawn as short round stubs standing above the palm, so a child counting bumps can count 5 per hand. "3" is shown with the 3 fingers on the left side of one hand and the right side of the other (not Tim's index, middle, ring order). All one light tone | Redraw with Tim's hand set (palm out, folded fingers under the thumb, finger order 1 to 5, mixed tones) | misleading |
| lessons/k-make-doubles/index.html | slide 18 Extra Practice 4 | 5 answer box not matching words | "Write the same number in both boxes" but the slide has a blank line "____" and only 1 box ("____ + [ ] = 8"); the extra sheet has 2 boxes | Use 2 equal answer boxes | misleading |
| lessons/k-make-doubles/sheet.html, index.html | sheet page 4 You Do 1 and Exit 1; slide 14 Exit | 6 picture gives the answer | "Make the same again. Complete." but the doubled group is already drawn (2 hands showing 2 and 2; 2 rings of 2 stars), so the child only counts | Leave the second group empty (dashed outline) for the child to draw | misleading |
| lessons/k-make-doubles/index.html | slides 10, 16, 22 | 4 overlapping / answer box | The answer pill covers "____ and [ ]" (slides 10, 22, which also have no Yes/No choice boxes) and "Double 3 is [ ]" (slide 16) | Boxed choices and sentence above the pill | cosmetic |
| lessons/k-make-doubles/sheet.html, extra.html | sheet page 3 We Do 1; page 4 You Do 1; extra problems 1, 2 | 1 too small / 4 wrapping | We Do ten frames are about 160 px wide (counters about 20 px); You Do hands about 45 px; "Double 4 / is [ ]." splits over 2 lines | Enlarge the pictures; keep the sentence on one line | cosmetic |
| lessons/k-make-doubles/index.html | slides 02-03 Warm-up 3, 4; slide 11, 21 | 4 wrapping / overlapping / plain choices | "14, / 19." wraps; "Count to 100" tag overlaps "48,"; "True False" plain text | Keep together; move tag; boxed choices | cosmetic |
| lessons/k-order-objects-and-numbers/index.html | slides 08, 10, 14, 17 | 5 answer boxes not matching | The 3 answer places read "____ , [ ] , [ ]": the first is a blank line, the other two are boxes (the sheet has 3 boxes) | Use 3 equal answer boxes | misleading |
| lessons/k-order-objects-and-numbers/index.html | slide 05 Check B answer | 4 overlapping | "the 2nd tower (3 cubes)" is printed on top of the towers | Put the answer below the picture | cosmetic |
| lessons/k-order-objects-and-numbers/index.html | slides 18, 20 | 4 choices as plain text | Choices "1 5 7 9" and "7 4 9" are plain text with no boxes (boxed on the sheet) | Boxed choices | cosmetic |
| lessons/k-order-objects-and-numbers/sheet.html, extra.html | sheet page 3 We Do 1, You Do 1; extra problem 2 | 1 too small | Groups (apples, stars about 15 px) and cube trains (cubes about 22 px) are much smaller than on the slides; extra problem 2 sits in a large empty cell | Enlarge the groups and trains | cosmetic |
| lessons/k-order-objects-and-numbers/index.html | slides 02-03 Warm-up 4 | 4 overlapping | "Ten frame" tag overlaps "ten" in the question | Reserve room for the tag | cosmetic |
| lessons/k-recognise-numbers-as-words/index.html | slides 15, 19, 20 (also 08) | 4 choices run together | Word choices are plain text with single spaces: "four five nine", "six eight three", "six seven ten", so a child cannot tell where to circle; slide 08 "four five six" too | Put each word in its own box (as on the sheet) | misleading |
| lessons/k-recognise-numbers-as-words/index.html | slides 12, 17 | 4 overlapping | "True Fal[se]" is covered by the answer pill | Boxed choices above the pill | cosmetic |
| lessons/k-recognise-numbers-as-words/index.html | slide 22 Extra Practice 7 | 5 answer boxes not matching | "____ , [ ] , [ ]": a blank line then 2 boxes for 3 numbers (extra has 3 boxes) | 3 equal answer boxes | cosmetic |
| lessons/k-recognise-numbers-as-words/sheet.html, extra.html | sheet page 1 Check B, page 2 I Do 2; extra problems 4, 5 | 4 stacked choices | 3 choices stack 2 + 1 ("6, 9 / 3", "four, five / six", "six, eight / three", "six, seven / ten") | One row of 3 boxes | cosmetic |
| lessons/k-recognise-numbers-as-words/index.html | slides 02-03 Warm-up 4 | 4 wrapping | "Circle the bigger number: 10 / or 6." wraps | Keep "10 or 6" together | cosmetic |
| lessons/k-related-facts/index.html | slides 09 We Do 2 and 17 Extra Practice 3 | 4 choices run together / overlapping | The 4 fact choices print as one line of plain text ("15 + 3 = 18 15 - 3 = 18 ...", "10 + 7 = 17 17 - 7 = 10 ..."), so "18 15" and "17 17" run together, and the answer pill covers most of the line | Put each fact in its own box (as on the sheet), above the pill | misleading |
| lessons/k-related-facts/index.html | slides 11, 15 | 4 overlapping | The answer pill covers the answer boxes of "8 + 10 = [ ]" and "18 - 10 = [ ]" | Keep the sentence frames above the pill | cosmetic |
| lessons/k-related-facts/index.html | slides 14, 16, 18 | 4 choices as plain text | "True False" (3 times), "4 6 14", "Yes No" are plain text, no boxes | Boxed choices | cosmetic |
| lessons/k-related-facts/index.html | slides 04-05 Check A, C | 4 wrapping | "4 + 5 = 9. 5 + 4 / = [ ]" and "5 + 3 = 8. 15 + / 3 = [ ]" break inside the number sentence | Put the second sentence on its own line | cosmetic |
| lessons/k-related-facts/sheet.html, extra.html | sheet page 1 Check (C printed first, above A and B); page 3 We Do 2; page 4 You Do 1, 2; extra problems 1, 2 | 4 layout / 1 too small / stacked choices | Check order C, A, B; We Do 2 ten frames about 110 px wide; 3 choices stack 2 + 1; extra problem 1 splits "8 + 10 / = [ ]" | Order A, B, C; enlarge frames; one row of choices; one line per fact | cosmetic |
| lessons/k-understand-20/index.html | slides 07 I Do 1, 09 We Do 1 | 5 answer box missing | "Write the number" has only a short blank line "____" under the picture, no answer box (the sheet has a box) | Use a 2 cm answer box | cosmetic |
| lessons/k-understand-20/index.html | slides 10, 12, 16, 17, 19, 20, 21 | 4 choices as plain text | "A B", "A B C", "a) 2 b) 02 c) 20", "a) Sam b) Ron c) both", "True False" are plain text with no boxes; "True False / It shows [ ]" stack under each other | Boxed choices (as on the sheet) | cosmetic |
| lessons/k-understand-20/sheet.html, extra.html | sheet page 2 I Do 2; extra problem 2 | 4 wrapping | "20 is [ ] / tens." and "It / shows [ ]." break into 3-4 lines in very large type | Smaller font so the sentence stays on one line | cosmetic |
| lessons/k-understand-20/sheet.html, extra.html | sheet page 1 Check C, page 3 We Do 1, 2, You Do 1, 2; extra problems 2, 4 | 1 too small | Ten frames about 90-130 px wide (counters about 14 px); You Do 2 bead string has beads about 12 px (20 beads to count); extra problem 4 frames about 85 px | Enlarge the frames and the bead string | misleading |
| lessons/k-understand-20/sheet.html, extra.html | sheet page 1 Check B; extra problems 1, 4, 5 | 4 wrapping / stacked choices | "What comes / next? 16, 17, 18," wraps oddly; 3 choices stack 2 + 1 | One row of choices | cosmetic |
| lessons/k-unitising/index.html | slides 09 We Do 1, 19 Extra Practice 4, 22 Extra Practice 7 | 2 picture unfinished | "Circle the coin with the same value as the counter" shows only the counter: the 1 dh, 5 dh and 10 dh coins are missing from the slide (they are on the sheet), so there is nothing to circle | Draw the 3 coin choices on the slide | misleading |
| lessons/k-unitising/sheet.html, extra.html | sheet page 3 We Do 1; extra problems 4, 7 | 3 details don't match | The coin choices are listed 1 dh, 5 dh, 10 dh on the sheet but 10 dh, 1 dh, 5 dh on extra problem 4 and 5 dh, 10 dh, 1 dh on problem 7; all coins are the same grey circle (as in k-count-in-coins) | Keep one order; use distinct coin pictures | cosmetic |
| lessons/k-unitising/index.html | slides 12, 23 | 4 overlapping | The answer pill covers "True False" and "The total is [ ]" (only "True" and "The tot" show) | Boxed choices and sentence above the pill | cosmetic |
| lessons/k-unitising/index.html | slides 20, 21 | 5 answer box missing / choices as plain text | "____ dirhams" uses a blank line (the sheet has a box); "A B" plain text | Answer box; boxed choices | cosmetic |
| lessons/k-unitising/sheet.html, extra.html | sheet page 2 I Do 1, 2; page 3 We Do 2; page 4 You Do 1, 2; extra problems 1, 2, 3 | 4 wrapping | "The value / is [ ]." and "The total / is [ ]." split in very large type | Smaller font so the sentence stays on one line | cosmetic |
| lessons/k-unitising/sheet.html, extra.html | sheet page 1 Check A; extra problems 5, 6 | 1 too small | Counters about 45-55 px with dots about 5 px (extra 6), coins about 55 px in a mostly empty cell | Enlarge the counters and coins | cosmetic |
| lessons/k-use-a-number-line-to-20/index.html | slide 19 Extra Practice 3 guide | 3 details don't match | The crayons are drawn in rows of 5, 5 and 4 (14), but the guide says "Count the first row: 10. Then 11, 12, 13, 14" | Draw a first row of 10, or change the guide to "5, 10, then 11 to 14" | misleading |
| lessons/k-use-a-number-line-to-20/index.html, sheet.html | slides 06, 08, 10; sheet page 2 I Do 2, page 3 We Do 1 | 3 arrowheads | The 1-jump arc's arrowhead is tiny and sits on top of the tick, so forward (slide 08) and back (slide 10) jumps look the same | Larger arrowhead ending just above the tick | cosmetic |
| lessons/k-use-a-number-line-to-20/sheet.html | page 3 I Do 3, We Do 3; page 4 You Do 1 | 4 overlapping | The hidden-number boxes sit on the line and cover the tick marks (the tick runs into the top of each box) | Put the boxes below the ticks, in the label row | cosmetic |
| lessons/k-use-a-number-line-to-20/index.html | slides 16, 18, 19; slides 13, 21, 22, 24 | 5 answer box missing / choices as plain text | "____ crayons" uses a blank line (the sheet has a box); "True False" and "10 20" are plain text | Answer box; boxed choices | cosmetic |
| lessons/k-use-a-number-line-to-20/extra.html, sheet.html | extra problem 3; sheet page 4 You Do 2 | 1 too small | The 14 crayons on extra problem 3 are about 10 px wide; the You Do 2 number line is about 440 px with no labels between 10 and 20 | Enlarge the crayons; use the full cell width | cosmetic |
| lessons/k-write-number-sentences/index.html | slides 07, 08, 09, 11, 14, 15, 16, 17 | 5 answer boxes not matching | Number sentence frames start with a blank line, then boxes ("____ + [ ] = [ ]", "____ = [ ] + [ ]"); on slides 09 and 16 the "= [ ]" part is missing and only "____ + [ ]" shows next to the answer pill. The sheet uses 3 equal boxes | Use the same 3 equal boxes as the sheet; keep the frame clear of the pill | misleading |
| lessons/k-write-number-sentences/index.html | slide 19 Extra Practice 5 | 4 overlapping | The answer pill covers "9 = [ ] + 2" (only "9 = [" shows) | Keep the sentence above the pill | cosmetic |
| lessons/k-write-number-sentences/index.html, extra.html | slides 11, 15 We Do 3 / Extra Practice 1; extra problem 1 | 6 picture not matching words | "Find 2 ways to make 4" shows 4 empty rings with no counters and no hint (color them? 2 groups?), so it is unclear how the rings help | Draw 4 counters to split with a line, or 2 part-whole models | cosmetic |
| lessons/k-write-number-sentences/sheet.html | page 1 Check C | 4 layout | "4 counters. 4 = [ ]" prints as a big "4" on one line and "= [ ]" below it, so it reads as a separate answer | Keep "4 = [ ]" on one line | cosmetic |
| lessons/k-write-number-sentences/index.html | slides 10, 18 | 4 choices as plain text | "Yes No" and "True False" plain text, no boxes | Boxed choices | cosmetic |
| lessons/k-count-within-20/index.html | slides 09, 13, 14 (and 16) | 4 choices as plain text | Number choices are plain text with single spaces: "12 17 20", "14 16 51" / "19 21 2", "15 19 13 17 12"; slide 16 uses "____ counters" with no answer box | Boxed choices (as on the sheet); answer box | cosmetic |

#### Hands (Reviewer H)

- lessons/k-count-in-5s: drawn "5 fingers" hands on slides 04-05 (Check A, 1 hand), 06 (Let's learn, 4 hands), 07 (I Do 1, 3 hands), 20 (Extra Practice 6, 5 hands); sheet page 1 Check A, page 2 I Do 1 (3 hands), page 3 You Do 1 (4 small hands); extra page 2 problem 6 (5 hands). Every hand has 4 raised fingers plus a short thumb stub folded low across the palm edge, so each open hand looks like 4 (logged as misleading). All hands are the same light tone and the same hand.
- lessons/k-make-doubles: drawn hands on slides 04-05 (Check C, 2 hands showing 4 and 3, answer 7), slide 07 (I Do 1, 2 hands showing 3 and 3), slide 14 (Exit, 2 and 2); sheet page 1 Check C, page 2 I Do 1, page 4 You Do 1 (small) and Exit. No thumbs; folded fingers are drawn as short stubs above the palm (countable); the 3-finger hands raise the left 3 fingers on one hand and the right 3 on the other, not index, middle, ring. Counts of raised fingers do match the answers. All one light tone (logged as misleading).
- All cards.html pages (23 lessons): hand emoji in the "No writing access cards" header only (not a drawn picture).
- No other drawn hands in the Reviewer H lessons.

#### Lessons checked (Reviewer H)

| Lesson | Images viewed | Faults | wrong | misleading | cosmetic |
|---|---|---|---|---|---|
| k-compose-shapes-from-smaller-shapes | 22 slides, 7 pages | 6 | 0 | 3 | 3 |
| k-count-backwards-within-10 | 20 slides, 7 pages | 4 | 0 | 1 | 3 |
| k-count-by-making-groups-of-tens | 22 slides, 7 pages | 6 | 0 | 1 | 5 |
| k-count-from-20-to-50 | 22 slides, 7 pages | 3 | 0 | 1 | 2 |
| k-count-from-50-to-100 | 23 slides, 7 pages | 4 | 0 | 1 | 3 |
| k-count-in-10s | 19 slides, 7 pages | 4 | 0 | 1 | 3 |
| k-count-in-2s | 20 slides, 7 pages | 4 | 0 | 0 | 4 |
| k-count-in-5s | 20 slides, 7 pages | 4 | 0 | 1 | 3 |
| k-count-in-coins | 17 slides, 7 pages | 4 | 0 | 1 | 3 |
| k-heavier-and-lighter | 22 slides, 7 pages | 5 | 0 | 0 | 5 |
| k-hours-minutes-and-seconds | 20 slides, 7 pages | 4 | 0 | 1 | 3 |
| k-introduce-parts-and-wholes | 21 slides, 7 pages | 4 | 0 | 1 | 3 |
| k-less-than-greater-than-equal-to | 22 slides, 7 pages | 6 | 1 | 0 | 5 |
| k-make-arrays | 18 slides, 7 pages | 4 | 0 | 0 | 4 |
| k-make-doubles | 22 slides, 7 pages | 6 | 0 | 3 | 3 |
| k-order-objects-and-numbers | 19 slides, 7 pages | 5 | 0 | 1 | 4 |
| k-recognise-numbers-as-words | 21 slides, 7 pages | 5 | 0 | 1 | 4 |
| k-related-facts | 17 slides, 7 pages | 5 | 0 | 1 | 4 |
| k-understand-20 | 20 slides, 7 pages | 5 | 0 | 1 | 4 |
| k-unitising | 22 slides, 7 pages | 6 | 0 | 1 | 5 |
| k-use-a-number-line-to-20 | 23 slides, 7 pages | 5 | 0 | 1 | 4 |
| k-write-number-sentences | 18 slides, 7 pages | 5 | 0 | 1 | 4 |
| k-count-within-20 | 15 slides, 7 pages | 1 | 0 | 0 | 1 |
<!-- H-END -->

<!-- ALL-START -->
## 3. All lessons: checked list and totals

One table for every K lesson, from all reviewers (A to H). Counts are table rows; one row can cover several slides or pages with the same fault.

### Lessons checked (all reviewers)

| Lesson | Reviewer | Faults | wrong | misleading | cosmetic |
|---|---|---|---|---|---|
| k-1-less | C | 5 | 0 | 0 | 5 |
| k-1-more | A | 6 | 0 | 2 | 4 |
| k-1-more-1-less | A | 5 | 0 | 2 | 3 |
| k-1-more-and-1-less | A | 5 | 0 | 1 | 4 |
| k-20-30-40-and-50 | A | 8 | 0 | 3 | 5 |
| k-add-and-subtract-within-5-written-vertically-column-form | A | 7 | 0 | 0 | 7 |
| k-add-by-counting-on-within-20 | A | 6 | 0 | 1 | 5 |
| k-add-equal-groups | A | 6 | 1 | 0 | 5 |
| k-add-ones-using-number-bonds | A | 6 | 0 | 1 | 5 |
| k-add-or-subtract-1-or-2 | A | 6 | 0 | 1 | 5 |
| k-addition-add-more | A | 4 | 0 | 0 | 4 |
| k-addition-add-together | A | 4 | 0 | 1 | 3 |
| k-addition-problems | D | 1 | 0 | 0 | 1 |
| k-before-and-after | D | 8 | 0 | 2 | 6 |
| k-build-and-draw-shapes | D | 5 | 0 | 1 | 4 |
| k-compare-any-two-numbers | D | 4 | 0 | 1 | 3 |
| k-compare-capacity | D | 6 | 0 | 2 | 4 |
| k-compare-groups-by-matching | D | 4 | 0 | 0 | 4 |
| k-compare-lengths-and-heights | D | 6 | 0 | 1 | 5 |
| k-compare-mass | D | 6 | 0 | 0 | 6 |
| k-compare-numbers | D | 5 | 1 | 1 | 3 |
| k-compare-numbers-to-20 | D | 6 | 0 | 2 | 4 |
| k-compare-numbers-with-the-same-number-of-tens | D | 4 | 1 | 0 | 3 |
| k-compare-volume | D | 4 | 0 | 1 | 3 |
| k-compose-shapes-from-smaller-shapes | H | 6 | 0 | 3 | 3 |
| k-count-backwards-within-10 | H | 4 | 0 | 1 | 3 |
| k-count-by-making-groups-of-tens | H | 6 | 0 | 1 | 5 |
| k-count-from-20-to-50 | H | 3 | 0 | 1 | 2 |
| k-count-from-50-to-100 | H | 4 | 0 | 1 | 3 |
| k-count-in-10s | H | 4 | 0 | 1 | 3 |
| k-count-in-2s | H | 4 | 0 | 0 | 4 |
| k-count-in-5s | H | 4 | 0 | 1 | 3 |
| k-count-in-coins | H | 4 | 0 | 1 | 3 |
| k-count-objects | A | 4 | 0 | 0 | 4 |
| k-count-objects-from-a-larger-group | A | 4 | 1 | 1 | 2 |
| k-count-on-from-any-number | A | 5 | 0 | 1 | 4 |
| k-count-within-20 | A, H | 3 | 0 | 0 | 3 |
| k-days-of-the-week | A | 4 | 0 | 0 | 4 |
| k-describe-position-above-and-below | A | 4 | 0 | 0 | 4 |
| k-describe-position-forwards-and-backwards | B | 1 | 0 | 0 | 1 |
| k-describe-position-left-and-right | B | 1 | 0 | 0 | 1 |
| k-describe-turns | B | 5 | 0 | 1 | 4 |
| k-doubles | B | 5 | 0 | 0 | 5 |
| k-estimate-on-a-number-line-to-20 | B | 5 | 0 | 2 | 3 |
| k-estimate-on-a-number-line-to-50 | B | 3 | 0 | 1 | 2 |
| k-fact-families-addition-facts | B | 4 | 0 | 0 | 4 |
| k-fact-families-the-eight-facts | E | 6 | 0 | 0 | 6 |
| k-fewer-more-same | E | 12 | 0 | 2 | 10 |
| k-find-a-half-of-a-quantity | E | 6 | 0 | 0 | 6 |
| k-find-a-half-of-an-object-or-a-shape | E | 4 | 0 | 2 | 2 |
| k-find-a-part | E | 4 | 0 | 0 | 4 |
| k-find-a-quarter-of-a-quantity | E | 7 | 0 | 1 | 6 |
| k-find-a-quarter-of-an-object-or-a-shape | E | 6 | 0 | 1 | 5 |
| k-find-and-make-number-bonds-to-20 | E | 8 | 0 | 2 | 6 |
| k-full-and-empty | E | 8 | 0 | 2 | 6 |
| k-groups-of-tens-and-ones | E | 4 | 0 | 1 | 3 |
| k-heavier-and-lighter | H | 5 | 0 | 0 | 5 |
| k-hours-minutes-and-seconds | H | 4 | 0 | 1 | 3 |
| k-introduce-parts-and-wholes | H | 4 | 0 | 1 | 3 |
| k-less-than-greater-than-equal-to | H | 6 | 1 | 0 | 5 |
| k-make-arrays | H | 4 | 0 | 0 | 4 |
| k-make-doubles | H | 6 | 0 | 3 | 3 |
| k-make-equal-groups-grouping | B | 4 | 0 | 1 | 3 |
| k-make-equal-groups-sharing | B | 5 | 0 | 1 | 4 |
| k-measure-capacity | B | 4 | 0 | 0 | 4 |
| k-measure-length-in-centimetres | B | 5 | 0 | 1 | 4 |
| k-measure-length-using-objects | B | 2 | 0 | 1 | 1 |
| k-measure-mass | B | 5 | 0 | 1 | 4 |
| k-missing-number-problems | B | 5 | 0 | 0 | 5 |
| k-months-of-the-year | B | 5 | 0 | 3 | 2 |
| k-near-doubles | B | 4 | 0 | 1 | 3 |
| k-number-bonds-to-10 | C | 2 | 0 | 0 | 2 |
| k-number-bonds-within-10 | C | 3 | 0 | 1 | 2 |
| k-order-numbers-to-20 | C | 6 | 0 | 0 | 6 |
| k-order-objects-and-numbers | H | 5 | 0 | 1 | 4 |
| k-ordinal-numbers | F | 1 | 0 | 0 | 1 |
| k-part-whole-model | F | 2 | 0 | 0 | 2 |
| k-partition-into-tens-and-ones | F | 5 | 0 | 0 | 5 |
| k-patterns-with-2d-and-3d-shapes | F | 7 | 1 | 1 | 5 |
| k-recognise-a-half-of-a-quantity | F | 3 | 0 | 0 | 3 |
| k-recognise-a-half-of-an-object-or-a-shape | F | 2 | 0 | 0 | 2 |
| k-recognise-a-quarter-of-a-quantity | F | 5 | 0 | 0 | 5 |
| k-recognise-a-quarter-of-an-object-or-a-shape | F | 3 | 0 | 0 | 3 |
| k-recognise-and-name-2d-shapes | F | 3 | 0 | 0 | 3 |
| k-recognise-and-name-3d-shapes | F | 3 | 1 | 0 | 2 |
| k-recognise-coins | F | 1 | 0 | 0 | 1 |
| k-recognise-equal-groups | F | 4 | 0 | 0 | 4 |
| k-recognise-notes-us-dollars-cents | F | 7 | 0 | 1 | 6 |
| k-recognise-numbers-as-words | H | 5 | 0 | 1 | 4 |
| k-related-facts | H | 5 | 0 | 1 | 4 |
| k-represent-objects | C | 2 | 0 | 1 | 1 |
| k-sort-2d-shapes | C | 8 | 0 | 2 | 6 |
| k-sort-3-d-shapes | C | 6 | 0 | 1 | 5 |
| k-sort-3d-shapes | C | 6 | 0 | 1 | 5 |
| k-sort-into-categories-count-each-group-and-find-the-total | C | 6 | 0 | 1 | 5 |
| k-sort-objects | C | 4 | 0 | 1 | 3 |
| k-subtract-ones-using-number-bonds | C | 4 | 0 | 0 | 4 |
| k-subtraction-counting-back | C | 4 | 0 | 1 | 3 |
| k-subtraction-find-a-part | C | 3 | 0 | 1 | 2 |
| k-subtraction-finding-the-difference | C | 7 | 0 | 1 | 6 |
| k-subtraction-on-a-number-line | C | 5 | 0 | 0 | 5 |
| k-subtraction-take-away-cross-out-how-many-left | C | 4 | 0 | 1 | 3 |
| k-subtraction-take-away-how-many-left | G | 4 | 0 | 0 | 4 |
| k-systematic-number-bonds-within-10 | G | 4 | 0 | 2 | 2 |
| k-tell-the-time-to-the-half-hour | G | 6 | 0 | 2 | 4 |
| k-tell-the-time-to-the-hour | G | 8 | 0 | 2 | 6 |
| k-tens-to-100 | G | 4 | 0 | 0 | 4 |
| k-the-number-line | G | 1 | 0 | 0 | 1 |
| k-the-number-line-to-100 | G | 3 | 0 | 2 | 1 |
| k-the-number-line-to-20 | G | 3 | 0 | 1 | 2 |
| k-the-number-line-to-50 | G | 3 | 0 | 1 | 2 |
| k-understand-10 | G | 3 | 0 | 0 | 3 |
| k-understand-11-12-and-13 | G | 4 | 0 | 2 | 2 |
| k-understand-14-15-and-16 | G | 5 | 0 | 1 | 4 |
| k-understand-17-18-and-19 | G | 4 | 0 | 1 | 3 |
| k-understand-20 | H | 5 | 0 | 1 | 4 |
| k-unitising | H | 6 | 0 | 1 | 5 |
| k-use-a-number-line-to-20 | H | 5 | 0 | 1 | 4 |
| k-write-number-sentences | H | 5 | 0 | 1 | 4 |

119 of 119 lessons checked.

### Totals by severity

| | Assessments and keys | Lessons | Whole grade |
|---|---|---|---|
| wrong | 1 | 7 | 8 |
| misleading | 10 | 99 | 109 |
| cosmetic | 16 | 445 | 461 |
| **Total** | 27 | 551 | 578 |

### Counts by fault type

| | Assessments and keys | Lessons | Whole grade |
|---|---|---|---|
| 1 count / too small | 3 | 69 | 72 |
| 2 unfinished / too little room | 2 | 23 | 25 |
| 3 details don't match | 9 | 21 | 30 |
| 4 cut off / overlapping / layout | 5 | 340 | 345 |
| 5 answer box | 3 | 61 | 64 |
| 6 picture not matching words | 5 | 30 | 35 |
| 7 answer or key wrong or unclear | 0 | 7 | 7 |
| **Total** | 27 | 551 | 578 |

Fault type is the number at the start of the "Fault" column (section 1 rows are sorted by their words). Rows that name two types are counted under the first one.

<!-- ALL-END -->
