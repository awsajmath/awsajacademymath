# Review of existing lessons: W10_G5 (Grade 5, weeks 10 to 13)

I checked every lesson against its WRM Year 6 Guide D, slides and worksheet. The two custom lessons were checked against CCSS 5.OA.B.3. Every answer was recomputed and every picture was rendered to PNG and checked by eye.

All checks pass:
- `import lessons` gives 171 and shows no "skipped defs" line.
- check_any.py reports all 14 lessons OK.
- audit.py reports "problems missing something: 0".

## W10

### G5_Common_multiples
- Guide D says LCM is "not formally named". "least common multiple" became "first common multiple" everywhere: vocab, rule, I Do, We Do, notes and guide. Avoid now says the formal term is extension only.
- The I Do route said common multiples run past the square. It now gives "30 and 60", which matches the 60 square.
- You Do 2 repeated You Do 5's Venn (20 with 4 and 5). It is now "Is 36 a common multiple of 4 and 9?" and its gd is updated.
- The show call repeated We Do 3 and used "he". It is now Tiny's list for 4 and 10 (40, 80, 120, missing 20 and 60), plus a true or false on common multiples never running out.
- Added the stem "The first common multiple is ___."
- Marked the We Do 4 and You Do 1 multiple rows data-write.
- You Do 8 now says "smallest number".

### G5_Mental_calculations_and_estimation
- We Do 3 (790 − 210) repeated Exit 2. It is now 680 − 410 ≈ 700 − 400 = 300, with a blank rounding line (write-in). Notes, gd and the guide's Watch line are updated.
- The show call repeated I Do 1 (39 + 13). It is now "48 × 19 is less than 1,000. True or false?"
- You Do 5's tell spoke of a "box" that is not in the picture. It now says "Ring the nearer hundred".
- Added the two Guide D sentence stems for rounding and adjusting.

### G5_Rules_of_divisibility
- We Do 2 (96) repeated Check 1. It is now 92 → 46, even; notes and gd are updated.
- The show call repeated You Do 7 and used "she". It is now Tiny using the digit sum to test 16 for 4.

### G5_Primes_to_100
- We Do 4 (51) repeated Check 3. It is now 57 = 3 × 19; notes, gd and Watch are updated.
- The show call is now 53, 69, 59 (it was 2, 51, 29), and Avoid notes 57.
- The array labels on We Do 1 (9) and You Do 3 (13) showed the answer, so they were removed.

## W11

### G5_Solve_multi_step_problems
- The intro planner showed Exit 1's working and answer. It now shows a cups example (6 × 15 = 90, 90 − 24 = 66).
- We Do 1 is now WRM's unit-conversion problem: a 4 m strip of 5 tiles each 8 cm, which takes 50 tiles. Its gd is updated.
- Guessed pronouns were replaced with names: Jack, Ms Lee, Sam and the gds.
- The show call repeated I Do 2. It is now 4 crates of 36 with 85 sold, which leaves 59.

### G5_Order_of_operations
- We Do 3's numbered step badges gave the order away. The circles are now blank and the picture is write-in.
- Marked You Do 6 and Exit 2 data-write.
- Pronouns were replaced with names (Dexter, Annie, Dora, gd).
- The show call repeated We Do 3. It is now Tiny's 4 + 6 × 3 = 30.

### G5_Evaluate_expressions_with_brackets
- A pronoun in the We Do 4 ell was replaced with "Tiny".
- The show call repeated We Do 4. It is now Tiny working 4 × [5 − (3 − 1)] left to right; the correct answer is 12.
- The Exit 1 reveals gave a wrong value (38). It now gives 10 (8 + 6 − 4).
- You Do 6's step badges are now blank.
- Marked You Do 8 data-write.

### G5_Write_and_interpret_numerical_expressions
- Check 1, (8 + 7) × 2, was the I Do 1 expression. It is now (5 + 7) × 2 = 24, with the guide's Check list and gd updated.
- Pronouns in You Do 7 were replaced with "Sam".
- The show call repeated I Do 1. It is now 4 × 7 + 2 against 4 × (7 + 2).

## W12

### G5_Form_expressions
- Pronouns were replaced with names (Rosie, Max, Jo, gds).
- The show call (n + 3 against 3n) repeated You Do 6. It is now 2n + 1 against n + 2, built from cubes and ones.
- The We Do Watch line was about "3 less than n", which matches no item. It now names counting all the tiles as cubes.

