# L5 Write it brief: column-subtract, add-2-digit-exchange, multiply-by-1-digit (18 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 13f9419d0f). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## column-subtract (G2-G5, column subtraction with exchanges)
- "Write 805 over 368, ones under ones." Start with the ones.
- When the top digit is less: "5 is less than 8. Exchange 1 ten for 10 ones: 15 − 8 = 7." The tens digit goes down by 1.
- Zeros: "There are no tens, so exchange 1 hundred for 10 tens, then 1 ten for 10 ones." Write the new digits ("7 hundreds, 9 tens, 15 ones").
- One line per column, then the So line with the whole answer. Check by adding when the card does.
- Always "exchange", never borrow or regroup.

## add-2-digit-exchange (G1-G3, column addition with an exchange)
- Place value chart, ones under ones. "Ones: 5 + 6 = 11. Exchange 10 ones for 1 ten: 1 one is left."
- "Tens: 3 + 2 + the exchanged 1 = 6." / "So 35 + 26 = 61."
- Two exchanges: one line per column, each naming its exchange.

## multiply-by-1-digit (G3-G5)
- Partition and grid as the See it does: "Partition 23: 20 + 3." / "20 × 2 = 40. 3 × 2 = 6." / "40 + 6 = 46."
- Column method when the card uses it: ones first, exchange 10 ones for 1 ten, add the exchanged tens.
- Bigger numbers: one line per part (thousands, hundreds, tens, ones), pairing parts to stay within 6 steps.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
