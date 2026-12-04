# Audit 5: Answer choices (decision 15)

Branch `audit-reports-4dec`, 4 Dec 2026. Report only: no assessment files were changed.

**Decision 15:** on assessments and quizzes, each wrong choice is a common mistake, and the key names it.

## How this was checked
- Every `lessons/tests/*/items.json` (unit assessments, rung assessments, strand assessments): 3,974 items, of which **395 are `kind: "choice"`**. Many are the same question in several pacings, pre and post, or reused in a rung assessment, so they were grouped by prompt, choices and key: **210 unique choice questions**.
- Each unique question was read by hand: its prompt, choices, key, `accept` list and `answer_full`. Strand items also have a written `picture` description. The key faults were checked on the item picture (`lessons/tests/<folder>/paper/<id>.png`), for example `G2_OA_2-standard-pre-4`, `G4_OA_1-standard-pre-5`, `G4_NF_3-standard-pre-4` and `K_G_1-standard-pre-6`.
- A Google Form choice item marks the choices listed in `accept` as correct (`handoff/COWORK_FORMS_PROMPT.md`). So an item where no `accept` value is one of the choices has **no right option** on the Form.
- "Random" means a wrong choice that no common mistake produces. Choices that are a full set of names (acute, right, obtuse; <, >, =) are not random; they still need the mistake named in the key.

## Summary

| Measure | Count |
|---|---|
| Choice items (all copies) | 395 |
| Unique choice questions | 210 |
| Unique questions whose key names the mistake behind each wrong choice | **0** (no item has a mistake field; no key page names one) |
| Unique questions with **no right option on the Form** (no `accept` value is one of the choices) | **24**: 9 key is a longer sentence than the choice; 8 more than one right choice; 5 two or three questions in one item; 2 key cut off and incomplete |
| Unique questions with more than one right choice ("circle all") | 9 |
| Unique questions with a random wrong choice or no common-mistake choice (hand count, all listed below as priority B) | 15 |

### By type of question (unique questions)

| Type | Count | What to do |
|---|---|---|
| Two choices | 98 | Usually fine (more / fewer, yes / no). Name the mistake in the key. Add a third, mistake-based choice only where a guess is the main risk. |
| Word choices (3 or more) | 51 | Mostly full sets of names. Name the mistake for each wrong name in the key. |
| Number choices (3 or more) | 50 | Where random choices live. Replace them with mistake choices (see table). |
| Letters only (A, B, C: the choices are in the picture) | 11 | Check the pictures; name what each wrong picture shows. |

### Per grade (all copies of choice items)

| Grade | Choice items | Unique | Key not a choice (unique) |
|---|---|---|---|
| PK | 30 | 30 | 0 |
| K | 80 | 47 | 4 |
| G1 | 88 | 43 | 4 |
| G2 | 33 | 18 | 4 |
| G3 | 23 | 14 | 1 |
| G4 | 47 | 22 | 3 |
| G5 | 94 | 36 | 8 |
| **All** | **395** | **210** | **24** |

### Per assessment kind (all copies)

| Kind | Choice items | Unique |
|---|---|---|
| Strand | 84 | 81 |
| Unit | 262 | 113 |
| Rung | 49 | 16 |

## Main findings
1. **No key names a mistake (210 of 210).** This is the decision 15 gap everywhere. Most choices are already sensible; the work is adding a `mistakes` field per wrong choice and printing it on the key page ("37 = tens and ones swapped").
2. **Items with no right option on the Form.** The Form marks the `accept` values as correct. In these items no `accept` value is one of the choices: some keys are a longer sentence ("C, the sphere") or differ in punctuation ("8:15 p.m"); some items hold two or three questions and the key is the first part ("5" for bowl / plate; "11, 14" for Alternate / All odd / All even; "4 sticks" for square / triangle); "circle all" items have one joined key; and one key is cut off and incomplete (G5 order of operations: it leaves out 30 − 3 × 2, which is also 24). As built, these score every student wrong.
3. **"Circle all" questions** (see the count above): they need a checkbox question in the Form and a list key.
4. **Random wrong choices are rare but real** (priority B rows): mostly number questions in G4 and G5 and the PK counting questions that only offer the next number up or down.
5. **Good models to copy:** `K_NBT_2` "Circle the parts of 36" (3 and 6; 30 and 6; 60 and 3), `G1_OA_1` related facts, `G4_NF_1` mixed numbers, `G5_NF_1` adding fractions (2/7 = adding tops and bottoms), `FDP-G4-A3` 0.6 or 0.58 ("longer is bigger"), `STA-PK-A1` (same color but not the same object).

