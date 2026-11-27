# CCSS domain tests: problem types our lessons must add

Update 27 Nov (decimals start where the CCSS starts them): G4 decimal targets now point at the lessons on the new G4 calendar (G3 tenths/hundredths lessons copied into G4 W17-W20); there are no Grade 3 decimal lessons or tests.

Teacher request (Tim, 24 Nov): every skill on our CCSS domain tests is explicitly taught AND practised in the lessons, in the same problem format. Source: the site's red "DOMAIN EXAM" rows (window.DOMAIN_TESTS in index.html) link one PDF per grade, "Grade N Math Assessments.pdf" on the shared drive (one 2-page test per domain + answer key). Every item was read from the answer-key pages. Full item list: `coverage.json` (256 rows) in this folder.

How to read this: lessons are listed by grade and week. Each bullet is one test problem type the lesson must ADD (teach in We Do, practise in You Do / Exit, or Extra Practice as marked), with one example item in our style. "unbuilt:" = the lesson is on the site calendar but has no def yet: build it WITH these types. Write every fraction stacked (a/b below is only shorthand for this file), money in QR/dh, short SPED/ELL sentences, one command verb per prompt.

## Summary per grade

| Grade | Test items | Covered | Partly | Not covered |
|---|---|---|---|---|
| K | 30 | 13 | 13 | 4 |
| G1 | 40 | 17 | 13 | 10 |
| G2 | 40 | 19 | 12 | 9 |
| G3 | 51 | 25 | 14 | 12 |
| G4 | 55 | 25 | 13 | 17 |
| G5 | 40 | 15 | 11 | 14 |
| **All** | **256** | **114** | **76** | **66** |

Per test (covered / partly / not covered):

| Grade | Test (exam week) | Items | C | P | N |
|---|---|---|---|---|---|
| K | Counting & Cardinality Test (W10) | 8 | 4 | 4 | 0 |
| K | Number & Operations in Base Ten Test (W21) | 3 | 0 | 1 | 2 |
| K | Operations & Algebraic Thinking Test (W18) | 8 | 4 | 4 | 0 |
| K | Measurement & Data Test (W25) | 5 | 2 | 1 | 2 |
| K | Geometry Test (W30) | 6 | 3 | 3 | 0 |
| G1 | Number & Operations in Base Ten Test (W12) | 12 | 8 | 4 | 0 |
| G1 | Operations & Algebraic Thinking Test (W04) | 12 | 5 | 3 | 4 |
| G1 | Measurement & Data Test (W25) | 8 | 2 | 0 | 6 |
| G1 | Geometry Test (W20) | 8 | 2 | 6 | 0 |
| G2 | Number & Operations in Base Ten Test (W09) | 12 | 6 | 4 | 2 |
| G2 | Operations & Algebraic Thinking Test (W13) | 10 | 5 | 4 | 1 |
| G2 | Measurement & Data Test (W25) | 11 | 5 | 3 | 3 |
| G2 | Geometry Test (W30) | 7 | 3 | 1 | 3 |
| G3 | Number & Operations in Base Ten Test (W19) | 12 | 8 | 4 | 0 |
| G3 | Operations & Algebraic Thinking Test (W07) | 12 | 4 | 4 | 4 |
| G3 | Number & Operations: Fractions Test (W11) | 11 | 7 | 4 | 0 |
| G3 | Measurement & Data Test (W28) | 10 | 4 | 2 | 4 |
| G3 | Geometry Test (W30) | 6 | 2 | 0 | 4 |
| G4 | Number & Operations in Base Ten Test (W08) | 11 | 4 | 5 | 2 |
| G4 | Operations & Algebraic Thinking Test (W11) | 12 | 11 | 1 | 0 |
| G4 | Number & Operations: Fractions Test (W21) | 12 | 7 | 2 | 3 |
| G4 | Measurement & Data Test (W32) | 10 | 2 | 3 | 5 |
| G4 | Geometry Test (W25) | 10 | 1 | 2 | 7 |
| G5 | Number & Operations in Base Ten Test (W09) | 8 | 2 | 3 | 3 |
| G5 | Operations & Algebraic Thinking Test (W13) | 6 | 6 | 0 | 0 |
| G5 | Number & Operations: Fractions Test (W19) | 12 | 3 | 3 | 6 |
| G5 | Measurement & Data Test (W28) | 9 | 2 | 3 | 4 |
| G5 | Geometry Test (W30) | 5 | 2 | 2 | 1 |

## Patterns across grades (fix once, everywhere)

- **Vertical (column) layout for + and −.** The G1, G2 and G3 tests set many facts and 2-digit sums in columns (number over number, sign, line). Our K-G1 lessons are almost all horizontal; only K_Add_subtract_within_5_column and the G2 2.NBT.B.7 lessons use columns. Add a column item to each G1/G2 add-subtract lesson listed below.
- **Whole units not built before their exam.** G1 MD (time, ordering lengths, tally tables), G2 MD (time, money, picture graphs), G2 G (halves/thirds/fourths), G3 G (quadrilaterals), G3 MD (time, bar graphs, perimeter), G4 NBT W01-W04 (6-digit place value, compare, round, column +/−), G4 G angle/parallel lessons, G5 NF W14-W15 (unlike denominators) and G5 MD volume W23 are unbuilt. Their test items are "not covered" until those lessons are built with the types below.
- **Built but not on the calendar.** G2_Equivalent_fractions_as_bar_models, G2_Equivalent_fractions_on_a_number_line, G3_Hundredths_as_decimals, G3_Multiply_a_3_digit_number_by_a_1_digit_number, G4_Inverse_operations_add_sub, G1_Compare_number_sentences, G1_Missing_number_problems, G1_Unit_fractions, K_Groups_of_tens_and_ones and several K subtraction lessons exist as defs but no site week links to them (title mismatch or not scheduled). Some cover test items: link or reschedule them.
- **Multiple choice and "circle ALL".** Tests use a) b) c) d) choices and "circle all the ..." (K describing words, G1 rectangles, G1 fraction words, G2 estimate, G4 estimate, G4/G5 "which number has a digit worth 10 times / 1/10"). Our lessons mostly use 2-choice circles. Add at least one 3-4 choice item where listed.
- **"Explain" items.** G2 (explain 325 = 300 + 20 + 5), G5 NBT (explain the powers-of-10 pattern) and G5 NF (explain which product is greater) ask for a written reason. Give a sentence frame.
- **US money on the G2 test** (dollar bills, quarters, dimes, $3.78) and dollars in G4 OA: lessons stay QR/dh by rule; Tim to decide whether the test item is swapped to QR. G2_Add_up_to_four_two_digit_numbers we4/yo6 still use ¢: change to dh.
- **Answer-key errors on the tests:** G3 OA "Ava planted 8 rows of 4 seeds" key says 5 (should be 32); G4 OA "how many buses" key says "60 chocolate cones" (should be 6 buses); G4 OA "4 slices per students" (typo).

## Kindergarten

### unbuilt: Count objects (K W01, K.CC.B.5)

For: Counting & Cardinality Test W10

- **CC test Q3** (K.CC.A.3, partly): Count a picture set and write the numeral (How many crayons?). Add in: You Do + Exit. Why: Support lessons count pictures but students CIRCLE the number; the test asks them to WRITE the numeral on a line.; now only in: PK_Find_6_7_and_8, PK_Find_9_and_10 (K W01 support)
  - Example: Count the crayons. Write the number. [8 crayons in 2 columns] ___ (answer: 8)

### unbuilt: Represent objects (K W01, K.CC.A.3/K.CC.B.4)

For: Counting & Cardinality Test W10

- **CC test Q4** (K.CC.B.4, partly): Domino: count the dots on both halves and write the total (What number is shown?). Add in: We Do + You Do. Why: Dominoes are used to order or spot doubles, not to count both halves and write the total.; now only in: K_Doubles, PK_Compare_numbers_to_10
  - Example: Count all the dots. Write the number. [domino 5 | 7] ___ (answer: 12)

### unbuilt: Count within 20 (K W05, K.CC.B.5)

For: Counting & Cardinality Test W10

- **CC test Q6** (K.CC.B.5, partly): Count scattered pictures and write how many (frogs, scattered arrangement). Add in: You Do. Why: Scattered sets only to 5; test has 11 scattered frogs.; now only in: PK_Subitise_4_and_5
  - Example: Count the frogs. Write how many. [11 frogs, scattered, not in rows] ___ (answer: 11)

### K_Count_from_20_to_50 (K W07, K.CC.A.1, 1.NBT.A.1)

For: Counting & Cardinality Test W10

- **CC test Q1** (K.CC.A.1, partly): Rote count: write the numbers 1 to 20 in order on blank lines. Add in: You Do. Why: Number tracks only start mid-sequence; no "write 1 to 20 from the start on blank lines".; now only in: K_Count_from_20_to_50
  - Example: Write the numbers 1 to 20. [4 blank lines, 5 boxes on each line] (answer: 1, 2, 3 ... 20)

### K_Number_bonds_within_10 (K W11, K.OA.A.3)

For: Operations & Algebraic Thinking Test W18

- **OA test Q4** (K.OA.A.3, partly): Draw circles to show a different way to make 8 (__ + __ = 8). Add in: You Do. Why: Students draw the missing part, but never draw their OWN different way to make a number.; now only in: PK_Composition, PK_Bonds_to_10_2_parts
  - Example: Draw circles. Show a different way to make 8. ___ + ___ = 8 (answer: e.g. 5 + 3)

### K_Number_bonds_to_10 (K W12, K.OA.A.4)

For: Operations & Algebraic Thinking Test W18

- **OA test Q6** (K.OA.A.4, partly): Cubes + __ = ten rod (how many more cubes make 10). Add in: You Do. Why: Bonds to 10 shown on ten frames, not cubes next to a ten rod.; now only in: K_Number_bonds_to_10
  - Example: How many more cubes make 10? [5 cubes] + ___ = [ten rod] (answer: 5)

