# Review: Grade 5 W07/W08 lessons

Checks run after the fixes: `python3 -c "import lessons"` printed no skipped defs. check_new.py said OK for all 5 lessons (17 slides each). audit.py reported "problems missing something: 0".
Every answer was recomputed (warm-up, check, I Do, We Do, You Do, exit, guide watch lines), and every WRM Guide D, worksheet and answer sheet was read (steps 4 to 7).
All 55 pictures were rendered to PNG (rev_G5/) and looked at.

## Add and subtract decimals (G5_Add_and_subtract_decimals, WRM Y6 Spr B3 S4)
- Every answer is correct, and every error value in the watch lines checks out (3.41, 6.60, 15.985, 2.292, 11.31, 11.24, 9.26 and the rest).
- Fidelity: it follows the WRM route (2.5 + 3.16, 3.108 + 2.154, 3.18 − 1.6, then 6.73 − 1.3, 15.027 + 9.58 and 0.468 − 0.28). The exit is the Guide D exit (12.25 ± 3.09). The show call uses a new item (Max), so it does not repeat Tiny's You Do item. Fine.
- Pictures: the decimal points sit on one fixed line, and the orange placeholder 0 is clear. Grid paper is on every plain calculation.
- Nothing to fix.

## Multiply by 10, 100 and 1,000 (G5_Multiply_by_10_100_and_1000, S5)
- 14.3 × 200 = 2,860 is confirmed (14.3 × 2 = 28.6, then × 100). The WRM answer sheet also says 2,860. The Guide D show call ("Kim's 28.6 × 100") describes the same step, so WRM is consistent and the build is right.
- The card puzzle answer lists all 3 ways (× 1 × 1,000 × 1,000; × 10 × 100 × 1,000; × 100 × 100 × 100), matching WRM.
- FIXED: the ★★★ prompt "Is Kim correct? Explain the mistake." gave the answer away. It now reads "Is Kim correct? Explain."
- Minor, left: the Guide D I Do also models 0.6 × 1,000 on the Gattegno chart. The lesson's Gattegno shows × 10 and × 100 only, and × 1,000 comes in I Do 3 on the place value chart. This is acceptable.

## Divide by 10, 100 and 1,000 (G5_Divide_by_10_100_and_1000, S6)
- All answers are correct. Exit 1 is the Guide D exit (506 ÷ 100, 2.4 ÷ 100), and those items were kept out of You Do.
- Exit 2 uses 63 ÷ 100 = "63.00" in place of the guide's 54 ÷ 100, so it does not echo Dexter's 54.00. The show call (Sam 702 ÷ 100) is new.
- Pictures: grey zeros only hold a place, and the arrows land in the right columns.
- Nothing to fix. Minor, left: the WRM table of 30 and 9 ÷ 10/100/1,000 is not used.

## Powers of 10 with exponents (G5_Powers_of_10_with_exponents, custom #33, 5.NBT.A.2)
- The lesson covers the standard: the number of zeros equals the exponent, the digits move left or right, and it uses whole-number exponents.
- ¹ ² ³ read correctly. The Andika and Lexend fonts have these characters, and the same characters appear on the slides and the sheet (174 and 33 uses). "10^" appears only in the page title, which is the exact given title. The SVG exponents sit raised and do not overlap.
- FIXED: the You Do ★★★ paper clips item (450 ÷ 10³ = 0.45) repeated We Do 4 (450 ÷ 10³). It is now 640 g ÷ 10³ = 0.64 g, with the guide updated to match.
- FIXED: the I Do 3 prompt "Where does the decimal point go?" went against the teacher's convention (the point stays still, the digits move). It is now "Which columns need a 0?", which matches its notes.

## Multiply decimals by integers (G5_Multiply_decimals_by_integers, S7)
- All answers are correct (8.49, 24.06, 19.44, 12.54, 13 kg and the rest).
- FIXED: WRM's key misconception was missing. Guide D (Q8, the show call and the misconception table) uses Amir: 34 × 4 = 136, then × 10 = 1,360. The ★★★ Amir item had been changed to a different error (12.16). It is now WRM's error, answer 13.6, which links to We Do 4 (213 × 4 to 21.3 × 4). The _gd and the guide's "Avoid" are updated; the 12.16 error stays in the Avoid and the watch lines.
- FIXED: exit 1 says "Use the column method" but had no grid. It now has a colmul("4.3", "4") grid on the sheet. The exit slide stays text only (checked in index.html).
- FIXED (warm-up): the Patterns ★ item "Rule: add 7. 12, 19, 26, ___" was the same sequence as W09 Multiply_and_divide_decimals_in_context ("5, 12, 19, 26, ___"). It is now "Rule: add 8. 14, 22, 30, ___" (38).

## Warm-ups (all 5)
- Each lesson has 4 different strands with no NBT. All the skills come from earlier grades (Grade 4 fractions, conversions, symmetry, triangle types, elapsed time). Every `slide` matches its `q`, and each Rotate line matches the lesson's warm_domains. Apart from the one repeat above, there are no exact repeats against the other G5 lessons.

## Teacher to decide (not changed)
1. Some warm-up item types are close across neighbouring lessons, though the numbers differ. Elapsed time across noon or midnight appears in Multiply by 10/100/1,000, Powers of 10 and Multiply decimals by integers. Square or rectangle perimeter and area appear in Add and subtract decimals and in Powers of 10.
2. The "Measurement" warm-ups use customary conversions: gallons, quarts and pints in Divide by 10/100/1,000, and inches, feet and yards in Multiply decimals by integers. These are Grade 4 skills, but Grade 5 teaches customary length again in W21.
3. The Multiply decimals by integers ★★ mixed set (5.2 × 4, 14.3 × 3, 6 × 9.1) has open work space but no printed grid. The guide calls for squared paper on the desk.
4. The page break and the 6-problem limit could not be checked in a browser (NOCHROME). No problem has unusually long text or a tall picture.
