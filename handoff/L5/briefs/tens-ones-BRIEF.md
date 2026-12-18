# L5 Write it brief: tens-ones (tens and ones, 10-99)

The Write it text for "3 tens and 4 ones. What number?", "56 = tens and ones", "Partition 47 into tens and ones", "46 = 30 +", "1 ten = ones", "Write 83 in words", "14 ones. Make an exchange." and the claim, choice, chart, word and teen-number problems of the core tens and ones lessons. Students are ELL and SPED, mostly K-G1, so every line is short, plain and mathematically correct. The words follow L6's See it (cpa_types.js tens-ones template): sticks for tens and dots for ones (or full ten frames), counted in 10s then on in 1s; a tens and ones chart ("The first digit tells the tens. The last digit tells the ones."); a part-whole model for partitions; dashed sticks for a ten exchanged for 10 ones. Make it uses ten rods and cubes or ten frames.

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/tens-ones.md, 205 problems in 119 lessons; kinds compose, pic, decomp, flex, unit, part, n2w, exch; 18 already had entries from earlier passes and were kept, so 187 new) plus the non-quick problems with no entry of the 17 core lessons (k-groups-of-tens-and-ones, k-partition-into-tens-and-ones, k-tens-to-100, k-20-30-40-and-50, k-count-by-making-groups-of-tens, k-understand-11-12-and-13, k-understand-14-15-and-16, k-understand-17-18-and-19, k-understand-20, g1-recognise-tens-and-ones, g1-partition-numbers-to-100, g1-flexibly-partition-numbers-to-100, g1-write-numbers-to-100-in-expanded-form, g1-write-numbers-to-100-in-words, g1-use-a-place-value-chart, g1-count-objects-to-100-by-making-10s, g2-partition-numbers-to-100): 175 (170 untyped, 5 number-bonds "10 + ? = 15"). Four of the core lessons (k-count-by-making-groups-of-tens, g1-partition-numbers-to-100, g1-count-objects-to-100-by-making-10s, g2-partition-numbers-to-100) had every non-quick problem covered already.
- Core problems by lesson:
- g1-flexibly-partition-numbers-to-100 (8): wedo-3, youdo-0, youdo-1, exit-1, youdo-5, youdo-6, youdo-7, youdo-8
- g1-recognise-tens-and-ones (17): ido-0, ido-1, wedo-0, wedo-1, wedo-2, wedo-3, wedo-4, youdo-0, youdo-1, youdo-2, exit-0, youdo-3, youdo-4, youdo-5, youdo-7, youdo-8, exit-1
- g1-use-a-place-value-chart (19): ido-0, ido-1, ido-2, wedo-0, wedo-1, wedo-2, wedo-3, youdo-0, youdo-1, youdo-2, exit-0, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8, youdo-9, exit-1
- g1-write-numbers-to-100-in-expanded-form (17): ido-0, ido-1, wedo-0, wedo-1, wedo-2, wedo-3, youdo-0, youdo-1, youdo-2, exit-0, exit-1, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8
- g1-write-numbers-to-100-in-words (13): ido-0, ido-2, wedo-0, wedo-1, wedo-3, wedo-4, exit-0, youdo-3, youdo-4, youdo-6, youdo-7, youdo-8, exit-1
- k-20-30-40-and-50 (14): ido-0, ido-1, wedo-1, wedo-2, wedo-3, wedo-4, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8, youdo-9, exit-1
- k-groups-of-tens-and-ones (4): ido-0, wedo-0, wedo-2, youdo-6
- k-partition-into-tens-and-ones (6): ido-1, wedo-3, youdo-4, youdo-5, youdo-6, exit-1
- k-tens-to-100 (13): ido-0, ido-1, wedo-0, wedo-1, wedo-2, wedo-3, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8, exit-1
- k-understand-11-12-and-13 (12): ido-0, wedo-0, wedo-2, wedo-3, wedo-4, exit-0, youdo-2, youdo-3, youdo-5, youdo-6, youdo-7, youdo-9
- k-understand-14-15-and-16 (17): ido-0, ido-1, wedo-0, wedo-1, wedo-2, wedo-3, youdo-0, youdo-1, youdo-2, exit-0, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8, youdo-9, exit-1
- k-understand-17-18-and-19 (18): ido-0, ido-1, wedo-0, wedo-1, wedo-2, wedo-3, youdo-0, youdo-1, youdo-2, exit-0, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8, youdo-9, exit-1
- k-understand-20 (17): ido-0, ido-1, wedo-0, wedo-2, wedo-4, youdo-0, youdo-1, youdo-2, exit-0, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8, youdo-9, exit-1
- Text, keys, guides and L6 steps from a fresh dump.js run on the 119 lessons only (narrow slug regex), on the L5 branch after the L6 merge.
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }. 362 new entries in 109 lessons (8 new files, 101 files with added keys, no key clashes).
- Work folder: /tmp/l5w7/to/ (lib.py builders per kind, typed.py the typed problems with their numbers, hand.py and hand2.py the hand-written entries, fix.py the QC fixes, build.py merges and runs the QC).