## Where to fix
- **Strand assessments:** `lessons/_kit/tests/strand_items.json`, then `render_strand_test.py` and `paper_cutouts.py`.
- **Unit and rung assessments:** the items are made from the lesson problem named in `source_lesson` (`render_unit_test.py`, `render_rung_test.py`). Fix the lesson problem's choices in its def file, or add a `mistakes` map that the generator copies into `items.json` and prints on the key.
- Suggested data shape: `"mistakes": {"37": "tens and ones swapped", "703": "wrote 70 and 3 side by side"}`. The key page prints one short line per wrong choice.

## Worst 40 (Counting and Place Value first, then key faults, then random choices, then naming only)

Priority: **A** = key fault (scores right answers wrong); **B** = random or missing common-mistake choice; **C** = choices fine, key needs the mistake names.

| # | Pri | Grade | Item id (all copies) | Question | Choices now | Key now | Problem | Suggested choices | Mistake names for the key |
|---|---|---|---|---|---|---|---|---|---|
| 1 | B | PK | `CPV-PK-A2` | Circle the number of counters. | 6, 7, 8 | 7 | Numbers next to 7 only check counting by one. | 5, 7, 3 | 5 = counted only the full top row; 3 = counted the empty boxes |
| 2 | B | PK | `CPV-PK-B2` | Circle the number of counters. | 6, 7, 8 | 8 | Numbers next to 8 only check counting by one. | 5, 8, 2 | 5 = counted only the full top row; 2 = counted the empty boxes |
| 3 | B | G5 | `G5_NBT_1-standard-pre-6`, `G5_NBT_1-priority-pre-6`, `G5_NBT_1-essential-pre-6` | Circle all the numbers greater than 2,700,000. | 2,050,000, 2,700,001, 999,999, 3,000,000 | 2,700,001 and 3,000,000 | 2,050,000 is far from the target; the real mistake (same digits, wrong place) is missing. | 2,070,000, 2,700,001, 999,999, 3,000,000 | 2,070,000 = reads the digits, not the places; 999,999 = "more 9s is bigger" |
| 4 | B | G5 | `G5_NBT_1-standard-post-6`, `G5_NBT_1-priority-post-6`, `G5_NBT_1-essential-post-6` | Circle all the numbers greater than 2,800,000. | 2,050,000, 2,800,001, 999,999, 3,000,000 | 2,800,001 and 3,000,000 | Same as the pre-assessment item. | 2,080,000, 2,800,001, 999,999, 3,000,000 | 2,080,000 = reads the digits, not the places; 999,999 = "more 9s is bigger" |
| 5 | C | K | `K_NBT_2-standard-post-6`, `K_NBT_2-priority-post-6`, `K_NBT_2-essential-post-5`, `K_NBT_1-standard-post-8`, `K_NBT_1-priority-post-8`, `K_NBT_1-essential-post-7` | Circle the parts of 36. | a) 3 and 6, b) 30 and 6, c) 60 and 3 | b) 30 and 6 | Good mistake-based choices; key does not name them. | keep | 3 and 6 = digit, not value; 60 and 3 = tens and ones swapped |
| 6 | C | G3 | `CPV-G3-A3` | Circle the number that rounds to 560. | 554, 555, 566 | 555 | Choices are mistake-based already (554 = always rounds up; 566 = always rounds down) but the key does not name them. | keep 554, 555, 566 | 554 = always rounds up; 566 = always rounds down |
| 7 | A | K | `K_G_1-standard-pre-6`, `K_G_1-priority-pre-5`, `K_G_1-essential-pre-5`, `RUNG_geometry_K-rung-pre-5` | 1. Count the sides. 2. Circle the shape. | square, triangle | 4 sticks | Two questions in one item (count the sides, then circle the shape). The key is the count ("4 sticks"), so the choice has no right option. | Split: (a) number item 4 sides; (b) choice square, triangle | Key (b): square. Triangle = miscounted the sides (3) |
| 8 | A | K | `K_G_1-standard-pre-3`, `K_G_1-priority-pre-3`, `K_G_1-essential-pre-3` | 1. Count the sides. 2. Circle the name. | triangle, square | 4 sides | Same 2-in-1 item; key is "4 sides". | Split: (a) number item 4 sides; (b) choice triangle, square | Key (b): square. Triangle = miscounted the sides (3) |
| 9 | A | K | `K_MD_2-essential-post-1` | Circle the heavier one. | clip, book | the book | Key "the book" is not the choice "book". | clip, book | Key: book. Clip = "smaller is heavier" mix-up of words |
| 10 | A | G1 | `G1_G_1-standard-post-6`, `RUNG_geometry_G1-rung-post-5` | Choose a word. Complete the sentence. | more, fewer | A cylinder has fewer vertices than a cube | Key is a whole sentence, not "fewer". | more, fewer | Key: fewer. More = counts the curved edges as corners |
| 11 | A | G1 | `G1_G_1-standard-pre-7`, `G1_G_1-priority-pre-5` | Circle the odd one out. | A, B, C | C, the sphere | Letters only; the key text "C, the sphere" is not a choice. | A, B, C (pictures) | Key: C. Name the mistake shown by A and B (for example "same color, not same shape") |
| 12 | A | G1 | `G1_G_1-standard-post-7`, `G1_G_1-priority-post-5` | Circle the shape that rolls. | A, B, C | B, the cylinder | Letters only; key "B, the cylinder" is not a choice. | A, B, C (pictures) | Key: B. A cube = "it has flat faces, so it slides"; cone = "rolls in a circle, not straight" (if those are the pictures) |
| 13 | A | G2 | `G2_OA_2-standard-pre-4`, `G2_OA_2-priority-pre-4` | Share 30 slices into 6 bowls, or onto 5 plates. Circle which has more: a bowl or a plate. | bowl, plate | 5 | Three questions in one item (30 ÷ 6, 30 ÷ 5, bowl or plate). The key is the first box (5), so the choice has no right option. | Split: 30 ÷ 6 = 5 and 30 ÷ 5 = 6 as number items; then choice bowl, plate | Key: plate (a plate gets 6, a bowl gets 5). Bowl = "more groups means more in each" |
| 14 | A | G2 | `G2_OA_2-standard-post-4`, `G2_OA_2-priority-post-4` | Share 20 slices into 5 bowls, or onto 4 plates. Circle which has more: a bowl or a plate. | bowl, plate | 4 | Same 3-in-1 item; the key is 4. | Split as above; choice bowl, plate | Key: plate (a plate gets 5, a bowl gets 4). Bowl = "more groups means more in each" |
| 15 | A | G2 | `G2_MD_4-priority-pre-6`, `G2_MD_4-essential-pre-6` | Noor goes to bed. Circle the time. | 8:15 p.m., 8:15 a.m. | 8:15 p.m | Key "8:15 p.m" has no final period, the choice is "8:15 p.m.": an exact-match key marks it wrong. | 8:15 p.m., 8:15 a.m. | Key: 8:15 p.m. 8:15 a.m. = mixes up morning and night |
| 16 | A | G2 | `G2_MD_5-priority-post-1`, `G2_MD_5-essential-post-1` | Circle all the colors with more than 8 cars. | blue, white, yellow, red | red and white | "Circle all" with a 2-part key: needs a checkbox question, and each wrong color needs its mistake. | blue, white, yellow, red (checkbox) | Key: red and white. Yellow = exactly 8 (read "more than 8" as "8 or more"); blue = counted a half picture as a whole |
| 17 | A | G3 | `G3_NF_1-standard-pre-2`, `G3_NF_1-priority-pre-2`, `G3_NF_1-essential-pre-2` | Circle all the shapes with equal parts. | A, B, C, D | A and C | "Circle all" with a 2-part key in a single-choice question. | A, B, C, D (checkbox) | Key: A and C. Name the wrong shapes in the key: "same number of parts, not equal size" |
| 18 | A | G4 | `G4_NF_3-standard-pre-4`, `G4_NF_3-priority-pre-4`, `G4_NF_3-essential-pre-4` | Which are equal to 0.6? Circle all that apply. | 6, 6 tenths, 0.06, 6 | 6/10 and 6 tenths | The paper shows 6/10 and 6/100, but in items.json both fractions became "6", so the Form would show two choices "6". The key "6/10 and 6 tenths" is not one choice. | 6/10, 6 tenths, 0.06, 6/100 (checkbox) | Key: 6/10 and 6 tenths. 0.06 and 6/100 = tenths read as hundredths |
| 19 | A | G4 | `G4_NF_3-standard-post-4`, `G4_NF_3-priority-post-4`, `G4_NF_3-essential-post-4` | Which are equal to 0.9? Circle all that apply. | 9, 9 tenths, 0.09, 9 | 9/10 and 9 tenths | Same fault: 9/10 and 9/100 both became "9". | 9/10, 9 tenths, 0.09, 9/100 (checkbox) | Key: 9/10 and 9 tenths. 0.09 and 9/100 = tenths read as hundredths |
| 20 | A | G4 | `G4_OA_1-standard-pre-5`, `G4_OA_1-priority-pre-5`, `G4_OA_1-essential-pre-5` | Start at 2. Add 3. Write O or E. What do you notice? | Alternate, All odd, All even | 11, 14 | Two questions in one item: write the next numbers (11, 14), then choose a pattern. The key is the first part, so the choice has no right option. | Split: (a) number item 11, 14; (b) choice Alternate, All odd, All even | Key (b): Alternate. All even = looked only at the start number 2; All odd = looked only at the step +3 |
| 21 | A | G5 | `G5_OA_3-standard-pre-1` | Circle all the expressions with a value of 24. | 30 − 3 × 2, 2 + 4 × 4, 48 ÷ (4 − 2), (2 + 4) × 4 | (2 + 4) × 4, 48 ÷ | Key and accept list are cut off ("(2 + 4) × 4, 48 ÷") and leave out 30 − 3 × 2, which is also 24. A Form scores every right answer wrong. | keep the 4 choices; make it a checkbox question | Key: (2 + 4) × 4, 48 ÷ (4 − 2), 30 − 3 × 2. 2 + 4 × 4 = works left to right (gets 24, the real value is 18) |
| 22 | A | G5 | `G5_OA_3-standard-post-1` | Circle all the expressions with a value of 24. | 2 + 4 × 4, 30 − 3 × 2, 48 ÷ (4 − 2), (2 + 4) × 4 | (2 + 4) × 4, 48 ÷ | Same cut-off key as the pre-assessment. | keep the 4 choices; checkbox | Same as above |
| 23 | A | G5 | `G5_G_1-standard-pre-8`, `G5_G_1-priority-pre-6`, `G5_G_1-essential-pre-6`, `RUNG_geometry_G5-rung-pre-6` | Circle every name for this rhombus. | quadrilateral, parallelogram, rectangle, rhombus, square | quadrilateral, parallelogram, rhombus | "Circle every name" with a 3-part key in a single-choice question. | 5 names (checkbox) | Key: quadrilateral, parallelogram, rhombus. Rectangle = "any 4-sided shape is a rectangle"; square = "equal sides make it a square" (no right angles) |
| 24 | B | PK | `ADD-PK-A1` | Circle how many counters there are. | 4, 5, 6 | 5 | Same pattern: 4, 5, 6 around 5. | 4, 5, 10 | 4 = missed one counter; 10 = counted every box, full or empty |
| 25 | B | PK | `ADD-PK-B1` | Circle how many counters there are. | 7, 8, 9 | 8 | Same pattern: 7, 8, 9 around 8. | 5, 8, 10 | 5 = counted only the top row; 10 = counted every box |
| 26 | B | G1 | `G1_G_2-standard-post-8`, `G1_G_2-priority-post-8`, `G1_G_2-essential-post-8`, `RUNG_fractions-decimals-percentages_G1-rung-post-8` | 3 parts are shaded. How much is not shaded? Circle it. | a) one quarter, b) three quarters, c) one whole | a) one quarter | "one whole" matches no mistake. | one quarter, three quarters, one third | Key: one quarter. Three quarters = named the shaded part; one third = 1 part out of the 3 shaded |
| 27 | B | G2 | `G2_G_1-standard-pre-4`, `G2_G_1-priority-pre-4`, `G2_G_1-essential-pre-4` | 1 half is shaded. How much more makes 1 whole? | 1 third, 1 half, 2 halves | 1 half | "1 third" matches no mistake. | 1 half, 1 whole, 2 | Key: 1 half. 1 whole = named the whole, not the missing part; 2 = counted the parts |
| 28 | B | G3 | `MDO-G3-A1` | Choose the multiple of 3. | 10, 24, 28 | 24 | 10 and 28 are not common mistakes for "multiple of 3". | 13, 24, 23 | 13 = "it has a 3 in it"; 23 = "it ends in 3" |
| 29 | B | G3 | `MDO-G3-B1` | Choose the multiple of 3. | 16, 21, 25 | 21 | 16 and 25 are not common mistakes. | 13, 21, 31 | 13 and 31 = "it has a 3 in it" |
| 30 | B | G4 | `G4_NF_3-standard-pre-6`, `G4_NF_3-priority-pre-6`, `G4_NF_3-essential-pre-6` | Which decimal is 9/100? Circle. | a) 0.9, b) 0.09, c) 9.0, d) 0.17 | b) 0.09 | 0.17 matches no mistake (random). | 0.9, 0.09, 9.0, 9.100 | 0.9 = hundredths read as tenths; 9.0 = ignores the denominator; 9.100 = writes top and bottom side by side |
| 31 | B | G4 | `G4_NF_3-standard-post-6`, `G4_NF_3-priority-post-6`, `G4_NF_3-essential-post-6` | Which decimal is 8/100? Circle. | a) 0.8, b) 0.08, c) 8.0, d) 0.17 | b) 0.08 | 0.17 matches no mistake (random). | 0.8, 0.08, 8.0, 8.100 | 0.8 = hundredths read as tenths; 8.0 = ignores the denominator; 8.100 = writes top and bottom side by side |
| 32 | B | G5 | `G5_MD_1-standard-post-1`, `G5_MD_1-priority-post-1`, `RUNG_measurement_G5-rung-post-1` | Circle the best estimate for the mass of an apple. | a) 150 g, b) 150 kg, c) 15 kg, d) 2 t | a) 150 g | "2 t" and "15 kg" are two of the same kind of mistake; no "too small" choice. | 150 g, 150 kg, 1.5 g | 150 kg = wrong unit (kg for g); 1.5 g = moved the decimal point |
| 33 | B | G5 | `G5_MD_3-standard-post-4`, `G5_MD_3-priority-post-2`, `G5_MD_3-essential-post-2`, `RUNG_statistics-data_G5-rung-pre-2`, `RUNG_statistics-data_G5-rung-post-2` | What is the mean of 1, 3, 5 and 7? Circle. | a) 16, b) 4, c) 5 | b) 4 | "5" matches no clear mistake. | 16, 4, 8 | 16 = added but did not divide; 8 = divided by 2, not by how many numbers |
| 34 | B | G5 | `G5_MD_1-standard-pre-3`, `G5_MD_1-standard-post-3`, `G5_MD_1-priority-pre-5`, `G5_MD_1-priority-post-5`, `G5_MD_1-essential-pre-3`, `G5_MD_1-essential-post-3` | Find the total of 1.2 kg and 800 g. Circle it. | a) 2 kg, b) 1,208 g, c) 9.2 kg, d) 2,000 kg | a) 2 kg | "1,208 g" matches no clear mistake. | 2 kg, 801.2 g, 9.2 kg, 2,000 kg | 9.2 kg = read 800 g as 8 kg; 801.2 g = added 1.2 to 800 without changing kg to g; 2,000 kg = right number, wrong unit |
| 35 | C | G1 | `G1_OA_1-standard-pre-2`, `G1_OA_1-priority-pre-2` | Which fact is related to 2 + 7 = 9? Circle it. | a) 20 + 70 = 90, b) 20 + 7 = 90, c) 2 + 70 = 90 | a) 20 + 70 = 90 | Good mistake-based choices; key does not name them. | keep | b) = scaled only the first number; c) = scaled only the second number |
| 36 | C | G3 | `G3_MD_5-essential-post-2` | What does 1 circle stand for? Circle. | a) 1 car, b) 5 cars, c) 10 cars | c) 10 cars | "5 cars" needs a reason in the key. | 1 car, 5 cars, 10 cars | 1 car = ignored the key; 5 cars = used the half-circle value |
| 37 | C | G4 | `G4_MD_2-standard-post-3`, `G4_MD_2-priority-post-1`, `G4_MD_2-essential-post-1`, `RUNG_statistics-data_G4-rung-post-3` | The 06:40 bus leaves Palm Street. Circle the time it is at the Market. | a) 06:52, b) 07:05, c) 07:15, d) 07:25 | b) 07:05 | Times may be other stops on the timetable, but the key does not say so. | keep | Name each wrong time: "read the next row", "read the next column", "added 45 minutes, not 25" |
| 38 | C | G4 | `RUNG_geometry_G4-rung-pre-7` | Circle the best estimate. | a) 40°, b) 90°, c) 140° | c) 140° | "90°" is only a mistake if the angle looks close to a right angle. | 40°, 140°, 180° | 40° = read the other scale; 180° = called a wide angle a straight angle |
| 39 | C | G4 | `G4_NF_1-standard-pre-7` | Find 4 2/5 − 3/5. Circle the answer. | 4 1/5, 3 1/5, 3 4/5 | 3 4/5 | Good mistake-based choices; key does not name them. | keep | 4 1/5 = took the small fraction from the big one; 3 1/5 = broke a whole, then subtracted the wrong way |
| 40 | C | G5 | `G5_NF_1-standard-pre-5`, `G5_NF_1-priority-pre-6`, `G5_NF_1-essential-pre-5` | Find 1/5 + 1/2. Circle the answer. | 7/10, 2/10, 2/7 | 7/10 | Good mistake-based choices; key does not name them. | keep | 2/7 = added tops and bottoms; 2/10 = added tops over the common denominator |