### K_Subtraction_take_away_cross_out (K W14 on the site calendar, not linked to this def, K.OA.A.1)

For: Operations & Algebraic Thinking Test W18

- **OA test Q1** (K.OA.A.1, partly): Subtraction shown with cube pictures: picture - picture = __. Add in: You Do. Why: Take-away with counters and words; not a picture-minus-picture number sentence (cubes − cubes = __).; now only in: K_Subtraction_take_away_How_many_left, K_Subtraction_take_away_cross_out
  - Example: Count. Write the answer. [5 cubes] − [4 cubes] = ___ (answer: 1)

### unbuilt: Add or subtract 1 or 2 (K W15, K.OA.A.5)

For: Operations & Algebraic Thinking Test W18

- **OA test Q7** (K.OA.A.5, partly): Fluency: add and subtract within 5, horizontal (4+1, 3-3). Add in: Exit. Why: Within-5 facts are practised in columns with pictures; add a quick horizontal mixed set without pictures.; now only in: K_Add_subtract_within_5_column
  - Example: Write the answer. 4 + 1 = ___ 3 − 3 = ___ (answers: 5, 0)

### unbuilt: Understand 14, 15 and 16 (K W18, K.NBT.A.1)

For: Number & Operations in Base Ten Test W21

- **NBT test Q2** (K.NBT.A.1, not covered): Missing addend equation 10 + __ = teen number. Add in: You Do + Exit. Why: No 10 + __ = teen equation in any K lesson.
  - Example: Write the missing number. 10 + ___ = 14 (answer: 4)

### unbuilt: Understand 17, 18 and 19 (K W19, K.NBT.A.1)

For: Number & Operations in Base Ten Test W21

- **NBT test Q3** (K.NBT.A.1, not covered): Two ten frames (full ten + partial) written as 10 + __ = __ (write the ones part / total). Add in: We Do + You Do. Why: No full ten frame + part ten frame written as 10 + __ = __.
  - Example: Look at the ten frames. Write the number. [full ten frame] + [ten frame with 7] = ___ (answer: 17)

### K_Groups_of_tens_and_ones (K W20 on the site calendar, not linked to this def, K.NBT.A.1, 1.NBT.B.2)

For: Number & Operations in Base Ten Test W21

- **NBT test Q1** (K.NBT.A.1, partly): Base-ten blocks (1 ten rod + ones): How many tens? How many ones? write __ ten(s) __ ones. Add in: We Do + You Do. Why: Tens and ones from counters/pencils; no ten ROD + unit CUBE pictures, no "__ ten(s) __ ones" frame for teen numbers.; now only in: K_Groups_of_tens_and_ones
  - Example: How many tens? How many ones? [1 ten rod and 6 cubes] ___ ten ___ ones (answer: 1 ten 6 ones)

### K_Sort_count_find_total (K W21, K.MD.B.3, K.CC.B.5)

For: Measurement & Data Test W25

- **MD test Q5** (K.MD.B.3, partly): Sort by colouring (bikes yellow, planes blue, boats green), then count each category and the total. Add in: You Do. Why: Groups are already sorted in hoops; the test gives ONE mixed row to sort by coloring, then count each kind and the total.; now only in: K_Sort_count_find_total
  - Example: Color the cars red. Color the boats blue. [mixed row of 3 cars and 4 boats] How many cars? ___ How many boats? ___ How many in all? ___ (answers: 3, 4, 7)

### unbuilt: Compare lengths and heights (K W21) + Heavier and lighter (K W22)

For: Measurement & Data Test W25

- **MD test Q1** (K.MD.A.1, not covered): Circle all describing words (short/long/heavy/light/large/small) for a pictured object (barn). Add in: You Do + Exit. Why: No "circle ALL the words that describe ..." (multi-select attributes).
  - Example: Circle all the words for the elephant. [elephant] short / long / heavy / light / large / small (answer: heavy, large, long)
- **MD test Q2** (K.MD.A.1, not covered): Circle all describing words for a pictured object (butterfly). Add in: You Do + Exit. Why: No "circle ALL the words that describe ..." (multi-select attributes).
  - Example: Circle all the words for the butterfly. [butterfly] short / long / heavy / light / large / small (answer: light, small, short)

### unbuilt: Describe position - above and below (K W26, K.G.A.1)

For: Geometry Test W30

- **G test Q1** (K.G.A.1, partly): Position words: circle the correct word (below / behind) for a picture. Add in: You Do + Exit. Why: Position words are spoken; no "circle the correct word" written choice.; now only in: PK_Describe_position (K W30), PK_Describe_positions
  - Example: Look at the cat. Circle the word. The cat is (below / behind) the table. [cat under table] (answer: below)

### unbuilt: Recognise and name 3D shapes (K W27, K.G.A.3)

For: Geometry Test W30

- **G test Q3** (K.G.A.3, partly): Colour flat (2-D) shapes blue and solid (3-D) shapes red. Add in: You Do + Exit. Why: Flat faces on solids are found, but shapes are never sorted flat (2-D) vs solid (3-D).; now only in: K_Recognise_and_name_2D_shapes, PK_Find_2_D_shapes_within_3_D_shapes
  - Example: Color the flat shapes blue. Color the solid shapes red. [triangle, cube, hexagon, prism] (answer: triangle, hexagon blue; cube, prism red)

### K_Recognise_and_name_2D_shapes (K W28 on the site calendar, not linked to this def, K.G.A.2, K.G.A.3)

For: Geometry Test W30

- **G test Q2** (K.G.A.2, partly): Colour-by-shape: triangles red, squares blue, rectangles green, circles yellow (shapes in different orientations/sizes). Add in: You Do. Why: Students color ONE kind of shape; the test colors 4 kinds by a key, with turned and different-size shapes.; now only in: K_Recognise_and_name_2D_shapes, PK_Identify_and_name_circles_and_triangles
  - Example: Color the shapes. Triangles red. Squares blue. Rectangles green. Circles yellow. [10 mixed shapes, some turned] 

## Grade 1

### unbuilt: Add and subtract 1s (G1 W01) / Subtraction - counting back (G1 W02, 1.OA.C.5)

For: Operations & Algebraic Thinking Test W04

- **OA test Q7** (1.OA.C.5, not covered): Count on / count back: start at 5 and count up 7; start at 19 count down 13. Add in: We Do + You Do. Why: No "Start at __ and count up/down __. Where do you end?" items.
  - Example: Start at 19. Count back 13. Where do you end? [number line 0-20] ___ (answer: 6)

### unbuilt: Bonds to 10 / Subtract across 10 (G1 W01/W03, 1.OA.C.6)

For: Operations & Algebraic Thinking Test W04

- **OA test Q8** (1.OA.C.6, not covered): Add/subtract within 20 in vertical column format (6+2, 7-4, 14-8). Add in: Exit + Extra Practice. Why: No within-20 facts in column (vertical) form in G1.
  - Example: Add or subtract. [6 over + 2] [7 over − 4] [14 over − 8] (answers: 8, 3, 6)

### unbuilt: Related facts (G1 W01, 1.OA.B.4)

For: Operations & Algebraic Thinking Test W04

- **OA test Q6** (1.OA.B.4, partly): Subtraction as unknown addend: __+7=13 paired with 13-7=__. Add in: You Do. Why: Fact families are shown, but not the paired "_ + 7 = 13 so 13 − 7 = _" think-addition format.; now only in: K_Fact_families_the_eight_facts (G1 W06)
  - Example: Fill in the blanks. ___ + 7 = 13 and 13 − 7 = ___ (answers: 6, 6)

### unbuilt: Add by making 10 (G1 W02, 1.OA.C.6)

For: Operations & Algebraic Thinking Test W04

- **OA test Q9** (1.OA.C.6, partly): Make ten: '5 + 6 is the same as 10 + __'. Add in: You Do. Why: Make-ten steps are written (8 + 2 = 10, 10 + 2 = 12) but not the "is the same as 10 + __" sentence.; now only in: G1_Add_across_a_10
  - Example: Fill in the blank. 9 + 7 is the same as 10 + ___ (answer: 6)

### unbuilt: Add three 1-digit numbers (G1 W02, 1.OA.A.2)

For: Operations & Algebraic Thinking Test W04

- **OA test Q3** (1.OA.A.2, not covered): Word problem adding three numbers. Add in: We Do + You Do. Why: No word problem that adds three numbers.
  - Example: Ali has 6 red crayons, 6 blue crayons and 5 green crayons. How many crayons does Ali have? ___ + ___ + ___ = ___ (answer: 17)
- **OA test Q5** (1.OA.B.3, not covered): Add three numbers and missing addend: 5+4+7=__, 5+__=16. Add in: You Do + Exit. Why: No "5 + 4 + 7 = _" or "5 + _ = 16" practice.
  - Example: Add. 9 + 2 + 3 = ___ (answer: 14). Find the missing number. 9 + ___ = 14 (answer: 5)

### G1_Compare_number_sentences (G1 W03 on the site calendar, not linked to this def, 1.OA.D.7)

For: Operations & Algebraic Thinking Test W04

- **OA test Q11** (1.OA.D.7, partly): True/false equations (17 = 12 + 6; 20 - 7 = 8 + 5; 8 + 8 = 11 + 5). Add in: You Do + Exit. Why: Students compare with <, >, = and "Is Tommy right?", but never mark an equation True or False with the total alone on the left (17 = 12 + 6).; now only in: G1_Compare_number_sentences
  - Example: Circle True or False. 20 − 7 = 8 + 5 (answer: True). 17 = 12 + 6 (answer: False)

### unbuilt: Count objects to 100 by making 10s (G1 W04, 1.NBT.A.1)

For: Number & Operations in Base Ten Test W12

