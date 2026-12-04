# Review: Grade 4 W07/W08 lessons

Checks after the fixes: `python3 -c "import lessons"` printed no skipped defs. check_new.py said OK for all 8 lessons (17 slides each). audit.py said "problems missing something: 0". Exit slides are text only (checked in index.html).
I read the WRM Guide D for all 8 steps and the step 7 worksheet. I recomputed every answer (warm-up, check, I Do, We Do, You Do, exit, show calls, and the numbers in the watch lines). I rendered every svg to PNG (rev_G4/, contact sheets sheet_L1 to sheet_L8) and looked at each one.

## L1 Multiply a 2-digit number by a 2-digit number (G4_Multiply_2digit_by_2digit, Y5 Spr B1 S3)
- FIXED: the exit did not match Guide D. It is now 23 × 14 (322, rows 92 and 230) and "Kim says 47 × 63 = 423. Estimate to show Kim is wrong. Then find the mistake." (3,000 estimate, no placeholder, 2,961). Frames for the estimate, the mistake and the answer were added. The guide Exit section and the exit _gd notes were updated.
- FIXED (helper): the column grid had no room for exchanged digits. `lmul` now takes `xrow=True`, which adds a short pale-yellow dashed strip under each partial-product row for the small exchanged digits. The default is off, so no other picture changes. Only L1 uses `lmul`. The Sheet guide says what the strip is for.
- FIXED (warm-up): 5/10 vs 7/10 used tenths, which come in G4 W17 and are not a Grade 3 denominator. It is now 5/8 vs 7/8.
- Everything else is correct: area model cells, Sam's missing-placeholder error, Tiny's missed exchange (124), the missing digits (1, 2, 3), and the word problems (1,456 and 2,432).

## L2 Short division (G4_Short_division, S7)
- FIXED: the exit did not match Guide D. It is now 615 ÷ 5 = 123 and "552 ÷ 6: what do you write in the hundreds place?" (0, then 92). The guide and _gd were updated.
- FIXED (omission): WRM step 7 includes a first digit smaller than the divisor (552 ÷ 6), but the lesson never modelled it. We Do 3 (816 ÷ 8, a second middle-0 item) is now 296 ÷ 4 = 74, with a 0 in the hundreds and 2 hundreds brought to the tens. Its _gd and a We Do watch line were added.
- FIXED: Tiny's ★★★ 615 ÷ 3 = 25 would have echoed the new exit's 615. It is now 618 ÷ 3 = 26 (correct answer 206), with the steps and the watch line updated.
- FIXED (DMSB): the Learn rule said "divide, multiply, subtract, then exchange" and never named Bring down. It now says "Divide, Multiply, Subtract, Bring down: bring what is left to the next digit and write it small (exchange)". I Do 1 now says "B: nothing to bring down". The pictures match WRM's short division: small red exchanged digits in front of the next digit, beside the DMSB card. No wording conflicts remain.

## L3 Divide a 4-digit number by a 1-digit number (G4_Divide_4digit_by_1digit, S8)
- FIXED: the exit is now the Guide D exit: 6,115 ÷ 5 = 1,223 and "9,306 ÷ 3: what goes in the tens place?" (0, then 3,102). The guide and _gd were updated.
- FIXED: the Learn rule now uses the same DMSB wording as L2.
- FIXED: Tiny's watch line said "Writing 0,450 ... No digit in the thousands". It now matches the L2 placeholder language: "The 0 above the 3 only holds the place. The answer is 450."

## L4 Divide with remainders (G4_Divide_with_remainders, S9)
- FIXED: the exit is now the Guide D exit: 8,407 ÷ 4 = 2,101 r 3, and "Greatest remainder when you divide by 8? Why?" (7). The guide and _gd were updated, and the watch line covers the dropped 0.
- FIXED (warm-up): the Measure ★★ item "750 g + 480 g" was a bare computation. It is now a mass word problem (rice and lentils, 1,230 g).
- FIXED: the check watch line "Writing 2,012 ... 3 digits in, 3 digits out" was implausible. It is now "Writing 21 (stopped after the tens)".
- FIXED (DMSB): I Do 2 now says "There is no digit left to bring down, so the 1 is the remainder."