## All unique questions with no right option on the Form

| Grade | Item ids | Choices | Key | Kind of fault |
|---|---|---|---|---|
| G1 | `G1_G_1-standard-pre-7`, `G1_G_1-priority-pre-5` | A, B, C | C, the sphere | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| G1 | `G1_G_1-standard-post-6`, `RUNG_geometry_G1-rung-post-5` | more, fewer | A cylinder has fewer vertices than a cube | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| G1 | `G1_G_1-standard-post-7`, `G1_G_1-priority-post-5` | A, B, C | B, the cylinder | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| G1 | `G1_MD_4-standard-post-3` | a) 2 at night, b) 2 in the day, c) half past 10 at night, d) half past 10 in the morning | a) and c) | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G2 | `G2_OA_2-standard-pre-4`, `G2_OA_2-priority-pre-4` | bowl, plate | 5 | two or three questions in one item: the key is the first part |
| G2 | `G2_OA_2-standard-post-4`, `G2_OA_2-priority-post-4` | bowl, plate | 4 | two or three questions in one item: the key is the first part |
| G2 | `G2_MD_5-priority-post-1`, `G2_MD_5-essential-post-1` | blue, white, yellow, red | red and white | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G2 | `G2_MD_4-priority-pre-6`, `G2_MD_4-essential-pre-6` | 8:15 p.m., 8:15 a.m. | 8:15 p.m | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| G3 | `G3_NF_1-standard-pre-2`, `G3_NF_1-priority-pre-2`, `G3_NF_1-essential-pre-2` | A, B, C, D | A and C | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G4 | `G4_NF_3-standard-pre-4`, `G4_NF_3-priority-pre-4`, `G4_NF_3-essential-pre-4` | 6, 6 tenths, 0.06, 6 | 6/10 and 6 tenths | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G4 | `G4_NF_3-standard-post-4`, `G4_NF_3-priority-post-4`, `G4_NF_3-essential-post-4` | 9, 9 tenths, 0.09, 9 | 9/10 and 9 tenths | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G4 | `G4_OA_1-standard-pre-5`, `G4_OA_1-priority-pre-5`, `G4_OA_1-essential-pre-5` | Alternate, All odd, All even | 11, 14 | two or three questions in one item: the key is the first part |
| G5 | `G5_NBT_1-standard-pre-6`, `G5_NBT_1-priority-pre-6`, `G5_NBT_1-essential-pre-6` | 2,050,000, 2,700,001, 999,999, 3,000,000 | 2,700,001 and 3,000,000 | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G5 | `G5_NBT_1-standard-post-6`, `G5_NBT_1-priority-post-6`, `G5_NBT_1-essential-post-6` | 2,050,000, 2,800,001, 999,999, 3,000,000 | 2,800,001 and 3,000,000 | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G5 | `G5_OA_3-standard-pre-1` | 30 − 3 × 2, 2 + 4 × 4, 48 ÷ (4 − 2), (2 + 4) × 4 | (2 + 4) × 4, 48 ÷ | key cut off and incomplete (also leaves out 30 − 3 × 2 = 24); needs a checkbox item |
| G5 | `G5_OA_3-standard-post-1` | 2 + 4 × 4, 30 − 3 × 2, 48 ÷ (4 − 2), (2 + 4) × 4 | (2 + 4) × 4, 48 ÷ | key cut off and incomplete (also leaves out 30 − 3 × 2 = 24); needs a checkbox item |
| G5 | `G5_G_1-standard-pre-7`, `G5_G_1-priority-pre-5`, `G5_G_1-essential-pre-5`, `RUNG_geometry_G5-rung-pre-5` | True, False | True: a square has 4 equal sides | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| G5 | `G5_G_1-standard-pre-8`, `G5_G_1-priority-pre-6`, `G5_G_1-essential-pre-6`, `RUNG_geometry_G5-rung-pre-6` | quadrilateral, parallelogram, rectangle, rhombus, square | quadrilateral, parallelogram, rhombus | more than one right choice ("circle all"): needs a checkbox item and one accept value per choice |
| G5 | `G5_G_1-standard-post-7`, `G5_G_1-priority-post-5`, `G5_G_1-essential-post-5`, `RUNG_geometry_G5-rung-post-5` | True, False | True: a rhombus has 2 pairs of parallel sides | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| K | `K_MD_2-essential-post-1` | clip, book | the book | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| K | `K_MD_2-essential-post-2` | spoon, bucket | the spoon | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |
| K | `K_G_1-standard-pre-3`, `K_G_1-priority-pre-3`, `K_G_1-essential-pre-3` | triangle, square | 4 sides | two or three questions in one item: the key is the first part |
| K | `K_G_1-standard-pre-6`, `K_G_1-priority-pre-5`, `K_G_1-essential-pre-5`, `RUNG_geometry_K-rung-pre-5` | square, triangle | 4 sticks | two or three questions in one item: the key is the first part |
| G5 | `RUNG_geometry_G5-rung-post-3` | a) angles 90° and 95°, b) angles 60° and 60°, c) angles 120° and 70° | b) 60° and 60° | key is a longer sentence than the choice (or punctuation differs): set accept to the exact choice |

## Recommended order
1. **Counting and Place Value first** (pilot): add mistake names to every CPV choice question and replace the PK "next number" choices (rows 1 to 4 in the table).
2. Fix every key that is not one of its choices, and turn "circle all" items into checkbox questions. Do this **before the Google Forms are built**, or the Forms will mark right answers wrong.
3. Replace the random choices in G4 and G5 number questions.
4. Add the `mistakes` field to all 210 questions and print it on the key pages; weekly quizzes should use the same field from the start.