## Rules
1. Count the tens first, then the ones. "Count the tens in 10s: 10, 20, 30." / "Count on 4 ones from 30." / "So 3 tens is 30. 4 more ones: 34." Ten frames: "The full frame is 10." / "Count on 5 ones from 10." / "So 10 and 5 more is 15." Tens only: "Each ten is 10." / "Count the 7 tens in 10s. Touch each one." / "So 7 tens is 70."
2. Ones said first ("4 ones and 2 tens ="): find the tens, find the ones, "Write the tens digit first, then the ones digit."
3. 10 ones make 1 ten, with "exchange": "10 ones make 1 ten. Exchange them for 1 ten rod." (2 tens and 10 ones = 3 tens = 30); "Ring 10 ones. Exchange them for 1 ten." (14 ones = 1 ten and 4 ones); 2 tens and 15 ones: "15 ones is 1 ten and 5 ones."
4. Number to tens and ones: "Say 56." / "The first digit tells the tens." / "The last digit tells the ones." / "So 56 = 5 tens and 6 ones." Multiples of 10: "Count in 10s to 60" then count the 10s. Draw: "Draw a rod for each ten. Draw a cube for each one." (rods and cubes as the keys say).
5. Partitions: "47 is the whole." / "One part is the tens: the tens digit, then a 0." / "The other part is the ones digit." Flexible partitions both ways where the card does: "46 = 40 + 6." / "30 is 1 ten less than 40." / "Exchange 1 ten for 10 ones." / "Now the ones are 10 and 6." / "So 46 = 40 + 6 = 30 + 16." Two tens less: "Exchange 2 tens for 20 ones." Expanded form: "The tens are worth the tens digit, then a 0."
6. Number words (n2w): "83 is 8 tens and 3 ones." / "Say the tens word for 8 tens." / "Say the ones word for 3." / "Write them with a hyphen between." / "So 83 is eighty-three." Words to numerals: "fifty is 5 tens." / "eight is 8 ones." / "Write the tens digit, then the ones digit." Multiples of 10 have no hyphen (seventy).
7. Several items on one card (Q1): one check and one verdict per item ("50 + 20: 7 tens and 0 ones. No."), then one So line ("So circle 40 + 12, 30 + 22 and 20 + 32."). True / False and Tiny claims: the check, then "So circle False. 2 tens and 13 ones is 33."
8. Teen numbers (K): "Point to the full frame: 1 ten." / "Count the counters in the next frame." / "So 17 is 1 ten and 7 ones."; beads "The 10 red beads are 1 ten."; "10 + ? = 15" "10 is the full frame."
9. Numbers only in the picture (rods and cubes, frames, straws, beads, charts, the two tables in k-20-30-40-and-50 wedo-2 and k-tens-to-100 wedo-3): the steps tell how to count; the numbers are taken from the key and the guide, with a note.

## Answer rules
- goal: "We find: 3 tens and 4 ones = ?" / "We decide: ...". Never the answer.
- The answer comes only in the So line; only the last step starts with "So"; 2 to 6 steps; steps 15 words or fewer, So lines 17 or fewer.
- answer: one sentence with every box value ("There are 4 tens and 3 ones: 43.", "83 in words is eighty-three.").
- say: 2 to 4 chunks, 7 words or fewer, plain: "Count the tens in 10s." / "Then count on the ones." / "3 tens and 4 ones is 34."
- No em dashes; "exchange" never swap, regroup, trade, borrow or carry; no pronouns guessed from names (Yousef, Hamad, Mona, Noor, Rami, Ali, Khalid, Omar, Aisha, Amir, Fatima: names only).

## QC (done for every entry)
- build.py: every number in the card key (card text stripped from the garbled keys) is in the So line or the answer; number words, letters and True / False / Yes / No / both verdicts from the key are in the So line or answer; 2-6 steps, So only on the last; step, So and say lengths; banned words and he / she / his / her; goal form; answer a sentence; the key's last number not in an earlier step. 15 flags left, all allowed: a per-item verdict line on a multi-answer card (Q1) or the problem's own number (73 in "Is 73 a multiple of 10?").
- Every "a + b = c" and "n = a + b = c + d" chain recomputed: 0 wrong (31 raw flags are "56 = 5 tens" reads, not sums).
- check_write.py and cw.py: clean apart from the chained-sum false positive ("46 = 40 + 6 = 30 + 16" read as 40 + 6 = 30); chain.py 0 errors on the drafts (4 known errors on main in the full folder).
- Notes: 153 entries. 142 numbers only in the card's picture (taken from the key and guide; 8 of them also have an empty Exit key), 9 more empty Exit keys (17 empty Exit keys in all), 2 table cards. Card faults kept as notes: g1-write-numbers-to-100-in-words youdo-0, 1, 2 and g1-recognise-tens-and-ones youdo-0, 1, 2 keys start with the card text ("1★Write 70 in words.seventy"); g1-use-a-place-value-chart youdo-1 key and teaching point say "1 ones" and "1 cubes".
- Browser tests could not run here (no Chromium): steps_write_test not run on these lessons.
