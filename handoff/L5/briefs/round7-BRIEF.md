# L5 Write it brief: add-sub-2-digit-no-exchange, measure-calculation, equivalent-fractions (18 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 43d76c88c1). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## add-sub-2-digit-no-exchange (G1-G2)
- Columns, ones under ones: "Write 35 and 21 in columns, ones under ones."
- Ones first, then tens: "Ones: 5 + 1 = 6." / "Tens: 3 + 2 = 5. That is 50." / "So 35 + 21 = 56."
- Subtract the same way: "Ones: 7 − 2 = 5." / "Tens: 3 − 1 = 2." No exchange is needed in this type, so never mention exchanging.
- Missing number cards: think addition or subtraction as the See it does, then check.

## measure-calculation (G1-G5, lengths, mass, capacity, time, with units)
- Bar model first as the See it does: "The parts are 45 cm and 30 cm. The whole is the total."
- Difference: two bars from the same start; count up or take away.
- Keep the unit on every number in the So line and answer. Convert first when the units differ ("1 m = 100 cm"), as the card does.
- Multiply or divide for equal lengths or shares when the card does.

## equivalent-fractions (G3-G5)
- Fraction bars as the See it does: "Split the top bar into 4 equal parts. Shade 1." / "Split each part into 2: 8 parts." / "Count up to the gold line: 2 eighths."
- "So 1/4 = 2/8." The fraction is the same size; the parts are smaller and there are more of them.
- Multiply or divide top and bottom by the same number when the card does: "1 × 2 = 2 and 4 × 2 = 8."
- Simplest form: divide top and bottom by the biggest common factor.
- Keys often lost their slash ("12 = 48" is 1/2 = 4/8); write fractions with a plain slash.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
