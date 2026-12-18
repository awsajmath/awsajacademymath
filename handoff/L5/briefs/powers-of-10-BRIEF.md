# L5 Write it brief: powers-of-10 (multiply and divide by 10, 100 and 1,000)

The Write it text for "35 × 10 =", "4,300 ÷ 100 =", "0.629 × 1,000 =", "100 × 8 =", "Divide 220 by 10", "What is 10 times the size of 274?" and the facts, missing numbers, claims and stories of the core lessons. Students are ELL and SPED, G2-G5, so every line is short, plain and mathematically correct. The words follow L6's See it (cpa_types.js powers-of-10 template): a place value chart, every digit moves 1, 2 or 3 places left (× 10, 100, 1,000) or right (÷), then "Write 0 in each empty place up to the ones". Make it exchanges each place value counter for one 10, 100 or 1,000 times bigger or smaller. Never "add a zero": the digits move.

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/powers-of-10.md, 125 problems in 33 lessons) plus the non-quick problems of the 13 core lessons (g3-multiply-by-10, -by-100, g3-divide-by-10, -by-100, g3-divide-a-1-digit-number-by-10, -a-2-digit-number-by-10, -a-1-or-2-digit-number-by-100, g4-multiply-by-10-100-and-1000, g4-divide-by-10-100-and-1000, g4-powers-of-10, g5-powers-of-10, g5-multiply-by-10-100-and-1000, g5-divide-by-10-100-and-1000): 251 problems, 2 already had entries, so 249 are new.
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }.
- Work folder: /home/claude/l5work/p10/ (sel.json the list; drafts/lib.py parses the facts and works the answer with exact decimals; fact.py the builder, which asserts every answer against the card key; b1.py the facts, b2.py the hand entries; fix.py; build.py writes out/).

## One fact
"Write 35 in a place value chart: 3 tens and 5 ones." / "× 10: every digit moves 1 place to the left." / "3 tens become 3 hundreds. 5 ones become 5 tens." (one or two non-zero digits) / "Write 0 in the empty ones place." ("Write 0 in each empty place up to the ones." for 2 or more; ÷ to under 1: "Write 0 in the ones.", "Write 0 in the ones and the tenths.") / "So 35 × 10 = 350."
- "100 × 8" first says "100 × 8 is the same as 8 × 100."; "10 times the size means × 10."; "One-tenth the size means ÷ 10."
- why: "Every digit moves 1 place left, so the number is 10 times bigger. Check: 350 ÷ 10 = 35." say: "× 10: 1 place left." / "Write 0 in the ones." / "35 × 10 = 350."

## Two or three facts (Q1)
One line per fact: "47 × 100: digits move 2 places left. 47 × 100 = 4,700." Then the So line with every equation, or "So the answers are 470, 4,700 and 47,000." when it would pass 15 words.

## Other kinds in the core lessons (written by hand)
Missing numbers by the inverse ("? ÷ 10 = 36. Use the inverse: 36 × 10."), the missing power by counting places ("2 tens became 2 thousands: 2 places left. 2 places left is × 100."), true or false lists (one verdict per item), circle all that equal (one check per card), compare (work out each side), 40 × 3 by a fact ("4 tens × 3 = 12 tens. 12 tens is 120."), split then divide (43 = 40 + 3), × 200 as × 2 then × 100, ÷ 20 as ÷ 2 then ÷ 10, tens and hundreds in a number, rows of the Gattegno chart, and stories (boxes of 100, gems of 100 points, cm to m, riyals from dirhams).

## QC (done for every entry)
Every built answer asserted against the card key (exact decimals); empty Exit keys worked out, with a note; the hand entries checked one by one. check_write rules and chain.py clean (0 chain errors; the arithmetic flags left are chained or quoted wrong sums, e.g. Kim's 28.600). Only the last step starts with "So"; no So line over 15 words, no other step over 17; say chunks at most 7 words. No "add a zero"; US spelling; no em dashes.