- **NBT test Q2** (1.NBT.A.1, partly): Count a large set of unit cubes (rows of 10, last rows partial) and write how many. Add in: You Do + Exit. Why: Students count bundles/cubes in 2s or 10s, but never a big picture of single cubes in rows of 10 with a partial last row to count and write.; now only in: K_20_30_40_and_50, G1_Count_in_2s_5s_and_10s
  - Example: Count the cubes. Write how many. [4 rows of 10 cubes and 1 row of 8] ___ (answer: 48)

### G1_10_more_10_less (G1 W10, 1.NBT.C.5)

For: Number & Operations in Base Ten Test W12

- **NBT test Q9** (1.NBT.C.5, partly): Mentally add/subtract 10, vertical column (13+10, 72-10). Add in: You Do. Why: 10 more / 10 less only in horizontal or table form; test also asks 13 + 10 and 72 − 10 in a column.; now only in: G1_10_more_10_less
  - Example: Add or subtract. [13 over + 10, line] [72 over − 10, line] (answers: 23, 62)

### G1_Add_and_subtract_10s (G1 W10, 1.NBT.C.4, 1.NBT.C.6)

For: Number & Operations in Base Ten Test W12

- **NBT test Q11** (1.NBT.C.6, partly): Subtract multiples of 10, vertical column (60-40, 80-30). Add in: You Do. Why: Subtract tens only horizontally; test has 60 − 40 and 80 − 30 in columns.; now only in: G1_Add_and_subtract_10s
  - Example: Subtract. [60 over − 40, line] (answer: 20)

### G1_Add_two_2digit_across_10 (G1 W11, 1.NBT.C.4)

For: Number & Operations in Base Ten Test W12

- **NBT test Q7** (1.NBT.C.4, partly): Add 2-digit + 1-digit and 2-digit + multiple of 10, vertical column format (with regroup 27+6). Add in: We Do + You Do. Why: All addition is horizontal or part-whole; no vertical (column) layout with the + sign and line, which the test uses.; now only in: G1_Add_across_a_10, G1_Add_two_2digit_across_10
  - Example: Add. Write the answer under the line. [27 over + 6, line] (answer: 33)  and  [44 over + 50] (answer: 94)

### G1_Sort_2D_shapes (G1 W13, 1.G.A.1, K.G.B.4)

For: Geometry Test W20

- **G test Q2** (1.G.A.1, partly): Circle all the rectangles among mixed shapes (incl. rotated square, parallelogram distractor). Add in: You Do. Why: Students sort into 2 named groups; never "circle ALL the rectangles" in a mixed set with turned squares and parallelogram/trapezoid look-alikes.; now only in: G1_Sort_2D_shapes
  - Example: Circle all the rectangles. [9 shapes: turned square, square, long rectangle, parallelogram, trapezoid, triangle, octagon, pentagon] (answer: the squares and rectangles)
- **G test Q3** (1.G.A.1, partly): Multiple choice: what word best describes this shape (triangle/trapezoid/square). Add in: Exit. Why: "Is it a triangle?" yes/no, but no multiple choice "Which word best describes this shape?"; now only in: G1_Draw_2D_shapes, G1_Sort_2D_shapes
  - Example: Which word names this shape? Circle it. [triangle] a) triangle b) trapezoid c) square (answer: a)

### G1_Compose_and_recompose_shapes (G1 W15, 1.G.A.2)

For: Geometry Test W20

- **G test Q4** (1.G.A.2, partly): Draw lines inside a hexagon to show it made from given shapes (triangles + rhombus). Add in: We Do + You Do. Why: Students circle what 2 shapes make or count pieces; they never DRAW lines inside a big shape to show the given pieces.; now only in: G1_Compose_and_recompose_shapes
  - Example: Draw lines in the hexagon. Show 4 triangles and 1 rhombus. [hexagon + dashed pieces] (answer: lines drawn)
- **G test Q5** (1.G.A.2, partly): Draw lines inside a circle to show it made from a half circle and two quarter circles. Add in: You Do. Why: As above, with a circle made of 1 half circle and 2 quarter circles.; now only in: G1_Compose_and_recompose_shapes
  - Example: Draw lines in the circle. Show 1 half circle and 2 quarter circles.

### unbuilt: Recognise a half (G1 W16, 1.G.A.3)

For: Geometry Test W20

- **G test Q7** (1.G.A.3, partly): Multiple choice: portion shaded of a circle (one half). Add in: You Do. Why: Same word multiple choice for a half circle.; now only in: G1_Recognise_the_equivalence_of_a_half_and_two_quarters
  - Example: How much is shaded? Circle it. [circle, half shaded] A. one quarter B. two quarters C. one half D. one whole (answer: C)

### unbuilt: Recognise three quarters (G1 W18, 1.G.A.3)

For: Geometry Test W20

- **G test Q6** (1.G.A.3, partly): Multiple choice: portion shaded (one quarter/two quarters/three quarters/one whole). Add in: You Do + Exit. Why: Fractions are written as numbers (1 over 4); the test uses WORD choices (one quarter, two quarters, three quarters, one whole) and a fully shaded whole.; now only in: G1_Unit_fractions, G1_Recognise_the_equivalence_of_a_half_and_two_quarters
  - Example: How much is shaded? Circle it. [rectangle in 4 parts, 4 shaded] A. one quarter B. two quarters C. three quarters D. one whole (answer: D)

### unbuilt: Order lengths and heights (G1 W21, 1.MD.A.1)

For: Measurement & Data Test W25

- **MD test Q1** (1.MD.A.1, not covered): Order three lines (dotted segments) by length smallest to largest, letters A/B/C. Add in: We Do + You Do. Why: No lesson orders 3 lines by length (letters A, B, C).
  - Example: Order the lines from shortest to longest. Write the letters. [A long, B medium, C short] ___, ___, ___ (answer: C, B, A)
- **MD test Q2** (1.MD.A.1, not covered): Order three bars by length smallest to largest. Add in: You Do. Why: Same as above with bars.
  - Example: Order the bars from shortest to longest. [3 bars A, B, C] (answer: C, B, A)
- **MD test Q3** (1.MD.A.1, not covered): Order three lines largest to smallest (reversed direction). Add in: Exit. Why: Order longest to shortest (reverse direction).
  - Example: Order the lines from longest to shortest. ___, ___, ___

### unbuilt: O'clock and half past (G1 W22, 1.MD.B.3)

For: Measurement & Data Test W25

- **MD test Q6** (1.MD.B.3, not covered): Read an analog clock to the hour and half hour (10:30, 2:00). Add in: We Do + You Do. Why: No G1 time lesson built.
  - Example: What time does the clock show? [clock at half past 10] ___ (answer: 10:30)
- **MD test Q7** (1.MD.B.3, not covered): Draw hands on an analog clock for a digital time (4:30). Add in: You Do + Exit. Why: No "draw the hands" for a digital time.
  - Example: Draw the hands. Show 4:30. [digital 4:30 and blank clock] (answer: short hand between 4 and 5, long hand on 6)

### unbuilt: Tables / Make tally charts (G1 W23, 1.MD.C.4)

For: Measurement & Data Test W25

- **MD test Q8** (1.MD.C.4, not covered): Count a picture set of shapes into a tally table (square/triangle/circle), then: which is more, total, how many more. Add in: We Do + You Do. Why: No G1 data lesson built.
  - Example: Count the shapes. Fill in the table. [mixed squares, triangles, circles] Then: Are there more triangles or squares? How many shapes in all? How many more squares than circles?

## Grade 2

### G2_Hundreds (G2 W01 on the site calendar, not linked to this def, 2.NBT.A.1)

For: Number & Operations in Base Ten Test W09

- **NBT test Q3** (2.NBT.A.1, partly): How many groups of 100 can be made from these tens rods? (10 tens = 1 hundred). Add in: You Do. Why: "10 tens = 100" is shown, but students never take a picture of loose tens rods and say how many groups of 100 can be made.; now only in: G2_Hundreds
  - Example: Count the tens. How many groups of 100 can you make? [15 tens rods] ___ (answer: 1, with 5 tens left)

### G2_Read_write_numbers_to_1000 (G2 W02, 2.NBT.A.3)

For: Number & Operations in Base Ten Test W09

- **NBT test Q12** (2.NBT.B.9, not covered): Explain why 325 = 300 + 20 + 5 (written explanation of place value). Add in: Exit. Why: No written "Explain why" place-value item.
  - Example: Explain why 325 = 300 + 20 + 5. Use the frame: "325 has ___ hundreds, ___ tens and ___ ones. 300 + 20 + 5 shows the same ___." 

### unbuilt: Find 1, 10 or 100 more or less (G2 W02, 2.NBT.B.8)

For: Number & Operations in Base Ten Test W09

- **NBT test Q11** (2.NBT.B.8, partly): Mentally add/subtract 10 or 100 to 3-digit numbers incl. crossing (197+10, 853-100, 218-10). Add in: You Do + Exit. Why: Only a G3 lesson; nothing in the G2 unit. Test crosses a hundred (197 + 10) and a ten (218 − 10).; now only in: G3_Find_1_10_100_1000_more_or_less (G3 only)
  - Example: Add or subtract. 197 + 10 = ___ (207). 853 − 100 = ___ (753). 218 − 10 = ___ (208)

### G1_Count_in_2s_5s_and_10s (G2 W03, 1.NBT.A.1, 2.NBT.A.2)

For: Number & Operations in Base Ten Test W09

- **NBT test Q5** (2.NBT.A.2, partly): Skip-count sequences within 1000 by 1s, 5s, 10s, 100s (non-zero start: 58,63; 372,382 crossing 400). Add in: You Do + Exit. Why: Skip counts start on multiples (5, 10, 15). The test starts OFF the multiple (58, 63, ...; 372, 382, ...) and counts by 100s within 1,000.; now only in: G1_Count_in_2s_5s_and_10s (G2 W03), G2_Count_in_50s, G2_Multiples_of_10
  - Example: Count by 10s. 372, 382, ___, ___, ___, ___ (answer: 392, 402, 412, 422). Count by 100s. 219, 319, ___, ___ (answer: 419, 519)

