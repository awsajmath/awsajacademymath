# Review of existing lessons: G1 (Grade 1, WRM Year 2, W09)

Sources read: Guide D, worksheet for WRM Y2 Aut B2 Steps 4, 8 and 9 (Drive). Count on to 120 is a custom 1.NBT.A.1 lesson, checked against the standard.
All answers recomputed (warm-up, check, I Do, We Do, You Do, exit). Pictures rendered (weasyprint, pdftoppm) and viewed in out_exG1/.

## G1_Add_across_a_10 (g1_add_across_a_10.py)
- Learn example was 8 + 5, the same as the Guide D exit ticket, with the answer shown. Now 8 + 6 (ten frames and part-whole 2 and 4).
- Exit 8 + 5 picture showed the yellow counters split 2 and 3, so it gave the answer away. Now 8 counters and an empty frame, write-in, "Draw 5 counters."
- You Do ★★ "Complete the additions" repeated the exit (18 + 4) and You Do 1 (16 + 5). Now 14 + 7, 13 + 9, 19 + 6, 4 + 19 (4 + 19 is the WRM worksheet's flagged item). Tell line updated.
- We Do Jack item used "He says" (guessed pronoun). Now "Jack says".
- Guide Exit show call was a repeat of the exit item ("Which ten did you make first?"). Now the Guide D plenary: 47 ___ 39 + 7 without working it out.
- Guide You Do "Protect" line named 18 + 4 (no longer a You Do item). Updated.

## G1_Add_to_the_next_10 (g1_add_to_the_next_10.py)
- Jump labels "+7" and "+8" were cut off at the top of the number line (Learn, I Do 2, We Do Rosie). Added a small local `tall()` wrapper that adds room above; shared helper untouched.
- You Do ★ "Add 2 counters" already showed the 2 yellow counters (answer shown, nothing to do). Now plain frames, write-in, "Draw 2 counters in the ten frames."
- You Do ★ base 10 to 70 showed 6 yellow ones (answer given away). Now 64 only, write-in, "Draw ones to make the next 10."
- You Do ★★ "___ + 53 = 60" was the exact exit item 2. Now ___ + 62 = 70; also 70 = 64 + ___ became 80 = 74 + ___ (64 was used twice already). Answers 8, 1, 6, 7.
- You Do ★ "next 10" used 64 again: now 45 → 50.
- Guide Exit show call used 53 (an exit item). Now the Guide D plenary pattern 22, 23, 24, 25 + ___ = 30.
- Warm-up: "Circle the shorter line" (same picture as W10 Subtract 1-digit across 10) and "A pentagon has ___ sides" (same as W10) were exact repeats of neighbours. Now "Which is shorter: a key or a broom?" and "Which shape has 5 sides: a hexagon or a pentagon?"

## G1_Bonds_to_100_tens (g1_bonds_to_100_tens.py)
- I Do 3 (rekenrek 40 + ___ = 100) was the exact Guide D exit item 1. Now rekenrek 70 + ___ = 100.
- We Do 2 (80 + ___ = 100) was the exact exit item 2. Now rekenrek 90 + ___ = 100.
- You Do ★ 70 + ___ = 100 would then repeat I Do 3: now 5 + ___ = 10, 50 + ___ = 100. You Do ★★ third line 50 + ___ = 100 became ___ + 20 = 100.
- You Do ★★★ Tiny "2 + 80 = 100" was the same as the Guide D show call. Now Tiny "6 + 40 = 100" (rods 6 and 4).
- Guide tell "The second answer has a 0 too" is add-a-zero language (Guide D Avoid, teacher rule). Now "Same digit. Now it is tens." Reveals line "add-a-zero error" reworded.
- Show call now quotes Guide D in full: "2 + 8 = 10, so 2 + 80 = 100. Do you agree? Fix it."
- All guide notes for changed items rewritten to match.

## G1_Count_on_to_120 (g1_count_on_to_120.py)
- Exit 1 (count on from 98: 100, 101, 102) had the same answers as I Do 1 (from 97). Now from 96: 98, 99, 100, 101.
- Guide Exit show call repeated You Do ★★★ (Tiny 108, 109, 200). Now "Show 101, 110 and 111. Which is one hundred ten?"
- Warm-up: "Circle the longer line" (same picture and question as W10 Subtract from a 10) and "A triangle has ___ corners" (same as W10 Add and subtract 10s) were exact neighbour repeats. Now "Which is taller: a door or a chair?" and "Which shape has 4 corners: a triangle or a square?"
- Everything else matches 1.NBT.A.1 (count on from any number to 120, read and write numerals, objects to a numeral).

## Checked and fine
- Every answer correct after the changes. Warm domains are 4 different strands, not the lesson's domain, from K or earlier G1 weeks; slides match q; Rotate lines match.
- Guide D notes complete (audit: 0 missing). No em dashes, no pig-related words, no "add a zero" or "move the decimal point".
- lessons import: 165 lessons, no skipped defs. check_any: all 4 OK.

## Files changed
- lessons/_kit/defs/g1_add_across_a_10.py
- lessons/_kit/defs/g1_add_to_the_next_10.py
- lessons/_kit/defs/g1_bonds_to_100_tens.py
- lessons/_kit/defs/g1_count_on_to_120.py

## For the teacher
- Bonds to 100 uses only 9 tens bonds, so some facts come back in a different form (for example 90 + ___ = 100 in We Do and ___ + 10 = 100 in You Do). There are no exact repeats.
- Bonds to 100 warm-up "How many cubes long is the pencil?" has the same wording as W10 Subtract 1-digit across 10, but a different length (7 and 9 cubes). It was kept.
- The ★ ten-frame and base-10 scaffolds in Add across a 10 (7 + 5, 47 + 5) still show the added counters in yellow, as a model. You may want them blank later.
