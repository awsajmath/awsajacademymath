# Strand test items: review for the curriculum lead

Phase 3 of the Intervention pathway (strand tests). Source: Claude Duet's Google Sheet "Strand test items (draft)", exported verbatim to `lessons/_kit/tests/strand_items_sheet.json` (7 strands, 294 rows). Every change below is made in code (`lessons/_kit/tests/strand_items_build.py`, tables FIX, NOTE, NO_NUMBER; pictures in `tests/strand_render.py`), so the Sheet stays as Duet wrote it and every change can be read and undone.

Design (curriculum lead, final): 3 questions per grade from PK4 to Grade 5 (21 per form), pass a grade with 2 of 3, stop after a failed grade (the scorer applies the stop rule; the paper shows every grade). Every item is a real lesson problem drawn with that lesson's own picture helper and new numbers. Forms A (pre) and B (post) are parallel. Large SPED format; US spelling; no em dashes; money in QR and dh.

## Gate results

Item gate (`python3 -m tests.strand_check`, from `lessons/_kit`): **0 FAIL, 131 WARN** on 294 items. Answer recompute (`strand_calc.py`): every item with numbers has its key recomputed from the numbers on the item; 40 items have no number to compute and were checked by eye (below). Ladder check: PASS (7 rungs PK to G5, 3 items each, no code above its rung).

| Strand | Form A pages | Form B pages | Form pictures (PNG) | Item gate FAIL / WARN | Layout gate |
|---|---|---|---|---|---|
| Counting and Place Value | 6 | 6 | 40 of 42 | 0 / 10 | 0 PASS, 2 WARN only, 0 FAIL of 2 printed tests and rungs |
| Addition and Subtraction | 6 | 6 | 34 of 42 | 0 / 18 | 0 PASS, 2 WARN only, 0 FAIL of 2 printed tests and rungs |
| Multiplication, Division, Operations | 7 | 7 | 36 of 42 | 0 / 12 | 0 PASS, 2 WARN only, 0 FAIL of 2 printed tests and rungs |
| Fractions, Decimals and Percentages | 8 | 8 | 42 of 42 | 0 / 24 | 0 PASS, 2 WARN only, 0 FAIL of 2 printed tests and rungs |
| Measurement | 7 | 7 | 42 of 42 | 0 / 11 | 1 PASS, 1 WARN only, 0 FAIL of 2 printed tests and rungs |
| Geometry | 7 | 7 | 42 of 42 | 0 / 43 | 0 PASS, 2 WARN only, 0 FAIL of 2 printed tests and rungs |
| Statistics and Data | 8 | 8 | 42 of 42 | 0 / 13 | 0 PASS, 2 WARN only, 0 FAIL of 2 printed tests and rungs |

WARN by rule: answer 40, ccss 84, parallel 7. The answer WARNs are the no-number items (checked by eye). The ccss WARNs are items whose code is the source lesson's or a prerequisite code rather than a Strand Map unit code, and the decided readiness codes. The parallel WARNs are Form B items taken from a sibling lesson.

## Curriculum lead decisions (applied)