## L5 Efficient division (G4_Efficient_division, S10)
- FIXED: the Learn picture was I Do 1 already solved (40 ÷ 8 → 20 → 5). It is now WRM's 32 ÷ 8 (an 8 × 4 array, then 16, then 4).
- FIXED: the exit is now the Guide D exit: 396 ÷ 6 (÷ 2 then ÷ 3: 198, 66) and "12 ÷ 4 = 3. Use it to work out 1,200 ÷ 4" (300). The guide and _gd were updated.
- Judged: teaching ÷ 8 as ÷ 2 then ÷ 4 before the Factors lesson is fine. WRM step 10 only needs multiplication facts for the divisor (8 = 2 × 4), which Grade 4 students know from 3.OA. The lesson does not need the word "factor", and it guards against the step-10 error (6 = 3 + 3) explicitly.

## L6 Common multiples (G4_Common_multiples, Y5 Aut B3 S2)
- FIXED: the guide's Avoid said "Lowest common multiple". It now says "Least common multiple" (US and CCSS), comes in Grade 6 (6.NS.B.4), and tells teachers to say "the first common multiple". This matches WRM step 2, which does not formalise LCM.
- Exit: it keeps the Guide D task types (list the first common multiples; Tiny/Yusuf says the product is the first common multiple). The numbers are new (3 and 6; 8 and 10) because the guide's numbers (3 and 5 is I Do 2 here; 4 and 6 is G5's I Do) would repeat. All answers are correct, and the numbers differ from G5.

## L7 Factors (G4_Factors, S3)
- FIXED: exit 2 "Is 9 a factor of 74?" did not match Guide D. The guide's item (is 0.5 a factor of 11) tests that factors are whole numbers and that a number like 11 has only 1 and 11, and decimals are not taught until G4 W17. Exit 2 is now "Tiny says 17 has no factors. Is Tiny right?" (No: 1 and 17). The guide and _gd were updated. Exit 1 keeps the guide's task type (all factors of 54, not the guide's 32, which G5 uses).
- FIXED (warm-up): the ★★ item ordered 1/3, 1/10, 1/5 (not Grade 3 denominators). It is now 1/3, 1/8, 1/4. The Measure ★ item "9 L − 4 L" was too easy for Grade 4. It is now 24 L − 9 L = 15 L.

## L8 Common factors (G4_Common_factors, S4)
- FIXED: the Learn guide now says that WRM's "highest common factor" is the CCSS "greatest common factor". The vocabulary is consistent across L6 to L8: first common multiple (no LCM term), and greatest common factor (WRM step 4 does name it).
- Exit: it keeps the Guide D task types (common factors of a pair; GCF of a pair) with G4-sized new numbers (20 and 32; 28 and 42 → 14). The guide's 24 and 36 is G5's ★★★, and 60 and 84 is heavy for this class. All answers are correct.

## Warm-ups (all 8)
- Each lesson has 4 different strands. L1 to L5 avoid NBT and L6 to L8 avoid OA. All the skills are earlier ones (W01 to W04, or Grade 2 and 3). There are no exact repeats against the other G4 lessons or each other. Every slide matches its q, and every Rotate line matches warm_domains.

## Teacher to decide (not changed)
1. L5 uses "split the divisor (with ×)". WRM Guide D warns that "split" can invite adding and prefers "factor pair", but factors are only taught in W08. You could rename it "factor pair" after W08, or keep it.
2. Warm-up variety: Money appears in 6 of the 8 lessons. Shape items about rectangles, squares and right angles appear in L1, L3 and L4 (the numbers and questions differ).
3. L1 teaches the column method (the CCSS standard algorithm is 5.NBT.B.5). 4.NBT.B.5 asks for place-value strategies and area models, so the area model stays beside every early problem.
4. L3 ★★★ "1,045 × 6" uses the shared `colmul` grid (from _g5_w09, which I may not edit). It has no exchange row.
5. Page breaks and the 6-per-page rule could not be checked without Chrome. The renderer enforces the 6-problem limit. L1 grids are now about 0.5 cell taller per strip (two strips), so please look at the L1 sheet.
