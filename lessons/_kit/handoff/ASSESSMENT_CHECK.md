# Assessment check (28 Nov)

What was checked: every lesson-test item (G2 to G5, 48 units, 3 versions, pre and post: 1,748 printed items, 674
different ones) and every strand-test item (7 strands, Forms A and B: 294 items). Branch `assess-check` (from
`lesson-tests` + `strand-tests`).

How: scripts over every items.json and every printed HTML (language, a / an, CCSS grade, images exist, accept lists,
choice answers, items.json against the paper and the key: order, prompt, answer, CCSS); then every item's PNG with its
question and key on contact sheets, checked by eye (count, read the clock / ruler / scale / graph, recompute the key),
plus the 162 text-only items read one by one. After the fixes every unit and strand was rendered again with the repo's
own renderers (one unit or strand per command) and the items the generator newly picked were checked by eye again
(79 after the first round, 4 more pinned; 8 after the second round, all right). Final gate: 48 units and 7 strands
(55 runs), 0 FAIL.

## Errors found and fixed (in the generators, then re-rendered)

1. **The lesson-test number changer made wrong items that passed its own gate** (tests/lesson_items.py). About 60
   different items in G2 to G5 had a wrong key, or a picture or key that no longer matched the new numbers:
   - a fact in the words changed: "1 inch is about 3.5 cm" (G4 Converting units), "half a million = 600,000" and
     "the value of the 4 in 472,692 = 200,000" (G5 Place value), "a month is always 3 weeks ... 3 weeks = 28 days" and
     the 24-hour time "40:50" (G3 Time), "320 degrees: obtuse", "500 degrees" (G4 Shape), "1 m = 140 cm" (G2 Length);
   - the key's working not recomputed: "the actual answer is 9,669" for 6,889 + 2,970 (G4 Addition and subtraction),
     "0.703 has 4 thousandths" (G5 Decimals), "6.3 rounds to 5", a square of side 7 cm with perimeter 21 cm,
     "50 = 3 x 6" and "40 = 8 x 3" (G4 Multiplication A), "1,600 mL = 1 L";
   - the picture keeps its own numbers: 2 jumps of +10 for "+ 30" (G2), 4 boxes for "6 apples", fraction bars with
     4 or 8 parts keyed 1/6 (G3 Fractions, G3 Length), 1 1/4 drawn for 1 1/6, a 5-part bar for "1/3 of an amount",
     45 dh coins and "4 x 45 dh = 1 riyal" (G2 Money), 3 fractions to order with 2 or 5 boxes, the mean of 8, 3 and 6
     keyed 6 (G5 Statistics), wrong points read from a line graph, coordinates points without their letters.
   Fix: `KEEP_AS_LESSON` (44 lesson problems, each with the reason) uses those problems as the lesson has them, and
   `_fact_check` rejects new numbers that break the value of a digit or make a clock time that is not a time. The
   number changer stays for every other problem; the 79 items it picked instead were checked again (4 more pinned).
2. **Form pictures lost their white-outlined labels** (render_unit_test.py and render_strand_test.py, PNG export).
   WeasyPrint ignores paint-order; the paper renderer splits such labels, the PNG exporter did not, so numbers on
   scales and clock faces were missing or showed as white blots on the Google Form (paper was right). Both exporters
   now use the same step as the paper (render_sheet_weasy._paint_order). All PNGs re-made.
3. **items.json dropped "<, >"** from "Write <, > or =." (9 units; paper right). Fixed in plain().
4. **Money accept forms were wrong**: "QR 2" was accepted for "QR 2 and 40 dh", "352 QR" and "QR 352" for "352 dh".
   Now the bare number only for a one-unit amount; "QR 2 and 40 dh" also accepts "2 QR and 40 dh".
5. **The online Form could not show the numbers of about 104 items** (e.g. "Subtract the money." with the amounts
   only on the answer line). items.json items now have `answer_line` (the printed line as text, ___ for a blank, or
   null). Forms.gs (not in this repo) needs to show it as the question's help text: see open question 1.
6. **Strand wording** (tests/strand_items_build.py FIX): MEA-K-A3 / B3 "Choose the container that holds more." (was
   "Circle the container with the greater capacity." with letter answers); MDO-G3-A3 / B3 keep the story in the
   prompt ("Find how many eggs are left from 4 boxes of 7 after 5 are used.": online there is no read-aloud line and
   the bar only shows 4 x 7); STA-G1-B3 "Find how many more children like yellow than red."

items.json against the printed papers and keys: same order, prompts, answers and CCSS in every unit and strand (the
only difference was item 3 above). Every "image" path exists.

## Open questions for the curriculum lead