### G5_1_step_function_machines
- The intro picture (5 → × 6 → 30) gave I Do 2's answer. It is now 8 → + 4 → 12.
- Everything else was checked and is correct: answers, WRM fidelity, the Guide D exit, the show call (Guide D's own, which repeats no item) and data-write.

### G5_2_step_function_machines
- The intro picture (3 → × 2 → 6 → + 1 → 7) gave I Do 1's answer. It is now 4 → × 3 → 12 → − 2 → 10.
- You Do 8 used "he" for Ali and Sam. Both now use the names.
- The show call (× 2 + 1 against + 1 × 2, input 1) repeated We Do 1. It is now × 3 − 1 against − 1 × 3 with input 4 (11 and 9), the pair from WRM Q3.

## W13

### G5_The_first_quadrant
- The intro point P (3, 5) was Exit 1's answer, "3 across and 5 up". It is now P (6, 3).
- I Do 2's B (0, 6) was Exit 2's answer, "on the y-axis, 6 up". It is now B (0, 8), with the notes, gd and I Do Watch updated.
- We Do 2's A (2, 4) repeated I Do 1's point. It is now A (1, 4).
- The You Do 1 gd Watch line was unclear. It now reads "writing (2, 8) for B".
- Point letters are missing in my weasyprint render only, because it ignores paint-order. Chrome, which prints the sheets, shows them; I confirmed this by rendering without the white outline.

### G5_Generate_two_sequences
- The intro table (Add 3 and Add 6, linked × 2) gave I Do 3's answer. It is now Add 1 and Add 2, linked × 2.
- You Do 2 (Add 2 and Add 6) had the same numbers as We Do 4 (Sam $2, Kim $6). It is now Add 4 and Add 12, which is 3 times, and its gd is updated.
- You Do 4 (Add 4 and Add 8) was the same as Exit 1. It is now Add 6 and Add 12.
- You Do 7's column numbers and jump arcs labelled 35 as term 5 (it is term 6). The header and arcs are now hidden.
- The show call repeated You Do 5 (Tiny on Add 3 and Add 9). It is now Add 5 and Add 15: "10 more?" No, 3 times.
- An I Do Watch line read "3 and 6, not 3 and 6". It was reworded.
- The warm-up ★★ coordinates question did not match its slide ("Write it."). It now reads "Write its coordinates."

### G5_Form_ordered_pairs
- You Do 2 listed the pairs that answer You Do 1 on the same page. It now plots (0, 0), (3, 2), (6, 4), (9, 6), and its gd is updated.
- The show call repeated the Tiny (6, 3) swap from You Do 5 and We Do 2. It is now "Are (5, 10) and (10, 5) the same point?"
- The Exit 2 gd response was garbled ("Check 12 and 4"). It now reads "Check the pair (4, 12): is 12 four more than 4?"

## Defs files changed (lessons/_kit/defs/)
g5_common_multiples.py, g5_mental_calculations_and_estimation.py, g5_rules_of_divisibility.py, g5_primes_to_100.py, g5_solve_multi_step_problems.py, g5_order_of_operations.py, g5_evaluate_expressions_brackets.py, g5_write_interpret_expressions.py, g5_form_expressions.py, g5_1_step_function_machines.py, g5_2_step_function_machines.py, g5_the_first_quadrant.py, g5_generate_two_sequences.py, g5_form_ordered_pairs.py

No shared helper files were touched, and ids, titles, grade and wrm are unchanged. Backups of the originals are in out_W10_G5/backup/.

## For the teacher to decide
1. **Common multiples, Venn space.** The Venn overlap (shared helper) is narrow for writing 3 numbers. I left it as it is; a local Venn could be drawn if it cramps students.
2. **Form expressions, "n less than 5".** Guide D warns about the language "n less than 5", but no item practises it. I did not add one, to keep the load down.
3. **Form ordered pairs, intro and I Do.** The intro model (Add 1 and Add 2, its pairs and its line) is the same example the teacher works in I Do 1 and 2. I left it because every other rule pair is used by a later item.
4. **Form ordered pairs, We Do 3.** We Do 3 lists the We Do 1 pairs on purpose ("Plot the pairs from We Do 1"). It is guided, so I kept it.
5. **The first quadrant, You Do 8.** The pair boxes sit on the dashed line at the red corner in the no-grid sketch (shared helper). It is readable, so I left it.
