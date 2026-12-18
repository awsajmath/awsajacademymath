# L5 Write it brief: fraction-decimal-percent (tenths, hundredths, decimals and percents)

The Write it text for "Write 34 hundredths as a decimal", "0.7 = tenths", "3/5 = /100 = = %", "0.3 + = 1", "What fraction is shaded?", "Shade 74% of the hundred square", "Tiny says 1/4 = 0.4" and the claim, choice, compare, order, number line and story problems of the core lessons. Students are ELL and SPED in G3-G5, so every line is short, plain and mathematically correct. The words follow L6's See it (cpa_types.js fraction-decimal-percent template): a hundred square (1 column = 1 tenth = 10 hundredths = 10%; 1 small square = 1 hundredth = 1%), a bar of 10 parts, ten frames and 100 beads; count full columns in 10s, then small squares in 1s.

## Input and output
- Problem list: the L6 template's problems (lessons/_kit/handoff/l6/types/fraction-decimal-percent.md, 244 in 46 lessons, G3-G5; kinds convert, read, whole, check, shade; none had an entry) plus the non-quick problems with no entry of the 19 core lessons the template names (tenths and hundredths as fractions and decimals, halves and quarters as decimals, make a whole with tenths and hundredths, complements to 1, the three equivalent fractions and decimals lessons, understand percentages G4 and G5, percentages as fractions and as decimals, fractions to percentages, the two equivalent fractions, decimals and percentages lessons, decimal and fraction equivalents): 128 (127 untyped, 1 typed times-table-array, g5-understand-percentages youdo-5). The md says 20 core lessons; its list names 19 (g5-order-fractions-decimals-and-percentages has only Warm-ups typed and is compare and order).
- Core problems by lesson:
- g3-halves-and-quarters-as-decimals (5): ido-1, wedo-0, youdo-6, youdo-4, youdo-7
- g3-hundredths-as-decimals (6): wedo-0, wedo-2, wedo-3, youdo-3, exit-1, youdo-4
- g3-hundredths-as-fractions (7): ido-1, wedo-1, wedo-2, youdo-6, youdo-4, youdo-5, youdo-7
- g3-make-a-whole-with-hundredths (3): wedo-3, youdo-6, youdo-5
- g3-make-a-whole-with-tenths (6): ido-0, wedo-1, wedo-2, youdo-6, youdo-5, exit-1
- g3-tenths-as-decimals (9): ido-2, wedo-3, youdo-1, youdo-6, youdo-2, youdo-4, youdo-5, youdo-7, exit-1
- g3-tenths-as-fractions (10): ido-0, ido-2, wedo-0, wedo-3, youdo-3, youdo-6, youdo-4, youdo-5, youdo-7, exit-1
- g4-complements-to-1 (8): ido-2, wedo-3, youdo-3, youdo-6, exit-1, youdo-4, youdo-5, youdo-7
- g4-equivalent-fractions-and-decimals (6): wedo-1, wedo-2, wedo-3, youdo-1, youdo-6, exit-1
- g4-equivalent-fractions-and-decimals-hundredths (6): ido-2, wedo-1, wedo-2, youdo-4, youdo-7, exit-1
- g4-equivalent-fractions-and-decimals-tenths (8): ido-1, wedo-1, youdo-2, youdo-5, exit-1, youdo-3, youdo-4, youdo-6
- g4-equivalent-fractions-decimals-and-percentages (6): wedo-1, youdo-6, youdo-2, youdo-4, youdo-7, exit-1
- g4-percentages-as-decimals (7): wedo-1, wedo-3, youdo-3, youdo-6, exit-1, youdo-4, youdo-5
- g4-percentages-as-fractions (6): ido-0, wedo-3, youdo-3, youdo-6, youdo-5, youdo-7
- g4-understand-percentages (6): wedo-2, wedo-3, youdo-6, youdo-4, youdo-5, youdo-7
- g5-decimal-and-fraction-equivalents (7): wedo-1, wedo-2, youdo-6, exit-1, youdo-4, youdo-5, youdo-7
- g5-equivalent-fractions-decimals-and-percentages (6): wedo-2, wedo-3, youdo-3, youdo-6, exit-1, youdo-7
- g5-fractions-to-percentages (5): wedo-2, youdo-6, youdo-1, youdo-7, exit-1
- g5-understand-percentages (11): ido-0, ido-1, wedo-1, wedo-2, wedo-3, youdo-6, exit-1, youdo-2, youdo-4, youdo-5, youdo-7
- Text, keys, guides and L6 steps from a fresh dump.js run on the 46 lessons only (narrow slug regex), on the L5 branch after the L6 merge (L6 441d3c9985).
- Output per lesson: lessons/steps-write/<slug>.json, { "<q>": { goal, steps, why, say, answer, note? } }. 372 new entries in 46 lessons (20 new files, 26 files with added keys, no key clashes).
- Work folder: /tmp/l5w8/fdp/ (lib.py builders: tenths and hundredths to decimals, decimals to tenths or hundredths, fraction to /100 then decimal or percent, percent to decimal, decimal to percent, missing part to 1; a.py to d.py every entry; build.py merges and runs the QC).

