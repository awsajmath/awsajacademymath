# L5 Write it brief: add-sub-decimals, share-group-divide, equation-balance (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 9da03df3aa). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## add-sub-decimals (G3-G5)
- Number line through 1 (or the next whole) as the See it does: "From 0.8 to 1 is 0.2." / "0.5 is 0.2 and 0.3." / "1 + 0.3 = 1.3."
- Columns: line up the decimal points; tenths under tenths; exchange 10 tenths for 1 one (10 hundredths for 1 tenth).
- Money in QR as the card writes it. Zeros to fill empty places when the card does ("3.5 is 3.50").
- qc2 does not check decimal sums: recompute every decimal calculation by script with exact decimals (Python Decimal or Fraction).

## share-group-divide (K-G3)
- Sharing: "Deal 6 counters onto 2 plates, 1 at a time." / "Each plate has 3." / "So 6 shared into 2 is 3 each."
- Grouping: "Make groups of 4. Count the groups: 3 groups."
- Division sentences when the card uses them: "12 ÷ 3 = 4." Remainders: "2 are left over."

## equation-balance (G1-G5)
- "Both sides must be the same. The scale is level."
- Compensation as the See it does: "25 is 5 more than 20, so the missing number is 5 less than 9: 4." Then check: "20 + 9 = 29. 25 + 4 = 29."
- Subtraction: the same change to both numbers keeps the difference.
- Missing number by working out one side first, when the See it does: "8 + 5 = 13. 13 = 10 + ?: 3."
- True / false: work out both sides, then decide ("We decide:").

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