1. **Online scoring of multi-blank items.** About 121 different lesson-test items have more than one blank, but
   `accept` holds only the first part, e.g. "Find 4/5 of 40" (40 ÷ 5 = ___, 4/5 of 40 = ___) accepts 8, not 32;
   "Write the fact family" accepts only the first fact; G2 "How many books are on the shelf now?" accepts "−, +"
   (the operations), not 83. Choose: score these by hand, give the Form one field per blank, or accept the final
   answer. The Forms generator also needs to show `answer_line` (fix 5).
2. **Below-grade or off-grade lessons on the calendar** (each item is coded with its lesson's code, so the test shows
   a code below the grade): G4 Shape "3D shapes" (1.G.A.1; naming prisms and pyramids and counting faces, edges and
   vertices is not a G4 CCSS standard); G4 Volume "Estimate capacity" (3.MD.A.2); G4 Perimeter and area (3.MD.D.8);
   G3 Place value (2.NBT.A.1 / 2.NBT.A.3 / 2.MD.B.6); G3 Money (2.MD.C.8); G5 Fractions A (4.NF.A.1 / A.2); G5 Shape
   (4.MD.C.5 to C.7, 4.G.A.1); G5 Area, perimeter and volume (3.MD.C.6, 3.MD.D.8, 4.MD.A.3); G5 Four operations
   (4.NBT.B.4, 4.OA.B.4); G5 Statistics (3.MD.B.3). Keep them on the grade-level test or not?
3. **UK terms that come from the lesson files** (not changed in the tests, as the lessons use them too): "cuboid"
   (G4 Shape key; US "rectangular prism"), "triangular-based pyramid" ("triangular pyramid"), "Count the sweets"
   (G3 Place value; "candies"). Change in the lesson defs?
4. **Strand CCSS codes that may not fit** (not changed): GEO-G1-A3 / B3 quarter and half turns coded K.G.A.1 (no
   K-2 standard covers turns); MDO-PK-A3 / B3 "count all the spots" K.OA.A.1 (K.CC.B.5?); MDO-G2-A3 / B3 "13 x 10"
   coded 2.NBT.A.2 with a x sign in G2 ("How many is 13 tens?" would fit 2.NBT.A.1); MDO-G4-A1 / B1 "4 x 30 in 2
   steps" 4.OA.B.4 (4.NBT.B.5?); STA-G4-A1 / B1 reading a table coded 4.OA.A.3; STA-G5-A3 / B3 and the G5 unit's
   "mean" coded 5.MD.B.2 (fair share is in 5.MD.B.2; "mean" by name is 6.SP).
5. **Lesson problems that are weak as test items** (used as the lesson has them): G3 Area "Draw 2 different
   rectangles" key lists "6 rows of 2" though the grid is 4 rows tall; G3 Shape "Circle all the isosceles triangles"
   keyed A and C while D is equilateral (also isosceles by the inclusive definition: decide which definition is
   taught); G5 Shape pre-8 (names of a rhombus) and post-8 (count right angles) are not parallel; G5 Four operations
   "Is 43 prime? Circle." has no Yes / No printed; G3 Shape essential-post-3 "A shape with 3 sides and one curved
   side" is confusing.
6. **Pictures crowded but readable** (lesson helpers, not changed): protractor scales overlap at 100 to 130 (G4 Shape
   item 3, G5 Shape item 1); MEA-G4-B3 "2 cm" sits on "5 cm"; G4 Statistics "10 degree" wedge label on its rays;
   GEO-G5-B1 letter B touches the rectangle; G5 Statistics axis title touches 400 / 600; G4 Addition and subtraction
   bar labels ("1,300") touch the edge of a small part.
7. **MDO-K-A3 / B3** "Draw the same on the empty ten frame to make double 6": drawing works on paper, online only the
   total (12) is entered.
8. Image paths: unit items.json use "/lessons/tests/..." and strand items.json "lessons/tests/..." (no leading slash).
   Forms.gs should accept both, or one renderer should change.
9. Old pilot files still in lessons/tests (g1-place-value, k-place-value-within-50 / -100, diagnostic): not checked,
   not built by these renderers; remove or keep?

## Per test

Lesson tests: items = printed items in the 6 tests (3 versions x pre / post) / different items checked by eye.
"Fixed" = fixed by item 1 above unless noted; every unit also got fixes 2 (PNG labels), 4 and 5 where they apply.

