# L5 Write it brief: fraction-of-set (a fraction or percent of an amount, and the whole from a part)

The Write it text for "3/4 of 12", "Half of 18 =", "25% of 80", stories ("Sara eats 3/8 of the 24 dates") and the whole from a part ("2/5 of a number is 6", "1/3 of = 4", "50% of a number is 250"). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow L6's See it (cpa_types.js fraction-of-set template): a bar in equal parts, the parts asked shaded. K-G1 say "Share 12 into 4 equal parts" (no ÷); G2+ "Find 12 ÷ 4." and then take the parts asked. Make it shares counters onto plates (10 cups of 10% for percents).

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/fraction-of-set.md, 292 problems in 97 lessons) plus the non-quick problems of the 21 core lessons (k-find-a-half-of-a-quantity, k-find-a-quarter-of-a-quantity, k-recognise-a-half-of-a-quantity, k-recognise-a-quarter-of-a-quantity, g1-find-a-half, g1-find-a-quarter, g1-find-a-third, g1-find-three-quarters, g1-find-the-whole, g2-unit-fractions-of-a-set-of-objects, g2-non-unit-fractions-of-a-set-of-objects, g2-reasoning-with-fractions-of-an-amount, g4-calculate-a-fraction-of-a-quantity, g4-find-the-whole, g4-fraction-of-an-amount, g5-fraction-of-an-amount, g5-fraction-of-an-amount-find-the-whole, g5-find-a-percent-of-a-number-with-a-percent-bar, g5-percentage-of-an-amount-one-step, g5-percentage-of-an-amount-multi-step, g5-percentages-missing-values): 448 problems. 135 already had entries (the K and G1 half, quarter, third and three quarters lessons, done in the fraction-of-shape pass, and a few times tables Warm-ups) and were left alone, so 313 are new.
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }, bare problem ids as keys.
- Work folder: /home/claude/l5work/fraction-of-set/ (sel_sorted.json the list, drafts/lib.py part() and whole(), b1-b3.py the entries, fix.py, build.py writes out/).

## A part of an amount
- K-G1 unit fraction: "Draw a bar for 8 in 2 equal parts." / "Share 8 into 2 equal parts: 4 in each part." / "So half of 8 is 4."
- G2+ unit fraction: "Draw a bar for 18 in 2 equal parts." / "Half is 1 part. Find 18 ÷ 2 = 9." / "So half of 18 = 9." (the card's "is" or "=").
- Non-unit: "Draw a bar for 12 in 4 equal parts." / "Find 1 part: 12 ÷ 4 = 3." / G2 "3/4 is 3 parts: 3 + 3 + 3 = 9." (5 parts or more: count in 2s), G3-G5 "3/4 is 3 parts: 3 × 3 = 9." / "So 3/4 of 12 = 9."
- Percents use the template's parts: 50% 2 parts, 25% 4, 20% 5, 10% 10, 30% / 40% / 60% / 70% / 80% / 90% 10 parts ("Each part is 10%."), 75% 4 parts. "Find 1 part: 50 ÷ 10 = 5." / "40% is 4 parts: 4 × 5 = 20."
- Two-box cards ("1/4 of 28 = 3/4 of 28 =", "10% of 500 = 30% of 500 =") say both in the So line.
- Fractions written as the card writes them ("half", "1 half", "1 fourth", "3 quarters", "3/4", "25%"); the bar picture keeps 1/b under the parts (L6).

## The whole from a part
"Draw a bar in 3 equal parts. 1 part is 4." / "Each part is 4. Write 4 in every part." / K-G1 "Count all 3 parts: 4, 8, 12." G2 "Add the 3 parts: 4 + 4 + 4 = 12." G3+ "All 3 parts: 3 × 4 = 12." / "So the whole is 12." Non-unit: "2 parts are 6." / "Find 1 part: 6 ÷ 2 = 3." / "All 5 parts: 5 × 3 = 15." Why: "Check: 15 ÷ 5 = 3, and 2 parts are 2 × 3 = 6."

## Other kinds (written by hand)
How many are left or the rest (find 1 part, then the parts left), spent and left money stories (QR beside prices, riyals in the words), "Sam spends 1/3 and has 40 riyals left" (the 2 parts left are 40), True or False and agree / disagree items (one check and verdict per item, then one So line), which is greater, 4/8 is the same as 1/2, missing numerator, 15% = 10% + 5%, 99% = 100% − 1%, 45% = 50% − 5%, 1% of a number, percent missing values (1 part, then all 10 or 100 parts).

## QC (done for every entry)
Built from explicit numbers in drafts/b1-b3.py; every So line checked against the card key (or worked out where an Exit key is empty, with a note). check_write.py: only chained-sum and comma-number false positives ("3 + 3 + 3 = 9" read as "3 + 3 = 9", "8,000 − 80" read as "000 − 80"); "lots of" replaced by "groups of". chain.py 0 errors. No say chunk over 7 words (signs count), no step over 17. US spelling, no em dashes.