### unbuilt: Compare numbers to 1,000 (G2 W03, 2.NBT.A.4)

For: Number & Operations in Base Ten Test W09

- **NBT test Q7** (2.NBT.A.4, not covered): Compare two 3-digit numbers with >, <, = (476 vs 467, 153 vs 160). Add in: We Do + You Do + Exit. Why: No G2 lesson compares 3-digit numbers with >, <, =.
  - Example: Write >, < or =. 476 ___ 467 (answer: >). 153 ___ 160 (answer: <)

### G1_Subtract_two_2digit_across_10 (G2 W07, 1.NBT.C.6, 2.NBT.B.5)

For: Number & Operations in Base Ten Test W09

- **NBT test Q8** (2.NBT.B.5, partly): Vertical 2-digit add with regroup and subtract with regroup (47+25, 82-39). Add in: We Do + You Do. Why: 2-digit add/subtract with exchange is done with base 10 and ones/tens steps, not in the vertical column the test uses.; now only in: G1_Add_two_2digit_across_10 (G2 W06), G1_Subtract_two_2digit_across_10 (G2 W07)
  - Example: Subtract. [82 over − 39, line] (answer: 43). Add. [47 over + 25, line] (answer: 72)

### G2_Add_up_to_four_two_digit_numbers (G2 W09, 2.NBT.B.6)

For: Operations & Algebraic Thinking Test W13

- **OA test Q3** (2.OA.A.1, partly): Word problem adding three 2-digit numbers (25+32+19). Add in: You Do. Why: Three/four addends are bare sums (and one money item); add a 3-addend word problem.; now only in: G2_Add_up_to_four_two_digit_numbers
  - Example: Noor plants 25 roses, 32 tulips and 19 lilies. How many flowers does Noor plant? (answer: 76 flowers)

### G2_Apply_number_bonds_within_10 (G2 W09, 2.OA.B.2)

For: Operations & Algebraic Thinking Test W13

- **OA test Q5** (2.OA.B.2, partly): Fluency within 20, horizontal (2+17, 16-8, 6+9). Add in: Exit. Why: Bonds are scaled to tens/hundreds; no quick mixed within-20 fact set.; now only in: G2_Apply_number_bonds_within_10
  - Example: Add or subtract. 2 + 17 = ___ 16 − 8 = ___ 6 + 9 = ___ (19, 8, 15)
- **OA test Q4** (2.OA.B.2, not covered): Fluency within 20, vertical column format (7+3, 18-6, 5+8, 9-6, 4+3, 13-7). Add in: Extra Practice + Exit. Why: No within-20 facts in vertical (column) form.
  - Example: Add or subtract. [7 over + 3] [18 over − 6] [13 over − 7] (answers: 10, 12, 6)

### G2_Use_arrays (G2 W10, 2.OA.C.4)

For: Operations & Algebraic Thinking Test W13

- **OA test Q10** (2.OA.C.4, partly): Draw an array for a repeated addition sentence (3+3+3+3+3=15). Add in: You Do. Why: Students draw arrays for a multiplication (5 × 3), not from a repeated addition sentence.; now only in: G2_Use_arrays
  - Example: Draw an array for 3 + 3 + 3 + 3 + 3 = 15. (answer: 5 rows of 3)

### G2_Odd_and_even_numbers (G2 W12, 2.OA.C.3)

For: Operations & Algebraic Thinking Test W13

- **OA test Q8** (2.OA.C.3, partly): Doubles: what number fills both blanks (__ + __ = 6; __ + __ = 14). Add in: You Do. Why: Doubles go forward (6 + 6 = _); test asks for the SAME number in both blanks (_ + _ = 14) to show an even number.; now only in: G2_Doubling_and_halving
  - Example: Write the same number in both boxes. ___ + ___ = 14 (answer: 7 + 7)

### unbuilt: Compare lengths (G2 W15, 2.MD.A.4)

For: Measurement & Data Test W25

- **MD test Q5** (2.MD.A.4, partly): Measure length and width of your paper in cm and find the difference. Add in: You Do. Why: Differences are found from GIVEN lengths; students never measure two real lengths and subtract.; now only in: G2_Solve_longer_by_problems_bar_models
  - Example: Measure the length and the width of your book in cm. Write both. Find the difference. Length ___ cm Width ___ cm Difference ___ cm

### G2_Measure_estimate_inches_feet (G2 W17, 2.MD.A.3)

For: Measurement & Data Test W25

- **MD test Q4** (2.MD.A.3, partly): Estimate length: multiple choice best unit for a guitar (3 cm/3 in/3 ft/3 m). Add in: Exit. Why: "Circle the better unit" (2 choices); test gives 4 choices with the same number (3 cm / 3 inches / 3 feet / 3 meters).; now only in: G2_Measure_estimate_inches_feet
  - Example: Estimate the length of a door. Circle it. a) 2 cm b) 2 inches c) 2 feet d) 2 meters (answer: d)

### G2_Solve_longer_by_problems_bar_models (G2 W18, 2.MD.B.5)

For: Measurement & Data Test W25

- **MD test Q6** (2.MD.B.5, partly): Word problem on a football field: start 17-yard line, run x yards, stop at 54 (unknown change). Add in: You Do. Why: Compare-type only; the test is start-change-end on a field with an unknown change.; now only in: G2_Solve_longer_by_problems_bar_models
  - Example: Ali starts on the 17-meter line. He runs to the 54-meter line. How far does he run? 17 + ? = 54 (answer: 37 m)

### unbuilt: Count money - pence (G2 W19, 2.MD.C.8)

For: Measurement & Data Test W25

- **MD test Q9** (2.MD.C.8, not covered): Money: total of dollar bills, quarters, dimes, nickel, pennies (written list, no pictures) in $ notation. Add in: We Do + You Do. Why: No G2 money lesson built. Test uses US bills/coins and $; our lessons must use QR/dh (Tim to decide whether the test item is swapped).
  - Example: How much money? [QR 1 note, QR 1 note, 25 dh, 25 dh, 10 dh, 5 dh, 1 dh] (answer: QR 2 and 66 dh; G2 rule: count in dirhams)

### unbuilt: Tell the time to 5 minutes (G2 W20, 2.MD.C.7)

For: Measurement & Data Test W25

- **MD test Q8** (2.MD.C.7, not covered): Draw hands on an analog clock for a digital time to 5 minutes (10:40). Add in: We Do + You Do + Exit. Why: No G2 time lesson built.
  - Example: Draw the hands. Show 10:40. [digital 10:40 + blank clock] (answer: short hand between 10 and 11, long hand on 8)

### unbuilt: Draw pictograms (G2 W23, 2.MD.D.10)

For: Measurement & Data Test W25

- **MD test Q11** (2.MD.D.10, not covered): Draw a picture graph from a table (1 symbol = 1 vote), then: total surveyed and how many more. Add in: We Do + You Do. Why: No G2 pictogram/bar graph lesson built.
  - Example: Draw a picture graph. Blue 6, Yellow 7, Green 5, Red 2. [1 circle = 1 vote] Then: How many children voted? How many more chose yellow than red? (20, 5)

### unbuilt: Understand the denominators of unit fractions (G2 W26, 2.G.A.3)

For: Geometry Test W30

- **G test Q5** (2.G.A.3, not covered): Name the partition: is the shape split into halves, thirds, or fourths?. Add in: We Do + You Do. Why: No G2 lesson uses the words halves / thirds / fourths for equal shares.
  - Example: Is the shape split into halves, thirds or fourths? [rectangle in 3 equal parts] (answer: thirds)
- **G test Q6** (2.G.A.3, not covered): Draw a circle and split it into equal fourths. Add in: Exit. Why: No "draw a circle and split it into equal fourths".
  - Example: Draw a circle. Split it into 4 equal parts (fourths).

### unbuilt: Understand the whole (G2 W27, 2.G.A.3)

For: Geometry Test W30

- **G test Q7** (2.G.A.3, not covered): True/false: each shaded amount is equal (same-size wholes partitioned differently). Add in: You Do. Why: No item on equal shares of identical wholes that look different, judged True/False.
  - Example: True or False? The shaded parts are the same amount. [two same squares: one quarter as a square, one quarter as a thin strip] (answer depends on picture; test answer False)

### unbuilt: Recognise and describe 2D shapes (G2 W28, 2.G.A.1)

For: Geometry Test W30

- **G test Q1** (2.G.A.1, partly): Identify/name shapes (rectangle, pentagon, cube, square). Add in: You Do. Why: Shapes are drawn and counted but never just NAMED from a picture (rectangle, pentagon, cube, square).; now only in: G1_Draw_2D_shapes (G2 W16), G1_Count_faces_on_3D_shapes
  - Example: Write the name of each shape. [rectangle] [pentagon] [cube] [square]

## Grade 3

### unbuilt: Sharing and grouping (G3 W01, 3.OA.A.2)

For: Operations & Algebraic Thinking Test W07

- **OA test Q3** (3.OA.A.2, not covered): How many groups of 6 can be made from 30 items (picture). Add in: We Do + You Do. Why: No G3 division lesson built: "How many groups of 6 can be made from 30?" with a picture.
  - Example: Circle groups of 6. How many groups? [30 cubes] ___ (answer: 5)
- **OA test Q4** (3.OA.A.2, not covered): How many groups of n can be made from N (28/4, 54/9, 21/7) without picture. Add in: You Do + Exit. Why: Same without a picture.
  - Example: How many groups of 9 can be made from 54? ___ (6)

### unbuilt: The 8 times-table (G3 W01, 3.OA.A.3)

For: Operations & Algebraic Thinking Test W07

