# Review: Grade 1 W07/W08 lessons (WRM Y2 Autumn Block 1 Steps 10 to 16)

Reviewer read: BRIEF_W07.md, lessons/README.md, the 7 defs, defs/_w07_g1.py, pacing_G1.txt and pacing_K.txt, warm_G1.json plus the current warm-ups of every G1 lesson, and for every step the WRM Guide D, worksheet (and slides for Step 10). The WRM files are under the **G1** key in fetch_step (Year 2); the "G2" key gives Year 3 files. The builder used the right ones.
Every picture was rendered (weasyprint then pdftoppm, rev_G1/L1..L7) and looked at. Every answer was recomputed.
Final checks: `import lessons` gives no skipped defs; check_new: all 7 OK (17 slides each); audit: problems missing something: 0.

## G1_10s_and_1s_on_the_number_line_to_100
- Warm ★★ "How many months are in a year?" was an exact repeat of G1 Lines of symmetry. FIXED: "What month is 2 months after August? September / October" (October).
- Exit show call used a 30 to 40 line with the arrow on 34, which is a You Do ★ answer (fill 30 to 40). FIXED: 60 to 70 line, 64 and 40.
- WRM Slide 9 (the same number sits in a different place on lines with different starts, 45 to 55 vs 54 to 64) was missing. FIXED: added to the We Do 3 teacher note.
- Maths, pictures, Guide D, exit (matches guide types: read a 1s arrow; place fifty-nine on 55 to 65): OK.

## G1_Estimate_numbers_on_a_number_line
- Warm ★ "A dime is worth ___ cents." was an exact repeat (G1 Add across a 10, Mixed add/sub). FIXED: "How many pennies make a dime? ___ pennies" (10).
- ★★★ "Kim spills paint on her number" guessed a pronoun. FIXED: "Kim spills paint on a number on the line. What could the number be?"
- Estimate answers given as ranges (e.g. "About 33 (31 to 34)"): kept. Guide D says accept a small range and not to mark a near-correct arrow wrong.
- Exit 2 is an arrow at 42 (guide: just past halfway between 60 and 70); same type, avoids clashing with exit 1 (65). Kept.

## G1_Compare_objects
- Warm ★ "A nickel is worth ___ cents." was an exact repeat (G1 Add to the next 10). FIXED: "Which coin is worth the most: penny, nickel or dime?" (dime).
- Check B "Circle the greater number: 27 or 72" was the NEXT step's skill (comparing written numbers), not a prerequisite. FIXED: ten frames, "How many counters?" (28), the Guide D prerequisite "count objects reliably to 100"; Check guide and _gd updated.
- Exit 2 "Ali has 63, Sara has 36" compared written numbers (next step; Guide D says not yet). FIXED to the guide's exit: "Ali has 3 tens and 6 ones. Sara has 4 tens. Who has more stickers?" with a bags-of-10 picture (Sara, 40 > 36); Exit guide and _gd updated.
- We Do 3 note "What should he compare?" (Ron). FIXED: "What should Ron compare?"

## G1_Compare_numbers
- Warm Length ★★ "8 cm and 5 cm end to end" is adding lengths (2.MD.B.5, a later grade) and was really a second addition row. FIXED: read a 7 cm ribbon on a ruler labelled only 0, 5 and 10 (count on from 5). Added an optional `labels=` to `ruler()` in _w07_g1.py (default unchanged).
- ★★ "forty-eight > ___", "___ < 15": `a` already accepted any correct number, but the sheet did not say so. FIXED: the prompt now ends "Some have more than one answer."
- Everything else (maths, exit = guide 9 tens vs 9 ones plus two symbol items, show call 74/77): OK.

## G1_Order_objects_and_numbers
- No errors found. Maths, pictures and repeats OK. The guide's exit items (68, 61, 64 greatest first, and "more ones = greater") are both worksheet items used in the You Do, so the builder's exit (73, 37, 70 greatest first; 58, 85, 8 smallest first) keeps the guide's type without repeating. Kept.

## G1_Count_in_2s_5s_and_10s
- ★★★ "Will she say 32?" (Eva). FIXED: "Will Eva say 32?"
- Counting in 10s from 37 and back from 82 is in the WRM step (Worksheet Q8, from 64), so it is not a later skill. OK.

## G1_Count_in_3s
- ★★★ "Kim ... She gets ... does she have" guessed pronouns. FIXED: uses "Kim".
- ★★★ "Which numbers do you say when you count in 2s and when you count in 3s, up to 20?" was unclear (0, "up to 20"). FIXED: "Count in 2s from 2 to 20. Count in 3s from 3 to 18. Which numbers are in both counts?" (6, 12, 18); steps updated.
- Builder's flags: months in the Time warm-up row are taught in Kindergarten W38 (earlier grade), so they are allowed. Counting back in 3s is part of WRM Step 16 (slide 11, worksheet Q3), so the ★★ back from 60 is lesson content, not a later skill. OK.

## Checked and fine across all 7
- Warm-ups: 4 different strands each, none from NBT; all from G1 W01 to W03 (OA) or Kindergarten (coins W36 to W37, days and months W37 to W38, o'clock and half past W38, lengths and heights W21, mass W22, 2D and 3D shapes W27 to W28, sort and count W21). After the fixes there are no exact repeats with any other G1 lesson. Guide "Rotate:" lines match warm_domains.
- No em dashes, no pig-related words, US money, no pronouns guessed for named characters (after fixes), data-write on all draw-in pictures, numbers in pictures match prompts and answers, no picture gives an answer away. The intro pictures are on the slides only, not on the sheet.

## For the teacher to decide (left as built)
1. Count in 3s exit uses 63, 66, 69, ___, ___, 78 and counting back from 90. The Guide D exit is 3 to 18 and back from 30, but those numbers are already in the We Do and You Do. The builder's numbers are above anything practised (the You Do goes up to 60). Keep them, or use the guide's numbers and accept that they overlap with the practice.
2. The Data ★★ rows in 10s and 1s on the number line ("How many counters in all?", 12) and Compare numbers ("How many pieces of fruit in all?", 10) are "sort, count and find the total" (K.MD.B.3). They are only a little harder than their ★ partners.
