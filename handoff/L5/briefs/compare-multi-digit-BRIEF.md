# L5 Write it brief: compare-multi-digit (compare and order numbers beyond 20, and decimals)

The Write it text for "Write <, > or =", "Circle the greater / smallest", "Order from smallest to greatest", "Circle all the numbers greater than", missing digits, numbers between, and the claim and choice problems of the core compare and order lessons, K-G5. The words follow the cards and CATALOG's See it (two place value charts lined up, first different column circled).

## Input and output
- Problem list (first pass, 18 Dec): the non-quick problems with no entry of the 15 core lessons: k-compare-any-two-numbers, k-compare-numbers-with-the-same-number-of-tens, g1-compare-numbers, g1-order-objects-and-numbers, g2-compare-numbers-to-1000, g2-order-numbers-to-1000, g3-compare-numbers-to-10000, g3-order-numbers-to-10000, g3-compare-decimals, g3-order-decimals, g4-compare-and-order-numbers-to-100000, g4-compare-and-order-numbers-to-1000000, g4-order-and-compare-decimals-same-number-of-decimal-places, g4-order-and-compare-any-decimals-with-up-to-3-decimal-places, g5-compare-and-order-any-integers. 257 entries (2 new files, 13 files with added keys, no key clashes). k-compare-numbers, k-compare-numbers-to-20 and k-order-numbers-to-20 are within 20 (compare-small), left out.
- Second pass: the L6 template's problems with no entry (72 of its 211, branch claude/project-thread-kjpzyq, PR 180): mostly Warm-up and Check "Circle the greater / smaller number" boxes in other lessons (e_pick). 329 entries in all, in 72 lessons (2 new files).
- Work folder: /tmp/l5c/ (lib.py builders: e_cmp, e_multi, e_order; ent1-5.py the entries; build.py merge and QC).

## Rules
1. Two whole numbers, K: "Count the tens: 4 tens and 7 tens." / "4 tens is less than 7 tens." / "So 40 < 70." Same tens: "Count the tens: 6 tens and 6 tens. The same." / "Ones: 8 and 6. 8 ones is more than 6 ones." G1: "Compare the tens first: 6 and 2."
2. G2+: "Line up the places. Start at the greatest place." / "Hundreds: 5 and 5. The same." (2 or more same places: "Thousands and hundreds: the same.") / "Tens: 3 and 1. 3 tens is more than 1 ten." / "So 531 > 517." (the cards' own lines).
3. Different lengths: G2-G3 "Line up the ones." / "Thousands: 0 and 1. 0 thousands is less than 1 thousand."; G4-G5 where the card counts digits: "Count the digits: 7,489 has 4. 74,890 has 5." / "More digits means a greater whole number."
4. Decimals: "Line up the decimal points." then the places as in rule 2 (ones, tenths, hundredths, thousandths). G4 any-places lesson: "Write 3.41 as 3.410. A 0 at the end keeps the value."
5. Several pairs on one card (Q1): one check line per pair ("56 and 65: 5 tens is less than 6 tens."), then one So line with every sign.
6. Order: group by the greatest place ("Hundreds: 3, 2 and 2."), then each tie ("241 and 216: tens 4 and 1."); "84 has no hundreds, so it is the smallest."; So line "So smallest first: ..." (or with signs when the card has < < boxes).
7. Claims: the check, then "So circle False. 19 < 41." Circle all: one verdict per item, then the So line.
8. Numbers only in the picture (charts, counters, straws, number lines, tables, letters): taken from the key and guide, with a note.

## QC (done for every entry)
- build.py: 2-6 steps, So only last, steps 15 words or fewer, So 17 or fewer, say 2-4 chunks of 7 words or fewer, goal form, banned words and pronouns, every key number and verdict in the So line or answer, every "a < b" chain recomputed (only the quoted false claims and missing-digit forms flag), every sum recomputed.
- cw.py: only the known chained-sum false positive (392 = 300 + 90 + 2). chain.py: the 4 known errors on main only.
- steps_write_test on the 15 lessons: 2023 passed, 0 failed (g4-order-and-compare-any-decimals-with-up-to-3-decimal-places opens 14 of 16: 2 problems have no Steps button yet).