- **OA test Q5** (3.OA.A.3, partly): Multiplication word problem (8 rows of 4 seeds) -- NOTE key shows 5, error; correct 32. Add in: You Do. Why: Rows/arrays are shown with pictures; add a pure word problem with rows.; now only in: G2_Multiply_by_4, G2_Use_arrays
  - Example: Ali plants 8 rows of seeds. Each row has 4 seeds. How many seeds does Ali plant? (32 seeds)

### unbuilt: 7 times-table and division facts (G3 W03, 3.OA.B.6)

For: Operations & Algebraic Thinking Test W07

- **OA test Q9** (3.OA.B.6, not covered): Fact-family pairs: 5 x __ = 25 with 64 / __ = 8 (division as unknown factor). Add in: You Do. Why: No paired "5 × _ = 25 / 64 ÷ _ = 8" related-fact boxes.
  - Example: Fill in each blank. 11 × ___ = 33 and 18 ÷ ___ = 9 (3, 2)

### unbuilt: 12 times-table and division facts (G3 W04, 3.OA.C.7)

For: Operations & Algebraic Thinking Test W07

- **OA test Q10** (3.OA.C.7, partly): Fluency: multiply/divide within 100 incl. 12x3 and 90/9. Add in: Exit. Why: Only 2, 3, 4 tables (and ×10) built; no mixed × and ÷ fact check to 12 × 12.; now only in: G1_The_2_times_table, G2_The_3_times_table, G2_The_4_times_table
  - Example: 7 × 2 = ___ 24 ÷ 8 = ___ 12 × 3 = ___ 90 ÷ 9 = ___ (14, 3, 36, 10)

### unbuilt: Multiply by 1 and 0 (G3 W04, 3.OA.B.5)

For: Operations & Algebraic Thinking Test W07

- **OA test Q8** (3.OA.B.5, partly): Solve for b using associative property and zero property ((3x6)x8 = b x (6x8); 37 x b = 0). Add in: You Do. Why: Associative is practised by multiplying 3 numbers; no "solve for b" form and no zero property.; now only in: G3_Multiply_three_numbers
  - Example: Find b. Do not work it out. (3 × 6) × 8 = b × (6 × 8). b = ___ (3). 37 × b = 0. b = ___ (0)

### G3_Properties_of_multiplication (G3 W05, 3.OA.B.5)

For: Operations & Algebraic Thinking Test W07

- **OA test Q7** (3.OA.B.5, partly): Properties without calculating: commutative (8x9 -> 9x8), identity (65x1), distributive (4x(7+5) -> (4x7)+(4x5)). Add in: You Do + Exit. Why: Commutative and identity are covered; distributive is taught by splitting arrays but never written with parentheses as on the test.; now only in: G3_Properties_of_multiplication, G2_Reasoning_about_multiplication
  - Example: If 4 × (7 + 5) = 48, what is (4 × 7) + (4 × 5)? Do not work it out. (48)

### unbuilt: Factor pairs (G3 W06, 3.OA.A.4) or 6 times-table and division facts (G3 W02)

For: Operations & Algebraic Thinking Test W07

- **OA test Q6** (3.OA.A.4, not covered): Find the unknown in any position: 3 x __ = 18; __ / 7 = 10; __ / 9 = 5. Add in: You Do + Exit. Why: No missing-factor or missing-dividend equations (3 × _ = 18; _ ÷ 7 = 10).
  - Example: Fill in the blank. 3 × ___ = 18 (6). ___ ÷ 9 = 5 (45)

### G3_Fractions_on_a_number_line (G3 W07, 3.NF.A.2)

For: Number & Operations: Fractions Test W11

- **NF test Q5** (3.NF.A.2, partly): Partition a 0-1 number line into 6 equal pieces and label 5/6 as point A. Add in: You Do. Why: Students split the line but never label a NON-unit fraction (5/6) as a point.; now only in: G3_Fractions_on_a_number_line
  - Example: Split the line into 6 equal parts. Mark 5/6 as point A. [0 to 1 line] 
- **NF test Q6** (3.NF.A.2, partly): Which letter shows 1/6 on a number line with points A, B, C. Add in: Exit. Why: Fractions are written in boxes under the line; no "Which letter shows 1/6?" with lettered points.; now only in: G3_Fractions_on_a_number_line
  - Example: Which letter shows 1/6? [0 to 1 in sixths, points A, B, C] (A)

### G3_Equivalent_fractions_on_a_number_line (G3 W09, 3.NF.A.2, 3.NF.A.3.A)

For: Number & Operations: Fractions Test W11

- **NF test Q7** (3.NF.A.3, partly): Using two blank number lines (fourths/eighths), find the fraction equivalent to 1/4. Add in: We Do. Why: The proper-fraction lesson is built but unscheduled; the scheduled one uses mixed numbers.; now only in: G2_Equivalent_fractions_on_a_number_line (not on any schedule), G3_Equivalent_fractions_on_a_number_line (mixed numbers)
  - Example: Use the number lines. Which fraction is equal to 1/4? [line in quarters above line in eighths] (2/8)

### G3_Equivalent_fraction_families (G3 W10, 3.NF.A.3.B, 4.NF.A.1)

For: Number & Operations: Fractions Test W11

- **NF test Q9** (3.NF.A.3, partly): List one equivalent fraction for each (3/6, 2/8, 1/3, 4/6). Add in: Exit. Why: Students complete a family with given denominators; the test asks them to choose and write any one equivalent fraction.; now only in: G3_Equivalent_fraction_families
  - Example: Write one fraction equal to 4/6. ___ (2/3 or 8/12)

### unbuilt: Multiply by 10 (G3 W17, 3.NBT.A.3)

For: Number & Operations in Base Ten Test W19

- **NBT test Q10** (3.NBT.A.3, partly): Horizontal: multiple of 10 x 1-digit (80x2, 60x5, 30x9, 90x4). Add in: You Do + Exit. Why: As above, horizontal form; use the fact "8 × 2 = 16, so 80 × 2 = 16 tens".; now only in: G2_Multiples_of_10
  - Example: 80 × 2 = ___ (160). 30 × 9 = ___ (270)
- **NBT test Q11** (3.NBT.A.3, partly): Word problem: 1-digit x multiple of 10 (7 books x 40 pages). Add in: You Do. Why: Word problem 1-digit × multiple of 10 is missing.; now only in: G2_Multiples_of_10 (eggs in boxes)
  - Example: Omar reads 7 books. Each book has 40 pages. How many pages does Omar read? (280 pages)
- **NBT test Q12** (3.NBT.A.3, partly): Word problem: 1-digit x multiple of 10 (6 times x 30 yards). Add in: Extra Practice. Why: Second word problem of the same kind.; now only in: G2_Multiples_of_10
  - Example: Sara runs 30 meters 6 times. How many meters does she run? (180 m)
- **NBT test Q9** (3.NBT.A.3, partly): Vertical column: multiple of 10 x 1-digit (40x3, 70x6). Add in: We Do + You Do. Why: Only "× 10" facts; never a multiple of 10 times a 1-digit number, and never in a column.; now only in: G2_Multiples_of_10 (G3 W05)
  - Example: Multiply. [40 over × 3, line] (answer: 120). [70 over × 6, line] (answer: 420)

### unbuilt: Count squares (G3 W19, 3.MD.C.6)

For: Measurement & Data Test W28

- **MD test Q6** (3.MD.C.6, not covered): Area of an irregular shaded shape on a grid (count squares). Add in: You Do. Why: No irregular shaded shape on a grid to find area by counting.
  - Example: This is 1 square unit. Find the area of the shaded shape. [irregular shape of 30 squares] (30 square units)

### G3_Area_as_multiplication (G3 W20 on the site calendar, not linked to this def, 3.MD.C.7, 3.MD.C.7.A, 3.MD.C.7.B)

For: Measurement & Data Test W28

- **MD test Q8** (3.MD.C.7, partly): Area word problem (room 9 ft by 8 ft). Add in: Exit. Why: No area word problem without a picture.; now only in: G3_Area_as_multiplication
  - Example: A classroom rug is 9 feet wide and 8 feet long. What is its area? (72 square feet)

### unbuilt: Perimeter of regular polygons (G3 W21, 3.MD.D.8)

For: Measurement & Data Test W28

- **MD test Q10** (3.MD.D.8, not covered): Perimeter word problem: regular octagon, side 4 in. Add in: You Do + Exit. Why: No G3 perimeter lesson built.
  - Example: An octagon has 8 equal sides. Each side is 4 inches. What is the perimeter? (32 inches)

### unbuilt: Add and subtract mass (G3 W22, 3.MD.A.2)

For: Measurement & Data Test W28

- **MD test Q2** (3.MD.A.2, partly): Mass word problem in grams (164 g - 96 g). Add in: You Do. Why: Mass is read on scales; no one-step mass word problem.; now only in: G3_Measure_and_estimate_mass_and_liquid_volume
  - Example: Noor has 164 g of dates. She eats 96 g. How many grams are left? (68 g)

### unbuilt: Hours, minutes and seconds (G3 W25, 3.MD.A.1)

For: Measurement & Data Test W28

- **MD test Q1** (3.MD.A.1, not covered): Elapsed time across the hour: it is 11:49, draw hands for the time 52 minutes later. Add in: We Do + You Do. Why: No G3 time lesson built; no elapsed time across the hour on a clock face.
  - Example: It is 11:49. Draw the hands to show the time 52 minutes later. (12:41)

### unbuilt: Interpret charts (G3 W27, 3.MD.B.3)

For: Measurement & Data Test W28

- **MD test Q3** (3.MD.B.3, not covered): Draw a scaled bar graph (scale of 2) from a table, then total and how many more. Add in: We Do + You Do. Why: No scaled bar graph (scale of 2) to draw and read.
  - Example: Draw a bar graph. Blue 8, Yellow 5, Green 13, Red 12. [scale 0-16 by 2s] How many votes in all? How many more green than blue? (38, 5)

### unbuilt: Polygons (G3 W28) / Quadrilaterals (G3 W29)

