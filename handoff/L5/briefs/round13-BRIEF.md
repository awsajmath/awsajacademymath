# L5 Write it brief: mixed-improper, expressions-order-ops, add-within-20 (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit b26a0a310d). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## mixed-improper (G4-G5)
- Bars as the See it draws them: "Each whole is 5 fifths." / "2 wholes are 10 fifths." / "10 fifths and 3 fifths make 13 fifths." / "So 2 3/5 = 13/5."
- Improper to mixed: "13 fifths: 5 fifths make 1 whole. 2 wholes use 10 fifths; 3 fifths are left." / "So 13/5 = 2 3/5."
- Keys lost their slash ("123 = 53" is 1 2/3 = 5/3). qc2 misreads "2 3/5 = 13/5"-style lines only in sums; write "+" sums of fractions in words ("10 fifths and 3 fifths") when qc2 flags them.

## expressions-order-ops (G3-G5)
- Parentheses first: "Work out 7 + 2 first. It is inside the ( ): 9." / "Then 2 × 9 = 18."
- No parentheses: multiply and divide before add and subtract, left to right otherwise.
- One line per operation, in order; the So line gives the value with any unit from the card.

## add-within-20 (K-G1)
- Make 10 first as the See it does: "7 and 3 make 10." / "10 + 6 = 16." / "So 7 + 6 + 3 = 16."
- Doubles, near doubles, count on from the bigger number, when the See it uses them.
- Ten frames: "Fill the first frame: 10. Count on the rest."

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
