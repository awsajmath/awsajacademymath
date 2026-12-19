# L5 Write it brief: add-sub-mixed, ratio-proportion, column-add (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commits 0e6e8fcbe3, 88d06ac6fd). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## add-sub-mixed (G4-G5, mixed numbers)
- Wholes and parts as the See it draws them: "3 3/4 is 3 wholes and 3 fourths."
- Take away or add the wholes, then the parts: "Cross out 2 wholes: 1 whole is left." / "So 3 3/4 − 2 = 1 3/4."
- Parts more than a whole: "5/4 is 1 whole and 1/4." Exchange 1 whole for 4 fourths when there are not enough parts to take away.
- Keys lost their slash ("134" is 1 3/4, "1610" is 1 6/10); write mixed numbers as "1 3/4".

## ratio-proportion (G5)
- "For every 4 red, there are 5 yellow." Ratio order follows the words: red : yellow is 4 : 5.
- Ratio tables as the See it does: "÷ 3 to get 1 juice: QR 2.40 ÷ 3 = QR 0.80." / "× 5: QR 0.80 × 5 = QR 4.00." Do the same to both rows.
- Scaling: "2 groups of 4 red and 5 yellow: 8 red, 10 yellow."
- Money as the card writes it (QR 2.40). Every division and multiplication must be exact.

## column-add (G2-G5, column addition with exchanges)
- Place value chart, ones under ones. "Ones: 5 + 6 = 11. Exchange 10 ones for 1 ten: 1 one is left."
- "Tens: 3 + 2 + the exchanged 1 = 6." / "So 35 + 26 = 61."
- Two exchanges: one line per column, each naming its exchange.
- Bigger numbers: one line per column, pairing simple columns to fit 6 steps.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