For: Geometry Test W30

- **G test Q2** (3.G.A.1, not covered): Draw 2 different quadrilaterals; draw two shapes that are not quadrilaterals. Add in: You Do. Why: Draw 2 different quadrilaterals; draw 2 shapes that are not quadrilaterals.
  - Example: Draw 2 different quadrilaterals. Draw 2 shapes that are not quadrilaterals.

### unbuilt: Quadrilaterals (G3 W29, 3.G.A.1)

For: Geometry Test W30

- **G test Q1** (3.G.A.1, not covered): List two attributes of a shape (trapezoid; rectangle). Add in: You Do. Why: No G3 lesson on attributes of quadrilaterals.
  - Example: Write 2 attributes of this shape. [trapezoid] (4 sides; 1 pair of parallel sides)
- **G test Q3** (3.G.A.1, not covered): Circle all the quadrilaterals (mixed set incl. kite, rotated square). Add in: We Do. Why: Circle all quadrilaterals in a mixed set (kite, turned square, hexagon).
  - Example: Circle all the quadrilaterals. [8 shapes]
- **G test Q4** (3.G.A.1, not covered): Circle all the rectangles, rhombuses and squares (mixed set). Add in: You Do + Exit. Why: Circle all rectangles, rhombuses and squares (exclude kite, trapezoid, triangle).
  - Example: Circle all the rectangles, rhombuses and squares. [8 shapes]

## Grade 4

### unbuilt: Read and write numbers to 1,000,000 (G4 W01, 4.NBT.A.2)

For: Number & Operations in Base Ten Test W08

- **NBT test Q3** (4.NBT.A.2, not covered): Write a 6-digit number in expanded form and word form; write expanded form in standard form. Add in: We Do + You Do + Exit. Why: No G4 lesson on 6-digit numbers in expanded form, word form and standard form.; now only in: G3_Thousands (to 10,000 only)
  - Example: Write 134,923 in expanded form and in words. Write 80,000 + 2,000 + 100 + 60 + 3 in standard form. (82,163)

### unbuilt: Compare and order numbers to 1,000,000 (G4 W03, 4.NBT.A.2)

For: Number & Operations in Base Ten Test W08

- **NBT test Q4** (4.NBT.A.2, not covered): Compare multi-digit numbers with >, <, = (726,189 vs 725,189; 96,121 vs 96,211). Add in: You Do + Exit. Why: No comparing of 5- and 6-digit numbers with >, <, =.
  - Example: Write >, < or =. 726,189 ___ 725,189 (>). 96,121 ___ 96,211 (<)

### unbuilt: Round within 1,000,000 (G4 W03, 4.NBT.A.3)

For: Number & Operations in Base Ten Test W08

- **NBT test Q5** (4.NBT.A.3, partly): Round a 6-digit number to the nearest hundred, thousand, ten thousand, hundred thousand (table of 4 places). Add in: You Do. Why: Rounding only to 10/100/1,000 of 4-digit numbers; test rounds ONE 6-digit number to 4 places in a table.; now only in: G3_Round_to_nearest_10_100_or_1000 (G4 W06)
  - Example: Round 547,639 to the nearest: hundred ___ thousand ___ ten thousand ___ hundred thousand ___ (547,600; 548,000; 550,000; 500,000)

### unbuilt: Add / Subtract whole numbers with more than four digits (G4 W04, 4.NBT.B.4)

For: Number & Operations in Base Ten Test W08

- **NBT test Q6** (4.NBT.B.4, partly): Column add and subtract 4-digit numbers with regrouping (8,113+3,926; 4,214-2,539). Add in: We Do + You Do. Why: 4-digit add/subtract appears only inside fact families; no column practice with exchanges.; now only in: G4_Inverse_operations_add_sub (unscheduled)
  - Example: Add. [8,113 over + 3,926, line] (12,039). Subtract. [4,214 over − 2,539, line] (1,675)

### G4_Place_value_10_times_and_one_tenth (G4 W05, 4.NBT.A.1, 5.NBT.A.1)

For: Number & Operations in Base Ten Test W08

- **NBT test Q2** (4.NBT.A.1, partly): Multiple choice: which number has a 4 worth 1/10 of the 4 in 32,427 (place value x10 relationship). Add in: You Do + Exit. Why: Students find "one tenth of 7,000", but never choose WHICH number has a digit worth 1/10 (or 10 times) of a digit in another number.; now only in: G4_Place_value_10_times_and_one_tenth
  - Example: Which number has a 4 worth 1/10 of the 4 in 32,427? Circle it. a) 43,804 b) 19,542 (answer: b)

### unbuilt: Multiply up to a 4-digit number by a 1-digit number (G4 W06, 4.NBT.B.5)

For: Number & Operations in Base Ten Test W08

- **NBT test Q8** (4.NBT.B.5, partly): Column multiply 4-digit x 1-digit and 3-digit x 1-digit (5,193x4; 872x6). Add in: You Do. Why: Column method only for 3-digit × 1-digit, in a lesson not on the G4 calendar.; now only in: G3_Multiply_a_3_digit_number_by_a_1_digit_number (unscheduled)
  - Example: Multiply. [5,193 over × 4, line] (20,772)

### G4_Short_division (G4 W07, 4.NBT.B.6)

For: Number & Operations in Base Ten Test W08

- **NBT test Q11** (4.NBT.B.6, partly): Division word problem: share equally among 'himself and his 3 friends' (236/4) -- hidden divisor. Add in: Exit. Why: "Himself and his 3 friends" = divide by 4 is only met after the NBT test.; now only in: G4_Solve_problems_mult_and_div yo7 (G4 W11, after the NBT test)
  - Example: Ali has 236 marbles. He shares them equally with himself and his 3 friends. How many does each person get? (236 ÷ 4 = 59)

### G4_Divide_and_interpret_the_remainder (G4 W11, 4.OA.A.3)

For: Operations & Algebraic Thinking Test W11

- **OA test Q7** (4.OA.A.3, partly): Multi-step word problem interpreting remainder (round up): 386 students + 27 teachers, 72 per bus -> 6 buses (answer key misprinted). Add in: You Do. Why: Round-up remainder problems are one step; the test first ADDS two groups (386 students + 27 teachers), then divides and rounds up.; now only in: G4_Divide_and_interpret_the_remainder
  - Example: 386 students and 27 teachers go on a trip. Each bus holds 72 people. How many buses are needed? (413 ÷ 72 = 5 r 53, so 6 buses)

### unbuilt: Subtract two mixed numbers (G4 W15, 4.NF.B.3)

For: Number & Operations: Fractions Test W21

- **NF test Q5** (4.NF.B.3, partly): Subtract mixed numbers with exchange (3 1/4 - 2 3/4). Add in: You Do + Exit. Why: Mixed number minus a fraction with exchange; never mixed minus mixed with exchange.; now only in: G3_Subtract_from_mixed_numbers (G4 W16)
  - Example: 3 1/4 − 2 3/4 = ___ (2/4)

### unbuilt: Multiply a unit fraction by an integer / non-unit fraction by an integer (G4 W16, 4.NF.B.4)

For: Number & Operations: Fractions Test W21

- **NF test Q7** (4.NF.B.4, not covered): Multiply fraction x whole number, answer as mixed number (1/2 x 7; 3 x 5/8). Add in: We Do + You Do + Exit. Why: No G4 fraction × whole number lesson built.
  - Example: 1/2 × 7 = ___ (3 1/2). 3 × 5/8 = ___ (1 7/8)

### G3_Tenths_on_a_number_line (G4 W18, copied in) + G4_Decimals_up_to_2_decimal_places (G4 W19, 4.NF.C.6)

For: Number & Operations: Fractions Test W21

- **NF test Q10** (4.NF.C.6, not covered): Locate and label 8 decimals (tenths and hundredths) on a 0-1 number line. Add in: You Do. Why: No lesson places tenths and hundredths on a 0 to 1 number line.
  - Example: Mark and label each point on the number line: A 0.4, B 0.53, C 0.02, D 0.86. [0 to 1, marks at tenths]

### G3_Hundredths_as_decimals (G4 W18, copied in) + G4_Equivalent_fractions_and_decimals_hundredths (G4 W19, 4.NF.C.6)

For: Number & Operations: Fractions Test W21

- **NF test Q11** (4.NF.C.6, partly): Convert decimals to fractions (0.04, 0.39) and fractions to decimals (7/10, 52/100). Add in: You Do + Exit. Why: Built lesson is not on the G4 calendar; scheduled slots are unbuilt.; now only in: G3_Hundredths_as_decimals (unscheduled)
  - Example: Write as a fraction: 0.39 = ___ (39/100). Write as a decimal: 52/100 = ___ (0.52)

### G3_Compare_decimals (G4 W20, copied in, 4.NF.C.7)

For: Number & Operations: Fractions Test W21

- **NF test Q12** (4.NF.C.7, not covered): Compare decimals to hundredths with >, <, = (0.63 vs 0.7; 0.4 vs 0.40; 0.5 vs 0.29). Add in: You Do + Exit. Why: No decimal comparison with >, <, =, incl. 0.4 = 0.40 and 0.5 > 0.29.
  - Example: Write >, < or =. 0.63 ___ 0.7 (<). 0.4 ___ 0.40 (=). 0.5 ___ 0.29 (>)

### unbuilt: Identify angles (G4 W21, 4.MD.C.5)

For: Measurement & Data Test W32

- **MD test Q6** (4.MD.C.5, not covered): Draw two acute angles; draw two right angles. Add in: You Do. Why: No lesson asks students to draw acute and right angles.
  - Example: Draw 2 acute angles. Draw 2 right angles.

### unbuilt: Understand and use degrees (G4 W21, 4.MD.C.5)

For: Measurement & Data Test W32