- Multiplication, Division, Operations, Grade 1 rung: coded **1.OA.C.6** (the Sheet's codes 2.OA.C.3, 3.OA.A.1, 3.OA.A.2 were above Grade 1).
- Kindergarten fractions kept: coded **K.G.B.6** (halves of shapes) and **K.OA.A.3** (half of a set within 10), with the note "readiness for 1.G.A.3".
- Large SPED format kept; 7 pages per form is fine (students stop early).
- 3 questions per grade from PK4, pass 2 of 3, stop after a failed grade.

## Curriculum lead decisions, second round (28 Nov, applied)

1. **Forms A and B alternate unit by unit.** Booklets and keys say "Form A" / "Form B" (no "pre" / "post"). The key's first paragraph and the site's "When to give the assessments" panels say: give the strand test on Day 1 of each unit, and alternate Form A and Form B from unit to unit.
2. **8 pages kept** for Fractions, Decimals and Percentages and for Statistics and Data (readable charts).
3. **One answer place, below the picture.** No blank answer box inside a lesson picture: the unknown is part of the model, shown as "?" (number tracks, part-whole, bar model whole, the two-step chain, the number line, the fraction bar label, the time line end, the tally and two-way table totals), or the answer row of a written method is left as plain columns (column addition and subtraction, short multiplication, short division without the "r" box, the long multiplication grid, the place value shift chart). The pictures with a box to write in (halving, "I shade ___ more", symmetry) lost the box. Keys unchanged: the answer is written in the box under the picture. Items whose prompt named "the empty box" now say "the missing number" / "the question mark" (CPV G1 item 1, FDP G3 item 3, A and B). Pictures the packer then drew too small have a minimum height (render `minh`): MDO G1 items 2 and 3, G4 items 2 and 3, G5 items 1 and 2; ADD G2 items 2 and 3, G3 item 2, G4 item 2. Pages now: CPV 6, ADD 6, MDO 7, FDP 8, MEA 7, GEO 7, STA 8.
4. **Google Form questions.** Each item in a strand's `items.json` has `form_prompt` (the Form question title) and `help` (the read-aloud line). A "Draw" / "Shade" / "Use" prompt or a paper sentence frame is rephrased as a real question with one typed answer that tests the same skill with the item's own numbers (table below; checked by hand: the answer key in `items.json` is the answer to the rephrased question, and it equals the paper key in every case). A "Circle" prompt on a choice item reads "Choose" on the Form. The paper keeps the drawing and the frame.

| Item | Paper prompt | Form question (`form_prompt`) | Key |
|---|---|---|---|
| MDO-PK-A2 | Share 6 cookies between 2 plates. | There are 6 cookies and 2 plates. How many cookies go on each plate? | 3 |
| MDO-PK-B2 | Share 4 strawberries between 2 children. | There are 4 strawberries and 2 children. How many strawberries does each child get? | 2 |
| MDO-K-A3 | Draw the same on the empty ten frame to make double 6. | There are 6 counters. How many counters will there be after you draw 6 more? | 12 |
| MDO-K-B3 | Draw the same on the empty ten frame to make double 3. | There are 3 counters. How many counters will there be after you draw 3 more? | 6 |
| MDO-G2-A3 | Use the ten frames to find 13 × 10. | Each counter is worth 10. There are 13 counters. What is 13 × 10? | 130 |
| MDO-G2-B3 | Use the ten frames to find 21 × 10. | Each counter is worth 10. There are 21 counters. What is 21 × 10? | 210 |
| ADD-K-A3 | Draw the jumps back to find 8 − 6. | Start at 8 on the number line. Jump back 6. What number do you land on? | 2 |
| ADD-K-B3 | Draw the jumps back to find 9 − 6. | Start at 9 on the number line. Jump back 6. What number do you land on? | 3 |
| ADD-G1-A2 | Use base 10 to find 39 + 25. | The picture shows 39 and 25 in tens and ones. What is 39 + 25? | 64 |
| ADD-G1-B2 | Use base 10 to find 47 + 36. | The picture shows 47 and 36 in tens and ones. What is 47 + 36? | 83 |
| ADD-G3-A3 | Check Omar's answer 487 + 312 = 699 by rounding to the nearest 100. | Omar says 487 + 312 = 699. Round each number to the nearest 100. Does his answer make sense? | does not make sense |
| ADD-G3-B3 | Check Omar's answer 296 + 405 = 601 by rounding to the nearest 100. | Omar says 296 + 405 = 601. Round each number to the nearest 100. Does his answer make sense? | does not make sense |
| FDP-PK-A2 | How many buttons does each teddy get? | Share 12 buttons equally between 2 teddies. How many buttons does each teddy get? | 6 |
| FDP-PK-A3 | Circle yes if the plates are fair. | Look at the 2 plates. Are they fair (the same on each plate)? | No |
| FDP-PK-B2 | How many cookies does each teddy get? | Share 12 cookies equally between 3 teddies. How many cookies does each teddy get? | 4 |
| FDP-PK-B3 | Circle yes if the plates are fair. | Look at the 2 plates. Are they fair (the same on each plate)? | Yes |
| FDP-K-A2 | Share 10 cookies into 2 groups. | Share 10 cookies into 2 equal groups. How many cookies are in each group? | 5 |
| FDP-K-B2 | Share 8 cookies into 2 groups. | Share 8 cookies into 2 equal groups. How many cookies are in each group? | 4 |
| FDP-G2-A2 | Shade more parts to make 1 whole. | The bar has 3 equal parts and 2 are shaded. How many more thirds do you shade to make 1 whole? | 1 |
| FDP-G2-B2 | Shade more parts to make 1 whole. | The bar has 4 equal parts and 3 are shaded. How many more quarters do you shade to make 1 whole? | 1 |

## Every change from Duet's Sheet, with its reason

One row per item changed. "Fields" lists the Sheet fields the change replaced (old value, then new). An item replaced by another lesson's problem changes several fields at once.

### Counting and Place Value

| Item | Fields (Sheet → now) | Reason |
|---|---|---|
| CPV-K-A3 | ccss: "K.CC.C.7; 1.NBT.B.3" → "K.CC.C.7" | dropped the code(s) above the grade (1.NBT.B.3) |
| CPV-K-B3 | ccss: "K.CC.C.7; 1.NBT.B.3" → "K.CC.C.7" | dropped the code(s) above the grade (1.NBT.B.3) |
| CPV-G1-A1 | ccss: "1.NBT.A.1; 2.MD.B.6" → "1.NBT.A.1" | dropped the code(s) above the grade (2.MD.B.6) |
| CPV-G1-B1 | ccss: "1.NBT.A.1; 2.MD.B.6" → "1.NBT.A.1" | dropped the code(s) above the grade (2.MD.B.6) |

### Addition and Subtraction

| Item | Fields (Sheet → now) | Reason |
|---|---|---|
| ADD-G4-A3 | prompt: "Find how many books are left when a school with 1…" → "Find the books left: 1,250 books, 380 lent, then …" | prompt was 17 words in one long sentence |
| ADD-G4-B3 | prompt: "Find how many eggs are left when a farm with 2,34…" → "Find the eggs left: 2,340 eggs, 1,125 sold, then …" | prompt was 17 words in one long sentence |
| ADD-G5-A1 | CCSS note only: G5 has no whole-number add and subtract standard (Strand Map note) | CCSS note added (shown on the teacher key) |
| ADD-G5-A2 | prompt: "Find how much money is left when a club gets QR 1…" → "Find the money left: get QR 14,375 and QR 8,650, …"; kind: "number" → "money"; accept: "7025 ; 7,025 ; 7 025 ; QR 7,025 ; QR 7025 ; seven…" → "7,025 ; 7025 ; 7 025 ; QR 7,025 ; QR 7025 ; 7,025…" | prompt was 19 words; kind money (a QR answer); accept adds "7,025 QR" and "7025 QR" (the word forms are kept) |
| ADD-G5-B1 | CCSS note only: G5 has no whole-number add and subtract standard (Strand Map note) | CCSS note added (shown on the teacher key) |
| ADD-G5-B2 | prompt: "Find how much money is left when a shop gets QR 1…" → "Find the money left: get QR 11,860 and QR 9,540, …"; kind: "number" → "money"; accept: "7900 ; 7,900 ; 7 900 ; QR 7,900 ; QR 7900 ; seven…" → "7,900 ; 7900 ; 7 900 ; QR 7,900 ; QR 7900 ; 7,900…" | prompt was 19 words; kind money (a QR answer); accept adds "7,900 QR" and "7900 QR" (the word form is kept) |

### Multiplication, Division, Operations

| Item | Fields (Sheet → now) | Reason |
|---|---|---|
| MDO-K-A1 | ccss: "K.CC.A.1; 2.NBT.A.2" → "K.CC.A.1" | dropped the code(s) above the grade (2.NBT.A.2) |
| MDO-K-A2 | ccss: "K.CC.A.1; 2.NBT.A.2" → "K.CC.A.1" | dropped the code(s) above the grade (2.NBT.A.2) |
| MDO-K-A3 | ccss: "K.OA.A.1; 1.OA.C.6" → "K.OA.A.1" | dropped the code(s) above the grade (1.OA.C.6) |
| MDO-K-B1 | ccss: "K.CC.A.1; 2.NBT.A.2" → "K.CC.A.1" | dropped the code(s) above the grade (2.NBT.A.2) |
| MDO-K-B2 | ccss: "K.CC.A.1; 2.NBT.A.2" → "K.CC.A.1" | dropped the code(s) above the grade (2.NBT.A.2) |
| MDO-K-B3 | ccss: "K.OA.A.1; 1.OA.C.6" → "K.OA.A.1" | dropped the code(s) above the grade (1.OA.C.6) |
| MDO-G1-A1 | ccss: "2.OA.C.3; 3.OA.A.1; 3.OA.A.2" → "1.OA.C.6" | all three Sheet codes (2.OA.C.3, 3.OA.A.1, 3.OA.A.2) are above G1 and the G1.OA.2 unit has no code; 1.OA.C.6 (add and subtract within 20, doubles): decided by the curriculum lead |
| MDO-G1-A2 | ccss: "2.OA.C.3; 3.OA.A.1; 3.OA.A.2" → "1.OA.C.6" | all three Sheet codes (2.OA.C.3, 3.OA.A.1, 3.OA.A.2) are above G1 and the G1.OA.2 unit has no code; 1.OA.C.6 (add and subtract within 20, doubles): decided by the curriculum lead |
| MDO-G1-A3 | ccss: "2.OA.C.3; 3.OA.A.1; 3.OA.A.2" → "1.OA.C.6" | all three Sheet codes (2.OA.C.3, 3.OA.A.1, 3.OA.A.2) are above G1 and the G1.OA.2 unit has no code; 1.OA.C.6 (add and subtract within 20, doubles): decided by the curriculum lead |
| MDO-G1-B1 | ccss: "2.OA.C.3; 3.OA.A.1; 3.OA.A.2" → "1.OA.C.6" | all three Sheet codes (2.OA.C.3, 3.OA.A.1, 3.OA.A.2) are above G1 and the G1.OA.2 unit has no code; 1.OA.C.6 (add and subtract within 20, doubles): decided by the curriculum lead |
| MDO-G1-B2 | ccss: "2.OA.C.3; 3.OA.A.1; 3.OA.A.2" → "1.OA.C.6" | all three Sheet codes (2.OA.C.3, 3.OA.A.1, 3.OA.A.2) are above G1 and the G1.OA.2 unit has no code; 1.OA.C.6 (add and subtract within 20, doubles): decided by the curriculum lead |
| MDO-G1-B3 | ccss: "2.OA.C.3; 3.OA.A.1; 3.OA.A.2" → "1.OA.C.6" | all three Sheet codes (2.OA.C.3, 3.OA.A.1, 3.OA.A.2) are above G1 and the G1.OA.2 unit has no code; 1.OA.C.6 (add and subtract within 20, doubles): decided by the curriculum lead |
| MDO-G2-A2 | ccss: "2.OA.C.4; 3.OA.A.1; 3.OA.C.7" → "2.OA.C.4" | dropped the code(s) above the grade (3.OA.A.1, 3.OA.C.7) |
| MDO-G2-A3 | ccss: "2.NBT.A.2; 3.NBT.A.3" → "2.NBT.A.2" | dropped the code(s) above the grade (3.NBT.A.3) |
| MDO-G2-B2 | ccss: "2.OA.C.4; 3.OA.A.1; 3.OA.C.7" → "2.OA.C.4" | dropped the code(s) above the grade (3.OA.A.1, 3.OA.C.7) |
| MDO-G2-B3 | ccss: "2.NBT.A.2; 3.NBT.A.3" → "2.NBT.A.2" | dropped the code(s) above the grade (3.NBT.A.3) |
| MDO-G3-A1 | ccss: "3.OA.C.7; 4.OA.B.4" → "3.OA.C.7" | dropped the code(s) above the grade (4.OA.B.4) |
| MDO-G3-A3 | prompt: "How many eggs are left from 4 boxes of 7 eggs aft…" → "Find how many eggs are left after 5 are used." | prompt was 15 words; the bar shows 4 × 7 (the read-aloud line keeps the story) |
| MDO-G3-B1 | ccss: "3.OA.C.7; 4.OA.B.4" → "3.OA.C.7" | dropped the code(s) above the grade (4.OA.B.4) |
| MDO-G3-B3 | prompt: "How many apples are left from 3 bags of 8 apples …" → "Find how many apples are left after 6 are eaten." | prompt was 15 words; the bar shows 3 × 8 (the read-aloud line keeps the story) |
| MDO-G4-A3 | prompt: "Divide 3,659 by 4 and write the remainder." → "Divide 437 by 3 and write the remainder."; answer: "914 r 3" → "145 r 2"; accept: "914 r 3 ; 914 r3 ; 914r3 ; 914 R 3 ; 914 R3 ; 914…" → "145 r 2 ; 145 r2 ; 145r2 ; 145 R 2 ; 145 R2 ; 145…"; picture: "B('3659', 4): short division bus stop, 3,659 insi…" → "B('437', 3): short division bus stop, 437 inside,…"; read_aloud: "3,659 divided by 4. Use short division. Write the…" → "437 divided by 3. Use short division. Write the a…"; source_problem: "Exit 1" → "We Do 4"; role: "Core of the grade's units: 4-digit division with …" → "Core of the grade's units: division with a remain…" | Duet's flag: the 4-digit bus stop (3,659 ÷ 4) is replaced by a 3-digit one from the same lesson (We Do 4 is 254 ÷ 8 on the same bus-stop picture); 4.NBT.B.6 needs no more than this for a placement item |
| MDO-G4-B3 | prompt: "Divide 5,243 by 3 and write the remainder." → "Divide 586 by 4 and write the remainder."; answer: "1,747 r 2" → "146 r 2"; accept: "1,747 r 2 ; 1747 r 2 ; 1,747 r2 ; 1747 r2 ; 1,747…" → "146 r 2 ; 146 r2 ; 146r2 ; 146 R 2 ; 146 R2 ; 146…"; picture: "B('5243', 3): short division bus stop, 5,243 insi…" → "B('586', 4): short division bus stop, 586 inside,…"; read_aloud: "5,243 divided by 3. Use short division. Write the…" → "586 divided by 4. Use short division. Write the a…"; source_problem: "You Do 2" → "We Do 4"; role: "Core of the grade's units: 4-digit division with …" → "Core of the grade's units: division with a remain…" | parallel to Form A: 3-digit by 1-digit with a remainder on the lesson's bus stop (was 5,243 ÷ 3) |

### Fractions, Decimals and Percentages

| Item | Fields (Sheet → now) | Reason |
|---|---|---|
| FDP-K-A1 | ccss: "1.G.A.3" → "K.G.B.6" | 1.G.A.3 is above K and CCSS has no K fractions; K.G.B.6 (compose shapes: two halves make the whole) with the note "readiness for 1.G.A.3": decided by the curriculum lead (K fractions kept) |
| FDP-K-A2 | ccss: "None in CCSS (WRM find a half)" → "K.OA.A.3" | the Sheet had no CCSS ("None in CCSS"); K.OA.A.3 (decompose 10 into pairs) fits half of 10, with the note "readiness for 1.G.A.3": decided by the curriculum lead |
| FDP-K-A3 | ccss: "1.G.A.3" → "K.G.B.6" | 1.G.A.3 is above K and CCSS has no K fractions; K.G.B.6 (compose shapes: two halves make the whole) with the note "readiness for 1.G.A.3": decided by the curriculum lead (K fractions kept) |
| FDP-K-B1 | ccss: "1.G.A.3" → "K.G.B.6" | 1.G.A.3 is above K and CCSS has no K fractions; K.G.B.6 (compose shapes: two halves make the whole) with the note "readiness for 1.G.A.3": decided by the curriculum lead (K fractions kept) |
| FDP-K-B2 | ccss: "None in CCSS (WRM find a half)" → "K.OA.A.3"; prompt: "Share 12 cookies into 2 groups." → "Share 8 cookies into 2 groups."; answer: "6" → "4"; accept: "6 ; six ; 6 cookies ; 6cookies" → "4 ; four ; 4 cookies ; 4cookies"; picture: "12 cookies in 2 rows on the left, an arrow, 2 emp…" → "8 cookies in 2 rows on the left, an arrow, 2 empt…"; read_aloud: "Here are 12 cookies. Share them into 2 equal grou…" → "Here are 8 cookies. Share them into 2 equal group…" | no CCSS on the Sheet; K.OA.A.3 is within 10, so 12 cookies became 8 (Form A has 10); code decided by the curriculum lead |
| FDP-K-B3 | ccss: "1.G.A.3" → "K.G.B.6" | 1.G.A.3 is above K and CCSS has no K fractions; K.G.B.6 (compose shapes: two halves make the whole) with the note "readiness for 1.G.A.3": decided by the curriculum lead (K fractions kept) |
| FDP-G1-A1 | prompt: "Are the 4 parts equal? Circle yes or no." → "Circle yes or no: are the 4 parts equal?" | two sentences in the prompt |
| FDP-G1-B1 | prompt: "Are the 4 parts equal? Circle yes or no." → "Circle yes or no: are the 4 parts equal?" | two sentences in the prompt |
| FDP-G3-A2 | ccss: "3.NF.A.3.B, 4.NF.A.1" → "3.NF.A.3.B" | dropped the code(s) above the grade (4.NF.A.1) |
| FDP-G3-B2 | ccss: "3.NF.A.3.B, 4.NF.A.1" → "3.NF.A.3.B" | dropped the code(s) above the grade (4.NF.A.1) |
| FDP-G4-A3 | ccss: "4.NF.C.7, 5.NBT.A.3" → "4.NF.C.7" | dropped the code(s) above the grade (5.NBT.A.3) |
| FDP-G4-B3 | ccss: "4.NF.C.7, 5.NBT.A.3" → "4.NF.C.7" | dropped the code(s) above the grade (5.NBT.A.3) |

### Measurement

| Item | Fields (Sheet → now) | Reason |
|---|---|---|
| MEA-K-A3 | ccss: "None in CCSS (WRM days of the week)" → "K.MD.A.2"; unit: "K.MD.4" → "K.MD.2"; prompt: "Choose the day after Tuesday." → "Circle the container with the greater capacity."; answer: "Wednesday" → "B"; accept: "Wednesday ; wednesday ; Wed ; wed" → "B ; b ; the bucket ; bucket"; choices: "Monday ; Wednesday" → "A ; B"; picture: "A week strip of 3 day cards in order: Mon, Tue, W…" → "holds_row([('mug', 3, 'A'), ('bucket', 6, 'B')]):…"; read_aloud: "Which day comes after Tuesday? Monday or Wednesda…" → "Look at A and B. Count the cups each one holds. C…"; role: "Core of the grade's units: days of the week in or…" → "Core of the grade's units: compare capacity"; source: "k-days-of-the-week (Days of the week)" → "k-compare-capacity (Compare capacity)"; lesson_visual: "k-days-of-the-week, You Do 1; defs/k_days_of_the_…" → "k-compare-capacity, You Do 1; defs/k_compare_capa…" | the days of the week lesson has no CCSS and K.MD.4 has no code in units.json; replaced by the K capacity lesson (K.MD.A.2), a third kind of measure beside mass (item 1) and length (item 2) |
| MEA-K-B3 | ccss: "None in CCSS (WRM days of the week)" → "K.MD.A.2"; unit: "K.MD.4" → "K.MD.2"; prompt: "Choose the day after Thursday." → "Circle the container with the greater capacity."; answer: "Friday" → "A"; accept: "Friday ; friday ; Fri ; fri" → "A ; a ; the pot ; pot"; choices: "Wednesday ; Friday" → "A ; B"; picture: "A week strip of 3 day cards in order: Wed, Thu, F…" → "holds_row([('pot', 5, 'A'), ('glass', 2, 'B')]): …"; read_aloud: "Which day comes after Thursday? Wednesday or Frid…" → "Look at A and B. Count the cups each one holds. C…"; role: "Core of the grade's units: days of the week in or…" → "Core of the grade's units: compare capacity"; source: "k-days-of-the-week (Days of the week)" → "k-compare-capacity (Compare capacity)"; lesson_visual: "k-days-of-the-week, You Do 1; defs/k_days_of_the_…" → "k-compare-capacity, You Do 1; defs/k_compare_capa…" | parallel to Form A (capacity replaces days of the week) |
| MEA-G1-A1 | ccss: "1.MD.A.1; 2.MD.A.4" → "1.MD.A.2" | 1.MD.A.1 is ordering and 2.MD.A.4 is above G1; length as a count of units is 1.MD.A.2 |
| MEA-G1-A3 | ccss: "None in CCSS (WRM temperature)" → "1.MD.A.1"; unit: "G1.MD.3" → "G1.MD.2"; prompt: "Read the thermometer." → "Order the towers, starting with the tallest."; answer: "25 °C" → "B, C, A"; accept: "25 °C ; 25°C ; 25 C ; 25 degrees ; 25 degrees Cel…" → "B, C, A ; B C A ; BCA ; B,C,A ; b, c, a ; b c a ;…"; kind: "measure" → "text"; picture: "A horizontal thermometer: bulb on the left, scale…" → "towers([5, 9, 7]): three cube towers A, B and C o…"; read_aloud: "Look at the thermometer. The numbers count in 10s…" → "Look at towers A, B and C. Write the letters in o…"; role: "Core of the grade's units: read a scale where not…" → "Core of the grade's units: order three lengths"; source: "g1-temperature (Temperature)" → "g1-order-lengths-and-heights (Order lengths and h…"; source_problem: "I Do 2" → "I Do 3"; lesson_visual: "g1-temperature, I Do 2; defs/g1_temperature.py, h…" → "g1-order-lengths-and-heights, I Do 3; defs/g1_ord…" | the temperature lesson has no CCSS; replaced by the G1 order-lengths lesson (1.MD.A.1) |
| MEA-G1-B1 | ccss: "1.MD.A.1; 2.MD.A.4" → "1.MD.A.2" | 1.MD.A.1 is ordering and 2.MD.A.4 is above G1; length as a count of units is 1.MD.A.2 |
| MEA-G1-B3 | ccss: "None in CCSS (WRM temperature)" → "1.MD.A.1"; unit: "G1.MD.3" → "G1.MD.2"; prompt: "Read the thermometer." → "Order the towers, starting with the tallest."; answer: "15 °C" → "A, C, B"; accept: "15 °C ; 15°C ; 15 C ; 15 degrees ; 15 degrees Cel…" → "A, C, B ; A C B ; ACB ; A,C,B ; a, c, b ; a c b ;…"; kind: "measure" → "text"; picture: "A horizontal thermometer: bulb on the left, scale…" → "towers([8, 4, 6]): three cube towers A, B and C o…"; read_aloud: "Look at the thermometer. The numbers count in 10s…" → "Look at towers A, B and C. Write the letters in o…"; role: "Core of the grade's units: read a scale where not…" → "Core of the grade's units: order three lengths"; source: "g1-temperature (Temperature)" → "g1-order-lengths-and-heights (Order lengths and h…"; source_problem: "I Do 2" → "I Do 3"; lesson_visual: "g1-temperature, I Do 2; defs/g1_temperature.py, h…" → "g1-order-lengths-and-heights, I Do 3; defs/g1_ord…" | parallel to Form A (temperature replaced) |
| MEA-G2-A1 | ccss: "2.MD.D.9" → "2.MD.A.1" | 2.MD.D.9 is line plots; measuring with a ruler is 2.MD.A.1 (a G2 Measurement unit code) |
| MEA-G2-B1 | ccss: "2.MD.D.9" → "2.MD.A.1" | 2.MD.D.9 is line plots; measuring with a ruler is 2.MD.A.1 (a G2 Measurement unit code) |
| MEA-G4-A1 | ccss: "4.MD.A.3; 3.MD.C.7" → "4.MD.A.3" | dropped the G3 code 3.MD.C.7 (the item is on-grade 4.MD.A.3) |
| MEA-G4-B1 | ccss: "4.MD.A.3; 3.MD.C.7" → "4.MD.A.3" | dropped the G3 code 3.MD.C.7 (the item is on-grade 4.MD.A.3) |
| MEA-G5-A3 | ccss: "5.MD.A.1; 4.MD.A.1" → "5.MD.A.1" | dropped the G4 code 4.MD.A.1 (the item is on-grade 5.MD.A.1) |
| MEA-G5-B3 | ccss: "5.MD.A.1; 4.MD.A.1" → "5.MD.A.1" | dropped the G4 code 4.MD.A.1 (the item is on-grade 5.MD.A.1) |

### Geometry

| Item | Fields (Sheet → now) | Reason |
|---|---|---|
| GEO-G1-A3 | CCSS note only: no G1 code for turns | CCSS note added (shown on the teacher key) |
| GEO-G1-B3 | CCSS note only: no G1 code for turns | CCSS note added (shown on the teacher key) |

### Automatic changes (every strand)

- **Accept forms:** the build adds the with-comma and without-comma form of any answer of 4 or more digits when the Sheet lacks one; the Sheet already had both forms everywhere, so nothing was added. The Forms scorer also removes commas before comparing.
- **US spelling in lesson titles** (Recognise → Recognize, kilometres → kilometers, millilitres → milliliters, Millimetres → Millimeters, analogue → analog) where the source lesson's title is shown on the teacher key.
- **Item ids** are `<strand code>-<grade>-<form><item>` (for example MEA-PK-A1); the Sheet key without dashes is kept as `key`.

## Picture changes made while rendering (this pass)

The lesson picture helper and its drawing are unchanged in every case; only what sits around it changed.

- **Letters on the picture** (Measurement PK A1, A3, B1, B3): the choices are the letters A, B, C, but the lesson pictures (two balls, three ribbons, two camels, three towers) had no letters, so a child (or a Form) could not tell which was A. The letters are now drawn under or beside each object (`tests/strand_pics.py`; the towers use the helper's own `labels=`). The objects are drawn by the lesson's helper, one at a time, in the same order.
- **Full width:** Addition and Subtraction G5 item 2 (A and B; the 14-word money prompt wrapped over 3 lines in a half cell and pushed the QR answer box out, a layout FAIL), Geometry G5 B1 (the kite / rectangle pair was small; Form A was already full width), Statistics K item 1 (sorting), G2 item 2 (bar chart), G5 item 2 (line graph).
- **Minimum chart height** (Statistics: G1 item 3 block graph, G2 item 2, G3 items 1 to 3, G4 item 3 timetable, G5 items 1 and 2): the page packer shrank these charts until the axis numbers were about 2 mm high. This and the full-width charts above cost two pages (Statistics was 6 pages per form, now 8).
- **Form pictures:** every item picture is also a PNG for the Google Form (`lessons/tests/strand-<slug>/img/<item id>.png`, white background, cropped, 800 px wide; `image` in each strand's items.json). The prompt stays separate (the Form question title). 16 items have no picture (bare calculations and numbers to circle): `image` is null.

## Items with no number to change: checked by eye

These items have nothing to recompute (a shape, a word, a position, a picture match), so `strand_calc.py` cannot check the key. Each picture was rendered to PNG and the key compared with it by eye. **All keys are correct; no answer was changed.**

| Item | Prompt | Key | NO_NUMBER note (PK items) |
|---|---|---|---|
| FDP-K-A1 | Circle the circle that shows a half. | A |  |
| FDP-K-A3 | Circle yes or no: is the square split in half? | Yes |  |
| FDP-K-B1 | Circle the circle that shows a half. | B |  |
| FDP-K-B3 | Circle yes or no: is the square split in half? | No |  |
| FDP-G2-A1 | Circle the word for the shaded part. | a third |  |
| FDP-G2-B1 | Circle the word for the shaded part. | a quarter |  |
| MEA-PK-A2 | Choose the heavier fruit. | Melon | balance: pans swapped |
| MEA-PK-B2 | Choose the lighter one. | Feather | balance: pans swapped |
| GEO-PK-A1 | Choose the shape that is the same. | circle | match the shape: new framed target |
| GEO-PK-A2 | Count the sides of the triangle. | 3 | a triangle always has 3 sides: picture reused |
| GEO-PK-A3 | Choose where the teddy is. | on the table | position: on in place of under |
| GEO-PK-B1 | Choose the shape that is the same. | square | match the shape: new framed target |
| GEO-PK-B2 | Count the sides of the turned square. | 4 | a square always has 4 sides: picture reused |
| GEO-PK-B3 | Choose where the teddy is. | next to the table | position: next to in place of under |
| GEO-K-A1 | Choose the name of this shape. | triangle |  |
| GEO-K-A2 | Choose the solid shape. | A |  |
| GEO-K-A3 | Choose the word: the triangle is ___ the circle. | above |  |
| GEO-K-B1 | Choose the name of this shape. | square |  |
| GEO-K-B2 | Choose the flat shape. | B |  |
| GEO-K-B3 | Choose the word: the heart is ___ the star. | below |  |
| GEO-G1-A2 | Choose the shape with 6 sides. | D |  |
| GEO-G1-A3 | Choose the turn the arrow makes. | quarter turn |  |
| GEO-G1-B2 | Choose the shape with 5 sides. | B |  |
| GEO-G1-B3 | Choose the turn the arrow makes. | half turn |  |
| GEO-G2-A1 | Count the vertices of the shape. | 7 |  |
| GEO-G2-B1 | Count the vertices of the shape. | 8 |  |
| GEO-G3-A1 | Count the right angles in the shape. | 2 |  |
| GEO-G3-A2 | Choose the name of this quadrilateral. | rectangle |  |
| GEO-G3-B1 | Count the right angles in the shape. | 4 |  |
| GEO-G3-B2 | Choose the name of this quadrilateral. | rhombus |  |
| GEO-G4-A3 | Count the lines of symmetry of the rhombus. | 2 |  |
| GEO-G4-B3 | Count the lines of symmetry of the trapezoid. | 1 |  |
| GEO-G5-A1 | Choose the shape with 2 pairs of parallel sides. | A |  |
| GEO-G5-B1 | Choose the shape with 2 pairs of parallel sides. | B |  |
| STA-PK-A1 | Choose the one that matches. | red apple | match row: new order |
| STA-PK-A2 | Choose the one that is not a fruit. | car | odd one out: new order |
| STA-PK-B1 | Choose the one that matches. | duck | match row: new order |
| STA-PK-B2 | Choose the one that is not a duck. | ball | odd one out: 5 ducks and a ball |
| STA-K-A1 | Choose how the cubes are sorted. | by color |  |
| STA-K-B1 | Choose how the balls are sorted. | by size |  |

## Flags (for the curriculum lead)

Kept as they are unless you say otherwise.

- **CPV-G3-A1** (and its Form B pair): prerequisite item coded 2.NBT.A.1 and 2.NBT.A.3 (the G3 lesson's own codes): below grade by design. Gate WARN by design.
- **ADD-G5-A1** (and its Form B pair): G5 has no whole-number add/subtract standard: coded 4.NBT.B.4 (the source lesson's code), as the Strand Map note says. Gate WARN by design.
- **ADD-G5-A2** (and its Form B pair): G5 has no whole-number add/subtract standard: coded 4.NBT.B.4 (the source lesson's code), as the Strand Map note says. Gate WARN by design.
- **GEO-G1-A3** (and its Form B pair): turns are coded K.G.A.1 (the lesson's own code); there is no G1 code for turns, and the G1.G.3 unit has none in units.json. Gate WARN by design.
- **MDO-PK-A3** (and its Form B pair): PK doubles: K.OA.A.1 is the lesson's code (readiness). Gate WARN by design.
- **MDO-G4-A3**: Duet's flag: G4 division item 3 was a 4-digit bus stop with a remainder; replaced by a 3-digit by 1-digit bus stop from the same lesson (see the table).
- **MDO-G4-B3**: Duet's flag: G4 division item 3 was a 4-digit bus stop with a remainder; replaced by a 3-digit by 1-digit bus stop from the same lesson (see the table).
- **MEA-K-A3**: the days of the week lesson has no CCSS and K.MD.4 has no code in units.json; replaced by the K capacity lesson (K.MD.A.2), a third kind of measure beside mass (item 1) and length (item 2)
- **MEA-K-B3**: parallel to Form A (capacity replaces days of the week)
- **MEA-G1-A3**: the temperature lesson has no CCSS; replaced by the G1 order-lengths lesson (1.MD.A.1)
- **MEA-G1-B3**: parallel to Form A (temperature replaced)
- **"Intervention" on the Weekly Pacing page** (for information): an earlier rule kept the word off the pacing guide (Essential pacing is not called Intervention). The new "When to give the assessments" panel under each domain bar names the Intervention pathway on purpose; the site test now checks the rule everywhere except inside those panels.

## On the site

- Intervention strand pages (`lessons/intervention/<strand>/`) and the home page strand view: "When to give the assessments", the strand test (Form A, Form B, both keys), and on each grade rung its rung tests and "Grade-level unit tests (optional)" (Standard version).
- Every grade's unit (home Lessons unit view, Units tab, Weekly Pacing): the same panel for both pathways, with the lesson tests (Standard, Priority, Essential) and the strand tests of the unit's strands.
- Links come from `lessons/tests/index.json` (read by `lessons/tests/assess.js`): rung tests and lesson tests built later appear without a code change.
