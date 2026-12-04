# Review of existing Kindergarten lessons (W08 and W09)

Sources read: the Guide D teaching guides for all 5 steps (WRM Y1 Spr B3 S8, Sum B1 S2, Sum B4 S1, S2, S4), plus the worksheet, answers and slides for The number line to 100 and the worksheet and answers for Tens to 100. Every problem (warm-up, check, intro, I Do, We Do, You Do, exit) was drawn to PDF and PNG (out_exK/<ID>-N.png) and looked at, before and after the fixes. Every answer was worked out again.

Checks after the fixes: `import lessons` gives 166 lessons with no "skipped defs" line. check_any.py says OK for all 5. audit.py says "problems missing something: 0". There are no em dashes, no pig-related words and no he, she, his or her in the 5 files.

The main problem was repeats. In every lesson, at least one You Do or We Do item was the exit ticket word for word, or used the exit's exact fact. In 4 of the 5 lessons, the show call repeated an item.

## K_1_more_1_less (k_1_more_1_less.py)
- We Do 1 was "35 is 1 more than 34", which is the exit 2 fact. Changed to 46 to 47.
- We Do 3 (1 more than 29) and We Do 4 (1 less than 40) were the exit 1 facts. Changed to 1 more than 49 (50) and 1 less than 20 (19). The notes, _gd and guide "We Do" watch lines were updated to match.
- You Do 6 had "1 more than 34" (the exit 2 fact) and "1 more than 21" (the pair from You Do 2). Now 26, 36, 41 and 10 (answers 27, 37, 40, 9). The tell and watch lines were updated.
- You Do ★★★ 7 was exit 1 word for word (1 more than 29, 1 less than 40, on the same track). It is now a missing start in both directions: 1 more than ___ is 24, 1 less than ___ is 27, 1 more than ___ is 42 (answers 23, 28, 41). The steps, tell and watch lines were updated.
- The show call used 29 and 30, the exit's numbers. Changed to 47 and 48. The "Skip if overloaded" line now matches the new We Do numbers.

## K_Count_in_10s (k_count_in_10s.py)
- Check 2 was "count in 2s". The Awsaj K pacing teaches that in W31, so students have not learned it yet. Changed to "Circle fifty: 15 or 50" (the teen and ty words, taught in W07 "20, 30, 40 and 50"). The guide Check list and _gd were updated.
- We Do 2 was the exit 1 track word for word. Changed to count back from 40 to 0 (WR slide 12 goes on to 0).
- You Do ★ 3 was I Do 2 word for word (4 full ten frames, 40). Changed to 2 frames (20).
- You Do ★★ 5 was nearly the exit (50, _, _, _, 10). Changed to _, 40, _, 20, _, 0 (answers 50, 30, 10).
- You Do ★★★ 8 (Tiny) used the same 4 frames as I Do 2. Changed to 3 frames (30).
- Guessed pronouns: "He needs 40 balloons" (Tom) and "Sam starts at 6. He counts" were both reworded with no pronoun.
- Exit 1 had the blanks twice (on the track and on a second line). The track is now the only place to write.

## K_Count_from_50_to_100 (k_count_from_50_to_100.py)
- I Do 2 was exit 1 word for word (57, 58, ... and "the number after 59"). Changed to count on from 94 to 100 ("the number after 99 is 100"). The notes, _gd and teaching route were updated.
- We Do 2 and We Do 3 practised the exit's own 59 to 60 crossing. They now use 87 to 92 (Tiny missed 90) and "sixty-nine, seventeen" (seventy, not seventeen). The guide watch line was updated.
- The show call ("Tiny said 58, 59, 61") repeated We Do 2. It is now "Ron counts back 67, 66, 65, 63. What did Ron miss?" (64).
- "Circle the numbers she will say" (Kim) now says "Kim".
- Exit 1 and exit 2 each had two places to write the same answer. Exit 1 now has only the track. Exit 2 now has a track with no blank, plus the frame "After 79 comes ___".

## K_Tens_to_100 (k_tens_to_100.py)
- You Do ★ 3 was the exit (7 full ten frames). Changed to 4 frames (40).
- We Do 1 table row "70 = ___ tens" was the exit fact. Changed to 90. The rows are now 60, 80 and 90 = ___ tens.
- In the We Do 1 table, the headers "Number" and "How many tens?" ran into each other, and the rods went past the column edge. The columns are now wider.
- You Do ★ 1 is now WR worksheet Q1 (30 apples). 40 apples was the same number as I Do 1.
- You Do ★★★ 7 repeated We Do 3 (Tiny's "6 and 3 is 9", 63). Changed to 8 bundles and 1 loose straw (81, not 9).
- The show call ("Is 73 a multiple of 10?") repeated I Do 3. It is now the Guide D show call: 5 bundles and 1 loose straw (51).
- "What is his score?" (Ron) now says "Ron's score".
- The exit 2 picture had an "=" between the rod and the cubes, which gave the true-or-false answer away. A new local picture (rod_over_ones) shows a rod above 10 cubes, with no sign. The shared helper was not changed.

## K_The_number_line_to_100 (k_the_number_line_to_100.py)
- You Do ★★ 6 was exit 1 word for word (an arrow at 75 on a 70 to 80 line). It now has 2 arrows to read, at 72 and 77 (WR worksheet Q4 idea).
- You Do ★★★ 7 used 39, the exit 2 number, and its letters A, B and C ran in the same order as the numbers. It now uses 28, 65 and 92, with the letters mixed: C, A, B.
- The show call ("Where does 94 go?") repeated We Do 4. It is now 47 ("Just left of 50").
- Warm-up row 3 ★ ("Circle the circle.", same picture) was the same item as Count in 10s, the W08 lesson just before. It is now "Circle the small circle."
- The 1s lines and 10s lines were too narrow at W=420 or 440: two-digit labels nearly touched, and the We Do 1 arrow boxes touched. They are now W=600 (the local ones() and tens() defaults, and We Do 1 and You Do 4 to 7).
- Exit 1 had a box on the arrow and a frame. The arrow now has no box, so the answer goes in the frame only.

## Defs files changed
k_1_more_1_less.py, k_count_in_10s.py, k_count_from_50_to_100.py, k_tens_to_100.py, k_the_number_line_to_100.py. No helper files or other lessons were touched. Backups from before the fixes are in out_exK/backup/.

## For the teacher to decide
1. Count in 10s: Guide D lists "count in 2s" as a prerequisite (WR Step 1). The Awsaj K pacing teaches it in W31, so the check now uses teen and ty words (fifty) instead.
2. The number line to 100: Guide D says "Avoid jumping in 10s". But the WR slides (a 0 to 50 line going up in 10s) and worksheet Q3 (a 0 to 100 line) use 10s lines. The lesson keeps I Do 3, We Do 2 and You Do 5 as 10s lines.
3. Some items share a number with another item but use a different model. These come from WR or Guide D. For example, in Count in 10s, I Do 1 (bead string) and We Do 4 (Kim on the grid, WR slide 13) both give 10 to 50. In 1 more, 1 less, I Do 2 (1 less than 35) is the inverse of exit 2 (1 more than 34). In Tens to 100, check 3 (1 ten = ___ ones, the Guide D gate) has the same fact as exit 2.
4. Warm-ups still have 2 Counting and Cardinality rows each, plus Shape and Length from PreK. This follows the documented warm-K decision: only CC has been taught by W08 and W09. It was not changed.
