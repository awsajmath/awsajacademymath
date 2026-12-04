# Review of existing sample lessons (lessons.py): NAME = samples

Both lessons were checked against WRM Guide D, the worksheet, BRIEF_W07 and the house rules. I rendered all the pictures and looked at them.
Checks after the edits: `import lessons` gives 165 lessons, the same count as before (163 defs + 2), with no "skipped defs" line. check_any gives OK for both. The audit gives "problems missing something: 0".

## G1_Recognise_tens_and_ones (Grade 1, W05, WRM Y2 Aut B1 S3)
- You Do had 7 items. Added a second ★★★ from WRM worksheet Q9: "Jo needs 68 candles. Jo has 4 boxes of 10 candles. How many more?" Answer 2 tens 8 ones = 28. It has a frame and a full Guide D note.
- Picture bug: svg.packs put the 6th loose object on a second row outside the picture. In We Do "36 pencils" only 5 pencils showed, and the 6th overlapped the 1st. In the Exit "86 / Tiny 14" the 6th dot was cut off. Fixed with a local `_packs_fit()` in lessons.py that puts all loose ones in one row. svg.py was not touched.
- You Do ★ base-10 showed 25, the same number as the ★★★ Tiny item (25). Changed it to 3 tens 4 ones = 34 and updated its note.
- "Tiny says he has 70 balloons" had a guessed pronoun. Now "Tiny says they have 70 balloons".
- The intro vocabulary "number" did not match Guide D and the Learn guide ("represent"). Now ("represent", "stands for, is worth").
- The Exit section of the guide described 4 rods and 7 cubes = 47. That is the I Do item, not the exit as built. Now it describes 4 packs and 5 loose ones = 45.
- The show call "3 boxes and 6 loose = 36" repeated We Do item 3. Now 5 boxes and 3 loose = 53.
- "Skip if overloaded" now also names Jo's candles.
- Two Watch-for lines had no response line (the ★★ 83 item and Tiny). Response lines added.
- Warm-up (Time, Add, Length, Shapes): all earlier K skills, no repeats with neighbouring lessons, answers correct. No change.

## G4_Multiples (Grade 4, W08, WRM Y5 Aut B3 S1)
- You Do had 7 items. Added a ★★★ from WRM worksheet Q10, scaled down: "Write all the multiples of 15 between 100 and 160." Answer 105, 120, 135, 150. Its note anchors on 15 × 10 = 150 and steps back in 15s.
- The We Do track counted in 6s (0, 6, … 30 …), which repeated Exit 1 ("first five multiples of 6"). The track now counts in 9s (0, 9, _, _, _, 45, _, _, _, 81, _). Notes updated, and Tier 2 now says to read down the 9s column of the multiplication chart.
- Exit 2 "Is 42 a multiple of 7?" had 42 printed in the You Do 7s track. It is now "Is 57 a multiple of 6? How do you know?" (No: multiples of 6 are even, 57 is odd). This is the Guide D exit type. Its note was rewritten.
- The show call "35, 84, 5, 70" repeated I Do item 2. Now "7, 17, 37, 77" (answer 7 and 77; having a 7 in the number is not a test).
- Guide fixes:
  - Check said "0, 6, 12". Now "0, 5, 10", to match the item.
  - Learn listed "digit sum", which is not in the lesson. Now "skip count", to match the intro.
  - We Do "Watch for" named the You Do 47 item. Now it names circling 13 or 23.
  - "Skip if overloaded" named a digit-sum test that does not exist. Now it names the multiples of 15 and Rosie and Jack.
  - Title "Avoid" now notes that Rosie and Jack is reasoning only.
- The Watch-for lines on the ★★ 5s and ★★ 8s items had no response line. Response lines added.
- Warm-up (Add and subtract, Place value, Fractions, Time): no OA, all earlier skills, answers recomputed and correct. No change.

## Files changed
- /home/claude/awsajacademymath/lessons/_kit/lessons.py: only the G1 and G4 blocks, their FRESH entries, their guide notes, and one new local function `_packs_fit`.

## For the coordinator or teacher
- The same svg.packs bug is in defs/g1_add_two_2digit_not_across_10.py: "Sam has 46 pencils" uses svg.packs(4, 6), so the 6th pencil is cut off. That is not my file. It can use `from lessons import _packs_fit`, or the fix can go into svg.py.
- defs/g1_add_and_subtract_10s.py uses guessed pronouns ("Alex … She", "Kim … She", "Tom … He"). That is not my file.
- G4 Exit 1 (multiples of 6) and Exit 2 (57 and 6) are parallel forms of the Guide D exit items (multiples of 4, and 47 and 4). The Guide D items themselves are You Do ★1 and ★★2, so the exit avoids repeating them.
- The new G4 ★★★ goes above 100 (range 100 to 160), as WRM's Q10 does (250 to 350). Teacher can decide if that is right for this group.