- **MD test Q7** (4.MD.C.5, not covered): Classify an angle from its degree measure as acute, obtuse or right (89, 174, 15, 91). Add in: Exit. Why: No classify-by-degrees (89°, 174°, 15°, 91°).
  - Example: Write acute, obtuse or right. 89° ___ 91° ___ 174° ___ 90° ___

### unbuilt: Classify angles (G4 W22) / Triangles (G4 W23)

For: Geometry Test W25

- **G test Q4** (4.G.A.1, not covered): Draw a shape with 2 acute angles; draw a shape with at least 2 obtuse angles. Add in: You Do. Why: Draw a shape with 2 acute angles; draw a shape with at least 2 obtuse angles.
  - Example: Draw a shape with at least 2 obtuse angles. (e.g. a hexagon)
- **G test Q2** (4.G.A.1, not covered): Draw an acute angle, a right angle, an obtuse angle. Add in: You Do. Why: Draw an acute, a right and an obtuse angle.
  - Example: Draw an obtuse angle.
- **G test Q7** (4.G.A.2, not covered): Circle the shapes with obtuse angles (8 shapes). Add in: Exit. Why: Circle all shapes with obtuse angles.
  - Example: Circle the shapes with obtuse angles. [8 shapes]

### unbuilt: Draw lines and angles accurately (G4 W22, 4.MD.C.6)

For: Measurement & Data Test W32

- **MD test Q9** (4.MD.C.6, not covered): Use a protractor to draw a given angle (65 degrees). Add in: You Do. Why: No protractor drawing.
  - Example: Use a protractor. Draw a 65° angle.

### unbuilt: Measure angles up to 180° (G4 W22, 4.MD.C.6)

For: Measurement & Data Test W32

- **MD test Q8** (4.MD.C.6, not covered): Read a protractor picture: measure angle to nearest 5 degrees. Add in: We Do + You Do. Why: No protractor reading.
  - Example: Measure the angle to the nearest 5°. [protractor picture on a 135° angle] (135°)

### unbuilt: Parallel and perpendicular (G4 W22, 4.G.A.1)

For: Geometry Test W25

- **G test Q3** (4.G.A.1, not covered): Draw a set of perpendicular lines and a set of parallel lines. Add in: You Do + Exit. Why: No parallel/perpendicular lesson built.
  - Example: Draw 2 parallel lines. Draw 2 perpendicular lines.
- **G test Q6** (4.G.A.2, not covered): Circle shapes with right angles AND box shapes with perpendicular lines. Add in: You Do. Why: Same with right angles / perpendicular lines.
  - Example: Circle the shapes with right angles. Box the shapes with perpendicular lines.

### unbuilt: Regular and irregular polygons (G4 W23, 4.G.A.2)

For: Geometry Test W25

- **G test Q5** (4.G.A.2, not covered): Circle shapes with acute angles AND box shapes with parallel lines (two properties on one set). Add in: We Do. Why: Classify shapes by angle type and parallel sides (two marks on one set).
  - Example: Circle the shapes with acute angles. Draw a box around the shapes with parallel lines. [trapezoid, pentagon, triangle, parallelogram]

### unbuilt: Triangles (G4 W23, 4.G.A.2)

For: Geometry Test W25

- **G test Q8** (4.G.A.2, not covered): Draw two different right triangles. Add in: You Do. Why: Draw two different right triangles.
  - Example: Draw 2 different right triangles.

### unbuilt: Lines of symmetry (G4 W25, 4.G.A.3)

For: Geometry Test W25

- **G test Q9** (4.G.A.3, partly): Circle the figures that can have lines of symmetry. Add in: You Do. Why: Symmetry is only met in a G1 lesson placed after the test.; now only in: G1_Lines_of_symmetry_on_shapes (G4 W28, after the G test)
  - Example: Circle the shapes that have a line of symmetry. [right triangle, rectangle, arrow pentagon, parallelogram, octagon]
- **G test Q10** (4.G.A.3, partly): Draw a line of symmetry for each figure (circle, trapezoid, octagon, rhombus, rectangle, hexagon, triangle). Add in: You Do + Exit. Why: As above.; now only in: G1_Lines_of_symmetry_on_shapes
  - Example: Draw a line of symmetry on each shape. [circle, trapezoid, octagon, rhombus, rectangle]

### unbuilt: Area of rectangles / Perimeter of rectangles (G4 W26, 4.MD.A.3)

For: Measurement & Data Test W32

- **MD test Q4** (4.MD.A.3, not covered): Find area AND perimeter of a labelled rectangle (9 cm x 3 cm). Add in: We Do + You Do. Why: No G4 area/perimeter lesson built.
  - Example: Find the area and the perimeter. [rectangle 9 cm by 3 cm] Area ___ (27 square cm) Perimeter ___ (24 cm)

### G4_Line_plots_with_fractions (G4 W28, 4.MD.B.4)

For: Measurement & Data Test W32

- **MD test Q5** (4.MD.B.4, partly): Read a line plot in eighths (0/8-8/8): total laps of all who ran 6/8; total of all data. Add in: You Do. Why: Totals of one group and differences are practised; never the TOTAL of all the data on the plot.; now only in: G4_Line_plots_with_fractions
  - Example: Use the line plot. What is the total number of laps run by all the students? [eighths line plot, 15 X's]

### G4_Customary_length_and_weight (G4 W31, 4.MD.A.1)

For: Measurement & Data Test W32

- **MD test Q2** (4.MD.A.1, partly): Multiple choice: best estimate for the weight of a laptop (4 lb / 4 g / 4 kg / 4 tons). Add in: Exit. Why: Conversions only; no "best estimate" multiple choice across units (4 lb / 4 g / 4 kg / 4 tons).; now only in: G4_Customary_length_and_weight
  - Example: What is the best estimate for the mass of a laptop? a) 4 pounds b) 4 grams c) 4 kilograms d) 4 tons (a; 2 kg also fits)

### G4_Measurement_word_problems (G4 W31, 4.MD.A.2)

For: Measurement & Data Test W32

- **MD test Q3** (4.MD.A.2, partly): Word problem: 6 books weigh 12 pounds, each book in ounces (divide then convert lb -> oz). Add in: You Do. Why: Word problems use metric units and QR; none divides then converts pounds to ounces.; now only in: G4_Measurement_word_problems
  - Example: 6 books weigh 12 pounds in all. How many ounces does 1 book weigh? (2 lb = 32 oz)

## Grade 5

### unbuilt: Multiply up to a 4-digit number by a 2-digit number (G5 W03, 5.NBT.B.5)

For: Number & Operations in Base Ten Test W09

- **NBT test Q6** (5.NBT.B.5, partly): Standard algorithm: 3-digit x 2-digit and 4-digit x 2-digit in columns (356x47; 4,958x26). Add in: We Do + You Do. Why: Only 2-digit × 2-digit; test has 356 × 47 and 4,958 × 26 with the standard algorithm.; now only in: G4_Multiply_2digit_by_2digit (G5 W08)
  - Example: Multiply. [4,958 over × 26, line] (128,908)

### unbuilt: Introduction to long division (G5 W04, 5.NBT.B.6)

For: Number & Operations in Base Ten Test W09

- **NBT test Q7** (5.NBT.B.6, not covered): Long division by a 2-digit divisor with bus-stop bracket, no remainder (578/34; 2,924/68). Add in: We Do + You Do + Exit. Why: No division by a 2-digit divisor.
  - Example: Divide. 34 ) 578 (17). 68 ) 2,924 (43)

### G5_Compare_digit_values (G5 W06, 5.NBT.A.1)

For: Number & Operations in Base Ten Test W09

- **NBT test Q1** (5.NBT.A.1, partly): Multiple choice: which number has a 5 worth 10 times the 5 in 345.29 / an 8 worth 1/10 of the 8 in 157.82 (decimals). Add in: You Do + Exit. Why: Students compare two digits and fill "is _ times"; they never pick, from two choices, the NUMBER whose digit is 10 times (or 1/10) the digit in a given decimal.; now only in: G5_Compare_digit_values, G4_Place_value_10_times_and_one_tenth
  - Example: Which number has a 5 worth 10 times the 5 in 345.29? Circle it. a) 4,645.71 b) 851.36 (b)

### G5_Read_write_decimals_thousandths (G5 W06, 5.NBT.A.3.A)

For: Number & Operations in Base Ten Test W09

- **NBT test Q3** (5.NBT.A.3, partly): Write a decimal to thousandths in expanded form with fractions (7 x 1 + 4 x 1/10 + ...) and in word form. Add in: You Do + Exit. Why: Expanded form is additive (3 + 0.2 + 0.07); the test wants the multiply form with stacked unit fractions.; now only in: G5_Read_write_decimals_thousandths
  - Example: Write 7.462 in expanded form: 7 × 1 + 4 × 1/10 + 6 × 1/100 + 2 × 1/1,000. Write it in words. (seven and four hundred sixty-two thousandths)

### unbuilt: Order and compare any decimals with up to 3 decimal places (G5 W06, 5.NBT.A.3.B)

For: Number & Operations in Base Ten Test W09

- **NBT test Q4** (5.NBT.A.3, not covered): Compare decimals with >, <, = incl. trailing zero (135.40 vs 135.4) and different lengths (289.68 vs 289.7). Add in: You Do + Exit. Why: No G5 lesson compares decimals; test includes 135.40 = 135.4 and 289.68 < 289.7.
  - Example: Write >, < or =. 135.40 ___ 135.4 (=). 289.68 ___ 289.7 (<)

### unbuilt: Round decimals (G5 W06, 5.NBT.A.4)

For: Number & Operations in Base Ten Test W09

- **NBT test Q5** (5.NBT.A.4, not covered): Round a decimal to the whole number, tenths and hundredths (3,086.157). Add in: We Do + You Do. Why: No decimal rounding lesson built.
  - Example: Round 3,086.157 to the nearest whole number ___, tenth ___, hundredth ___ (3,086; 3,086.2; 3,086.16)

