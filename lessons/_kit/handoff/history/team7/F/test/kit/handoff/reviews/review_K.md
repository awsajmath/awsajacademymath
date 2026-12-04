# Review: Kindergarten W07/W08 lessons

Sources read: all 6 Guide D teaching guides and the WRM answer sheets (Y1 Spr B1 Steps 11, 12; Spr B3 Steps 1, 2, 6, 7). Every problem was rendered to PNG (rev_K/<ID>-N.png) and looked at; every answer was recomputed.
Checks after fixes: `import lessons` has no skipped defs; check_new.py says OK for all 6 (17 slides each); audit.py reports "problems missing something: 0".

## Warm-up wording across all 23 K lessons
I wrote a script (rev_K/tools/wtmpl.py). It masks pictures, choice values, digits and number words, then counts each warm-up wording across lessons.LESSONS. Before the fixes, 11 wordings used in the new lessons appeared more than 3 times (for example "Circle the bigger number." 12 times, "Circle the triangle." 5 times and "1 more than # is" 5 times). After the fixes, 0 wordings used in a new lesson appear more than 3 times. Most of the new wordings appear only once. The highest count is 2.
Old lessons still repeat these among themselves: "Circle the number N" (16), "Circle the bigger number" (10), "What comes next?" (10), "Circle the smaller number" (7), "Count back. #, #, #" (5). That is the warm-K pass's job. Re-run wtmpl.py after that pass.

## K_Compare_numbers_to_20
- Warm row 2 ("1 more than 6 is", "1 less than 13 is") was a wording used more than 3 times. Fixed: 6 frogs and 1 more jumps in (7); which number is 1 less than 13, from 14, 12 and 3 (12).
- Warm row 3 ★ "Circle the rectangle" had a square beside the rectangle. A square is also a rectangle, so it had two right answers, and the wording was overused. Fixed: "Put an X on the square." (circle, square, triangle).
- Warm row 4 ★ "Circle the longer pencil" was overused. Fixed: "Which pencil is longer? Circle it."
- Exit 1 had two tasks (the symbol circle plus a greater/less phrase row), and the exit slide said only "Write < or >." with no numbers. Fixed: one task, as in Guide D: "Write < or >: 15 ○ 13." The circle in the picture is the only place to write.
- Everything else checked OK: maths, WRM fidelity (ten frames, number line, symbols, jars), exit matches Guide D, show call OK, no repeats.