| Unit | Items | Errors found and fixed | Open |
|---|---|---|---|
| g2-addition-and-subtraction | 48 / 25 | multi-blank accept only | Q1 |
| g2-fractions-a | 24 / 4 | none | |
| g2-length-and-perimeter | 48 / 17 | + 30 with 2 jumps; "1 m = 140 cm"; 70 mm and 7 cm in one list; "3 inches = about 9 cm"; "<, >" | Q1 |
| g2-money | 48 / 15 | 45 dh coins; money accept forms | Q1 |
| g2-multiplication-and-division-a | 48 / 16 | none | Q1 (books 83) |
| g2-multiplication-and-division-b | 22 / 7 | "<, >" | |
| g2-place-value | 48 / 22 | none | |
| g2-shape | 34 / 14 | none | |
| g2-statistics | 40 / 17 | none | |
| g2-time | 38 / 20 | "<, >"; clock numerals missing on the PNGs | |
| g3-addition-and-subtraction | 30 / 10 | none | |
| g3-area | 44 / 11 | "<, >" | Q5 |
| g3-fractions | 48 / 10 | keys 1/6 for 4 or 8 parts | |
| g3-length-and-perimeter | 48 / 20 | keys 1/6; scale numbers missing on the PNGs | |
| g3-money | 6 / 3 | "<, >" | Q2 |
| g3-multiplication-and-division-a | 48 / 20 | none | |
| g3-multiplication-and-division-b | 46 / 20 | none | |
| g3-place-value | 34 / 11 | none | Q2, Q3 (sweets) |
| g3-shape | 30 / 10 | none | Q5 |
| g3-statistics | 22 / 8 | none | |
| g3-time | 38 / 16 | "a month is always 3 weeks"; "40:50" | |
| g4-addition-and-subtraction | 40 / 15 | "actual answer" not the sum; clipped part label; 56 - 1 step; "<, >" | Q6 |
| g4-converting-units | 48 / 18 | "1 inch is about 3.5 cm"; 4 boxes for 6 apples | |
| g4-decimals-tenths-and-hundredths | 48 / 10 | none | |
| g4-fractions-a | 48 / 22 | denominators of words, picture and key disagree; "<, >" | |
| g4-fractions-b | 46 / 18 | key 5/7 for 8 parts; 1 1/4 drawn for 1 1/6; bar parts vs fraction | Q1 (4/5 of 40) |
| g4-multiplication-and-division-a | 48 / 20 | "50 = 3 x 6", "40 = 8 x 3" | |
| g4-multiplication-and-division-b | 40 / 16 | none | |
| g4-perimeter-and-area | 36 / 17 | square 7 cm, perimeter 21 cm | Q2 |
| g4-place-value | 48 / 23 | "the value of the 4 in 215,812"; 304,521 + 200,000 keyed 204,521; "<, >" | |
| g4-position-and-direction | 18 / 4 | none | |
| g4-shape | 38 / 14 | 320 and 500 degree angles | Q2, Q3, Q6 |
| g4-statistics | 32 / 11 | 10 degree label (pinned) | |
| g4-volume | 6 / 6 | quarter full keyed 1,600 mL = 1 L; "(1 L)" | Q2 |
| g5-algebra | 32 / 12 | none | |
| g5-area-perimeter-and-volume | 42 / 16 | none | Q2 |
| g5-converting-units | 34 / 13 | none | |
| g5-decimals | 48 / 20 | "0.703 has 4 thousandths"; 6.3 rounds to 5; halfway mark; 3.6 to 5.7 line | |
| g5-four-operations | 48 / 24 | none | Q2, Q5 |
| g5-fractions-a | 36 / 14 | 3 fractions with 2 or 5 boxes; 1/5 + 1/2 words vs 1/5 + 1/4 picture; 1 1/2 + 2 1/4 keyed 5 5/4 | Q2 |
| g5-fractions-and-decimals | 24 / 5 | none | |
| g5-fractions-b | 48 / 19 | 3/3 + 3/3 x 4; 5/7 ÷ 3 keyed 3/5; 1/3 of an amount on a 5-part bar; 5/5 ÷ 3; "<, >" | |
| g5-place-value | 42 / 14 | value of a digit; "half a million = 600,000" | |
| g5-position-and-direction | 18 / 6 | points without their letters D and E | |
| g5-projects-taskmaster | 14 / 11 | none | |
| g5-ratio | 6 / 5 | none | |
| g5-shape | 40 / 15 | none | Q2, Q5, Q6 |
| g5-statistics | 28 / 10 | mean of 8, 3, 6 keyed 6; line graph working | Q2, Q4, Q6 |

Strand tests (42 items each, Forms A and B, every key recomputed and every picture looked at; gate 0 FAIL):

| Strand | Errors found and fixed | Open |
|---|---|---|
| addition-subtraction | none (PNG labels re-made) | |
| counting-place-value | none (PNG labels re-made) | |
| fractions-decimals-percentages | none (PNG labels re-made) | |
| geometry | none (PNG labels re-made) | Q4 (turns), Q6 (GEO-G5-B1) |
| measurement | MEA-K-A3 / B3 wording | Q6 (MEA-G4-B3) |
| multiplication-division-operations | MDO-G3-A3 / B3 prompt keeps the story | Q4, Q7 |
| statistics-data | STA-G1-B3 wording | Q4 (G4 table, G5 mean) |

No wrong strand key was found. The ladders keep 3 items per grade from PK4; pass mark 2 of 3, stop rule applied by
the scorer (as designed).