### G5_The_first_quadrant (G5 W12, 5.G.A.1, 5.G.A.2)

For: Geometry Test W30

- **G test Q1** (5.G.A.1, partly): Label the x-axis, y-axis and origin of a blank grid, number the axes in ones, give origin coordinates, plot and label 8 points incl. points on an axis (0,5). Add in: We Do + You Do. Why: Grids come with labelled, numbered axes; students never label the x-axis, y-axis and origin and number a blank grid themselves.; now only in: G5_The_first_quadrant (G5 W12), G4_Read_and_plot_coordinates
  - Example: On the blank grid: 1. Label the x-axis and y-axis. 2. Label the origin (0, 0). 3. Number each axis 0 to 10. 4. Plot A (8, 9), E (0, 5).

### unbuilt: Add and subtract any two fractions (G5 W15, 5.NF.A.1)

For: Number & Operations: Fractions Test W19

- **NF test Q1** (5.NF.A.1, not covered): Add fractions with unlike denominators (1/4 + 5/6 = 1 1/12). Add in: We Do + You Do + Exit. Why: No G5 unlike-denominator addition lesson built.
  - Example: 1/4 + 5/6 = ___ (1 1/12)

### unbuilt: Subtract mixed numbers (G5 W15, 5.NF.A.1)

For: Number & Operations: Fractions Test W19

- **NF test Q2** (5.NF.A.1, not covered): Subtract mixed numbers with unlike denominators (4 1/3 - 1 5/9). Add in: You Do + Exit. Why: Mixed numbers with unlike denominators and exchange.
  - Example: 4 1/3 − 1 5/9 = ___ (2 7/9)

### G5_Multiplication_as_scaling (G5 W16, 5.NF.B.5, 5.NF.B.5.A, 5.NF.B.5.B)

For: Number & Operations: Fractions Test W19

- **NF test Q9** (5.NF.B.5, partly): Without multiplying, choose which product is greater (3/8 x 1/2 vs 3/8 x 1/3) and explain (scaling). Add in: You Do. Why: Students compare a product with ONE factor; the test compares two products with the same first factor and asks for an explanation.; now only in: G5_Multiplication_as_scaling
  - Example: Do not multiply. Which product is greater? A) 3/8 × 1/2 B) 3/8 × 1/3. Explain. (A: 1/2 is greater than 1/3)

### unbuilt: Multi-step problems (G5 W16, 5.NF.A.2)

For: Number & Operations: Fractions Test W19

- **NF test Q3** (5.NF.A.2, not covered): Word problem: add fractions with unlike denominators (1/5 cup + 3/4 cup). Add in: You Do. Why: Word problem adding unlike fractions.
  - Example: Noor drinks 1/5 cup of milk and 3/4 cup of water. How much does she drink in all? (19/20 cup)
- **NF test Q4** (5.NF.A.2, not covered): Word problem: subtract mixed numbers with unlike denominators (4 1/8 in - 2 1/2 in). Add in: You Do. Why: Word problem subtracting mixed numbers.
  - Example: A plant is 4 1/8 inches tall. Another is 2 1/2 inches. How much taller is the first plant? (1 5/8 inches)

### unbuilt: Multiply fractions by fractions (G5 W16, 5.NF.B.4)

For: Number & Operations: Fractions Test W19

- **NF test Q7** (5.NF.B.4, partly): Multiply fraction x fraction and fraction x whole number (2/3 x 4/5; 2/5 x 6). Add in: You Do + Exit. Why: Fraction × fraction only inside area pictures; no bare 2/3 × 4/5 or 2/5 × 6.; now only in: G5_Area_rectangle_fractional_sides
  - Example: 2/3 × 4/5 = ___ (8/15). 2/5 × 6 = ___ (2 2/5)

### unbuilt: Divide a fraction by an integer (G5 W17, 5.NF.B.7)

For: Number & Operations: Fractions Test W19

- **NF test Q12** (5.NF.B.7, partly): Divide whole number by unit fraction and unit fraction by whole number (8 / 1/5; 1/9 / 3) + word problem (5/9 pizza split into 3). Add in: You Do + Exit. Why: Whole ÷ unit fraction is covered; unit fraction ÷ whole number (1/9 ÷ 3) and its word problem are not.; now only in: G5_Divide_whole_by_unit_fraction
  - Example: 1/9 ÷ 3 = ___ (1/27). Ali has 5/9 of a pizza. He cuts it into 3 equal pieces. What fraction of the pizza is each piece? (5/27)

### unbuilt: Mixed questions with fractions (G5 W17, 5.NF.B.6)

For: Number & Operations: Fractions Test W19

- **NF test Q11** (5.NF.B.6, not covered): Word problems multiplying fractions/mixed numbers (1/2 of 2 1/4 cups; 3/4 of 5/6 hour). Add in: You Do. Why: No word problems multiplying fractions or mixed numbers.
  - Example: A recipe needs 2 1/4 cups of flour. Mona makes 1/2 of the recipe. How much flour does she need? (1 1/8 cups)

### unbuilt: Fractions as division (G5 W19, 5.NF.B.3)

For: Number & Operations: Fractions Test W19

- **NF test Q6** (5.NF.B.3, not covered): Division word problem with fraction answer (22 cookies shared by 4) + between which two whole numbers. Add in: We Do + You Do. Why: No "share 22 cookies among 4" with a fraction answer and "between which two whole numbers".
  - Example: 4 children share 22 dates equally. How many does each child get? (5 1/2) Between which two whole numbers? (5 and 6)

### unbuilt: Convert metric measures (G5 W20, 5.MD.A.1)

For: Measurement & Data Test W28

- **MD test Q1** (5.MD.A.1, partly): Convert units within a system: km -> m, m -> cm, ft -> in, miles -> feet (3 mi = 15,840 ft). Add in: You Do + Exit. Why: Customary length is covered (ft, in, yd, mi); metric km to m and m to cm is not.; now only in: G5_Convert_customary_units_of_length
  - Example: 2 km = ___ m (2,000). 7 m = ___ cm (700). 3 miles = ___ feet (15,840)

### G5_Convert_customary_units_of_length (G5 W21, 5.MD.A.1)

For: Measurement & Data Test W28

- **MD test Q2** (5.MD.A.1, partly): Word problem: add two lengths in feet and give the total in inches (6 ft + 5 ft = 132 in). Add in: You Do. Why: Conversions are single; the test adds two lengths in feet and answers in inches.; now only in: G5_Convert_customary_units_of_length
  - Example: Ali jumps 6 feet. Omar jumps 5 feet. How many inches do they jump in all? (132 inches)

### unbuilt: Cubic centimetres (G5 W23, 5.MD.C.3)

For: Measurement & Data Test W28

- **MD test Q5** (5.MD.C.3, not covered): Draw (isometric/dot) a figure with a given volume of 11 unit cubes. Add in: Exit. Why: Draw a solid with a given volume on isometric dots.
  - Example: Draw a solid with a volume of 11 unit cubes. [isometric dot grid]

### unbuilt: Volume - counting cubes (G5 W23, 5.MD.C.3/C.4)

For: Measurement & Data Test W28

- **MD test Q4** (5.MD.C.3, not covered): Find volume by counting unit cubes in an irregular stacked-cube figure. Add in: We Do + You Do. Why: No counting of unit cubes in a stacked solid.
  - Example: Find the volume. [stacked unit cubes, 14 cubes, some hidden] (14 cubic units)
- **MD test Q6** (5.MD.C.4, not covered): Volume of a cube-built rectangular prism in cubic inches (count/multiply layers). Add in: You Do. Why: Volume of a prism built from cubes (count layers).
  - Example: Each cube is 1 cubic inch. Find the volume. [prism 4 by 3 by 2 cubes] (24 cubic inches)

### unbuilt: Volume of a cuboid (G5 W23, 5.MD.C.5)

For: Measurement & Data Test W28

- **MD test Q7** (5.MD.C.4, not covered): Given a volume (48 cubic in), give one possible set of dimensions. Add in: You Do. Why: Find dimensions from a given volume.
  - Example: A box has a volume of 48 cubic inches. Write one set of lengths for the box. ___ × ___ × ___ (e.g. 4 × 3 × 4)
- **MD test Q9** (5.MD.C.5, partly): Volume word problem (room 7 ft x 8 ft x 9 ft). Add in: Exit. Why: No volume word problem without a picture.; now only in: G5_Volume_of_composite_solids
  - Example: A classroom is 7 m tall, 8 m wide and 9 m long. What is its volume? (504 cubic m)

### unbuilt: Line graphs (G5 W28, 5.G.A.2)

For: Geometry Test W30

- **G test Q2** (5.G.A.2, not covered): Graph real-world data from a table (day vs miles run) on a coordinate grid and give the graph axis titles. Add in: We Do + You Do. Why: No graphing of real-world table data on a coordinate grid with axis titles.
  - Example: Graph the data. Give the graph axis titles. Day 1: 8 km, Day 2: 6 km, Day 3: 7 km ... [table + blank grid]

### G5_Classify_two_dimensional_figures_in_a_hierarchy (G5 W29, 5.G.B.3, 5.G.B.4)

For: Geometry Test W30

- **G test Q4** (5.G.B.3, partly): Draw three different quadrilaterals. Add in: Exit. Why: Students name given shapes but do not draw different quadrilaterals.; now only in: G5_Classify_two_dimensional_figures_in_a_hierarchy
  - Example: Draw 3 different quadrilaterals. Name each one.

## Could not check

- Picture items were judged from the answer-key images at screen size; a few counts (e.g. K frogs = 11, G1 shapes table) come from the key.
- defs/k_compare_numbers_to_20.py failed to import during this check (ImportError from defs/_yb18.py, another builder working); it was judged from the year schedule and its earlier content only.
- ASSESS (White Rose end-of-block papers) and TERMLY (White Rose termly zips) on the site are UK assessments, not the CCSS domain tests, and were not included.
