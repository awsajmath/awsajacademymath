# L5 Write it brief: count-objects (K: count a set, count only one color, ten frames, count each group and the total)

The Write it text for K counting. Students are ELL and SPED, aged 5 to 6, so every line is very short and concrete: touch and count, one number word per object, the last number you say is how many. The words follow L6's See it for this type (cpa_types.js count-objects template): a dot for each object in rows of 5, each dot ticked as it is counted; ten frames "The top row is full: 5. Count on along the bottom row"; groups counted one at a time, then all ("count the cookies, then keep counting the balls"). Make it puts a counter on each object and moves it onto a ten frame, 1 at a time.

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/count-objects.md, 121 K problems in 64 lessons; 17 already had Write it entries and were kept) plus the non-quick problems of the 5 core counting lessons with no entry yet (k-count-objects, k-count-objects-from-a-larger-group, k-count-within-20, k-represent-objects, k-sort-into-categories-count-each-group-and-find-the-total): 140 problems in 56 lessons (104 typed count-objects, 36 untyped).
- Text, keys, card and type from dump.js on the K lessons only (`^k-`).
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }, bare problem ids as keys.
- Work folder: /tmp/l5w2/co/ (gen.py builds the set, only-one-color and ten frame entries from the card text and key; hand.py writes the rest; build.py checks every entry against its key).

## Kinds
1. Count a set (89 by script): "Touch each apple once." / "Say 1 number for each: 1, 2, 3, 4, 5." / (non-quick) "The last number you say is how many." / "So there are 5 apples." More than 7 numbers go on 2 lines ("Keep going: 7, 8."). Quick problems (Warm-up, Check) leave out the "last number" line.
2. Count only one color: "Find the red cubes." / "Skip the yellow cubes." / "Touch each red cube. Say 1 number for each: 1, 2, 3, 4." / "So there are 4 red cubes."
3. Ten frame (more than 5): "The top row is full: 5." / "Count on along the bottom row: 6, 7, 8." / "So there are 8 counters." A full frame: "So there are 10 counters. The frame is full." (why: "A full frame is 10."). "1 space is empty": the line "1 space is empty." before the So line (why: "A full frame is 10. 1 space is empty, so it is 1 less.").
4. Groups and total: one line per group counted from 1 ("Count the apples: 1, 2, 3."), then "Now count all. Start at 3. Keep counting: 4, 5." / "So there are 3 apples and 2 cars. The total is 5." Groups with no total: one line each, then the So line.
5. Hand-written kinds in the core lessons: started counts ("1 to 5 are counted. Start at 5."), count both ways, Tiny / Noor / Rami claims ("So circle False. There are 7 apples."), circle N objects ("Stop at 3. Draw a ring round them."), how many are not circled (count outside the ring), draw N counters and 1 counter for each object ("Fill the top row first, from the left."; "5 on top, 2 below."), dominoes (count the left side, do not start again, keep counting on the right side), which ten frame shows N, color then count, fewer / more ("4 is fewer than 6."), the one in the wrong group.

## Class echo (say)
2 to 4 chunks, 7 words or fewer, plain, no rhymes: "Touch each apple once." / "Say 1 number for each." / "There are 5 apples." Frames: "The top row is 5." / "Count on along the bottom." Groups: "Count each group." / "Then count all." / "The total is 5."

## Answer rules
- goal: "We find: how many apples?" (never the answer).
- Counting lists end on the last object (they reach the key), but the answer sentence comes only in the So line; only the last step starts with "So".
- answer: one sentence in words ("There are 7 crayons.", "False. There are 9 cars.", "Circle frame B. It shows 9.").
- No decimals, no "interval", no number bigger than the card's. US spelling, no em dashes.

## QC (done for every entry)
Every key number (or the guide's "Write N" where an Exit key is empty) is in the So line or the answer; every True / False / Yes / letter key is in the So line; no step over 15 words, no say chunk over 7. check_write.py, cw.py and chain.py clean (chain.py: only the 4 known errors on main). 4 entries carry a "note" (empty Exit keys: k-count-objects exit-0, k-count-objects-from-a-larger-group exit-0, k-represent-objects exit-0, k-sort-into-categories-count-each-group-and-find-the-total exit-0).