## K_Order_numbers_to_20
- Warm row 1 "Circle eight / seventeen" was close to the old "Circle the number N" wording (16 uses). Fixed: "Write the number. eight = ☐" and "seventeen = ☐" (K.CC.A.3, so still not the lesson's cluster).
- Warm row 3 ★ "Circle the square" was overused. Warm row 3 ★★ "Circle the 2 rectangles" had a square in the picture (ambiguous). Fixed: "Which shape is a circle? Circle it." and "Circle all the squares." (square, rectangle, triangle, small square: 2).
- The warm-up tip was updated to match.
- Checked OK otherwise. Note: the WRM answer for worksheet Q5 (counters between 9 and 17) accepts 9 to 17. Our You Do ★★★ accepts 10 to 16, following the Guide D "between does not include 17" advice. Teacher may decide.

## K_Count_from_20_to_50
- Warm row 2 ★ "Circle the bigger number" (12 uses). Fixed: "Which is more, 7 or 5? Circle it."
- Warm row 3 "Circle the circle" and "Circle the triangle" were both overused. Fixed: "Put an X on the triangle." and "Circle the 2 shapes that are the same." (triangle, circle, rectangle, circle).
- Warm row 4 ★ "Circle the shorter pencil" was at its limit. Fixed: "Which cube train is shorter? Circle it." (8 and 5 cubes).
- Exit 1 had the track blanks and a separate row "38, 39, ☐, ☐, 42" (two places to write). Fixed: the track is the only write-in place.
- You Do 5 Guide steps said "Before 36 on this track: 37". That contradicts the lesson's "before = 1 less". Fixed the steps and the watch line to "1 more than 36".

## K_20_30_40_and_50
- Warm row 1 "1 less than 9 is / 1 more than 17 is" was overused. Fixed: "Draw 1 more counter. How many now?" on a ten frame of 8 (9), and "There are 17 cubes. Add 1 more cube. How many now?" (18). The ★★ item avoids ten frames, so it stays clear of the Check (reading ten frames). The Rotate line and the tip were updated.
- Warm row 2 "Circle the smaller / smallest number" was overused. Fixed: "Which is less, 10 or 7? Circle it." and "Which number is the smallest? Circle it."
- Warm row 3 ★ "Circle the triangle" was overused. Fixed: "Which shape is a square? Circle it."
- Left as flagged: Exit 1 (4 full ten frames, 4 tens in 40) and I Do 3 (4 rods, 4 tens in 40) share the number and the sentence frame. The step has only 20, 30, 40 and 50, and every other choice repeats another item. The models differ.

## K_The_number_line_to_50
- Warm row 1 ★★ "How many counters?" was also used in Count from 20 to 50. Fixed: "How many cookies?" (14). A crayon picture was tried first, but it was too thin to count.
- Warm row 2 "Circle the bigger number" (12 uses) and "Circle the greatest number". Fixed: "Which box has more pears? Circle it." (9 and 6) and "Which number is the greatest? Circle it."
- Warm row 3 ★ "Circle the square" was overused. Fixed: "Put an X on the circle."
- Warm row 4 "Circle the shorter tower" and "Circle the tallest tower" were overused or at the limit. Fixed: "Which tower is shorter? Circle it." and "Which tower is the tallest? Circle it."
- Exit 1 had an unlabelled line and a separate row "30, 31, ☐, ☐, ☐, 35". Guide D says "each on a mark". Fixed: write-in boxes on the marks for 32, 33 and 34, with no separate row. Exit 2: boxes on the 20 and 30 marks, plus only "It goes up in ☐".

## K_Estimate_on_a_number_line_to_50
- Exit 2 did not match Guide D. Guide D asks: an arrow near 40 on a 40 to 50 line, estimate it and say why (about 41). The builder had moved that item to We Do 3 and used "12 on a 10 to 20 line" for the exit. Fixed: the exit is now Guide D's item ("It is about ☐", accept 41 or 42; "It is closer to 40 / 50"). We Do 3 now uses a different item: an arrow near 40 on a 30 to 40 line (about 39, accept 38 or 39). The Guide Exit list, the exit _gd and the We Do 3 _gd and notes were updated.
- Estimate ranges are now stated the same way everywhere:
  - We Do 2: 41, 42, 43 or 44.
  - We Do 3: accept 38 or 39.
  - You Do 5: accept 31 or 32, and 36 to 38. Its tell line matches.
  - You Do 8: A, accept 33 to 35; B, 40; C, accept 46 to 48. Its tell line matches.
  - Exit 2: accept 41 or 42.
  - The guide's You Do section now has an "Accept close estimates" note.
- Warm row 3: "Circle the circle" was overused, and "How many rectangles?" had a square in the picture (2 or 3?). Fixed: "Which shape is a triangle? Circle it." and "How many rectangles?" with a wide and a tall rectangle, a triangle and a circle (2).

## Helper _w07_k.py
No change needed.

## For the teacher to decide
1. Order numbers to 20, You Do ★★★: we accept 10 to 16 counters. The WRM answers accept 9 to 17.
2. 20, 30, 40 and 50: Exit 1 and I Do 3 are both "4 tens in 40" (different models). This is unavoidable with only four numbers in the step.
3. Old K lessons still overuse some warm-up wordings among themselves (listed above). The warm-K pass should clear these. Re-run rev_K/tools/wtmpl.py afterwards.
