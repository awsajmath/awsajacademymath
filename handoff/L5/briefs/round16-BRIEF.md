# L5 Write it brief: multiply-by-2-digit, subtract-within-20, mult-div-decimals (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 4ec34c292a). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## multiply-by-2-digit (G4-G5, long multiplication)
- "Write 23 with 14 under it. Line up the ones."
- First row: multiply by the ones: "23 × 4 = 92." Name exchanges.
- Second row: multiply by the tens: "23 × 10 = 230. Write 0 in the ones first."
- "Add the 2 rows: 92 + 230 = 322." / "So 23 × 14 = 322."
- Area model or partition when the card uses it. Every product recomputed by script.

## subtract-within-20 (K-G1)
- Take away: "Start with 5. Cross out 2. Count what is left: 3."
- Difference: "Line up 9 cubes and 6 cubes. 3 have no match."
- Back to 10 or think addition when the See it uses them: "13 − 3 = 10. 10 − 2 = 8."

## mult-div-decimals (G5)
- Divide by a decimal: "Multiply both by 10: 24 ÷ 3. The number of groups stays the same." / "24 ÷ 3 = 8."
- How many 0.2s in 1: "1 is 10 tenths. 0.2 is 2 tenths. 10 ÷ 2 = 5."
- Multiply: "0.3 × 4 is 3 tenths × 4 = 12 tenths = 1.2."
- qc2 does not check decimals: recompute every decimal calculation with exact decimals. Write tenths in words when qc2 misreads a decimal line.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