## Rules
1. Name the unit first: "34 hundredths is 3 tenths and 4 hundredths.", "0.7 is 7 tenths.", "3/5 is 3 fifths.", "Percent means out of 100." Then the conversion, then the So line.
2. Tenths and hundredths to decimals by the place value chart, as earlier briefs do: "Place value chart: 0 ones, 3 tenths, 4 hundredths." / "So 34 hundredths = 0.34."; no tenths: "Write 0 in the ones place and 0 in the tenths place."; tenths only: "Tenths go in the first place after the decimal point." / "There are no ones, so write 0 in the ones place."
3. 3/10 = 0.3 = 30% by the hundred square or the bar of 10 or 100 parts: "1 tenth is 10 hundredths: 10%.", "3 tenths is 3 groups of 10%." / "So 3 tenths = 30 hundredths = 30%." Reading pictures: "Count the full columns in 10s, then the squares in 1s." / "Columns are tenths. Squares are hundredths."
4. Other denominators (2, 4, 5, 20, 25, 50): make the denominator 100 (10 where the card asks /10; 1,000 for eighths and /500 where the card says so): "Make the denominator 100: 5 × 20 = 100." / "Multiply the top by 20 too." / "So 3/5 = 60/100 = 0.6." The product appears only in the So line.
5. Percents follow the cards (DECIDED 17-18 Dec): tenths are 10% each ("Each part is 10%."), halves 50%, fourths 25% and 75% ("4 equal parts make 100%."), fifths 20% ("Each part is 100% ÷ 5 = 20%.").
6. Missing part to 1 whole by counting on: tenths "0.7 is 7 tenths." / "1 whole is 10 tenths." / "Count on from 7 tenths to 10 tenths." / "So 0.7 + 0.3 = 1."; hundredths "Count on from 85 to the next 10, then in 10s to 100."; thousandths count on to 1,000; money "QR 1 is 100 dirhams."; "0.6 + 0.94" claims: "0.6 is 6 tenths: 60 hundredths." / "60 + 94 is more than 100".
7. Several items on one card (Q1): one check and one verdict per item ("0.04 + 0.6: 4 + 60 = 64 hundredths. No."), then one So line ("So circle 0.4 + 0.6 and 0.37 + 0.63."). True / False and Tiny claims: the check, then "So circle No. 1/4 = 25/100 = 0.25, not 0.4."
8. Compare and order in one form first (percents or hundredths): "Make both percents. 0.34 = 34%. 34% < 87%."; stories in percents: "2/5 = 40/100 = 40%." / "Walk and bus: 40% + 50% = 90%." / "So 100% − 90% = 10% come by car."
9. Numbers only in the picture (hundred squares, bars, ten frames, beads, counters, number lines, tables, picture choices): the steps tell how to count; the numbers come from the guide and key, with a note.

## Answer rules
- goal: "We find: 34 hundredths as a decimal." / "We decide: ...". Never the answer.
- The answer comes only in the So line; only the last step starts with "So"; 2 to 6 steps; every step, the So line too, 15 words or fewer; answer one sentence.
- say: 2 to 4 chunks, 7 words or fewer, plain: "Percent means out of 100." / "3 tenths is 30%."
- No em dashes; "exchange" never swap, regroup, trade, borrow or carry; no "lots of"; no pronouns guessed from names (Omar, Saad, Reem, Dana, Jassim, Eman, Sara, Ali, Joud, Khadija, Mo, Rashid, Amna, Amir, Hamad, Juan, Bea, Cal, Majid: names only).

## QC (done for every entry)
- build.py: 2-6 steps, So only on the last, every step 15 words or fewer, say counts and lengths, goal form, answer a sentence, banned words and he / she / his / her / him; every decimal and percent in the card key is in the So line or answer; key letters and Yes / No / True / False / Agree / Disagree / names in the So line or answer; the key's last decimal or percent not in an earlier step (the flags left are Q1 per-item verdict lines and explanation numbers in keys, read by hand).
- Every conversion recomputed with exact fractions: each "a = b = c" chain of fractions, mixed numbers, decimals, percents and "n tenths / hundredths" (0 wrong; the only flags are "2.3 = 2 3/10", read as 2.3 = 2, a parser false positive), every "a + b = c", "a − b = c", "a × b = c", "a ÷ b = c" and three-term sum (0 wrong; the flags are "3 + 7 = 10 tenths" counts), and every "x is n tenths / hundredths" (0 wrong).
- check_write.py and cw.py: clean apart from the comma-number false positives (1,000) and the chained-sum false positive (2 + 5 + 3 = 10); chain.py 0 errors on the drafts (4 known errors on main in the full folder).
- Notes: 130 entries. 85 numbers only in the card's picture (taken from the guide and key), 29 empty Exit keys (answer from the guide; 2 of them also picture only), 12 choice lists that run together in the card text, 3 answers vary, 1 card with only "Complete." (g3-tenths-as-decimals youdo-1), 1 key in words (g3-halves-and-quarters-as-decimals warm-1 key "36 hundredths" where the card asks for a fraction).
- Card faults kept as notes and in STATUS: the 12 run-together choice lists; many keys lost their slash ("75100" for 75/100, "34 = 0.75" for 3/4 = 0.75; the drafts write the fractions correctly); g4-equivalent-fractions-decimals-and-percentages youdo-7 key "0.4 is 4 tenths, which is 25." (the 2/5 lost its slash); g4-equivalent-fractions-and-decimals ido-2 guide says "3 lots of 1 fifth" (the drafts say "3 groups of").
- Browser tests could not run here (no Chromium): steps_write_test not run on these lessons.
