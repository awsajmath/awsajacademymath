# L5 Write it brief: place-value-large, doubles-halves, teen-numbers (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 5c7836a9f2). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out (59 of the 64 place-value-large problems already had one).

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## place-value-large (G4-G5)
- Place value chart in groups of 3 places: "Forty thousand: 40 in the thousands group." / "Seventy-five: 075 in the ones group. Write 0 in the empty hundreds."
- "So the number is 40,075." Commas between the groups.

## doubles-halves (K-G3)
- Double: "Double 4 is 4 + 4. Count 4 dots, then 4 more: 8."
- Half: share into 2 equal groups as the See it does: "Half of 10: share 10 into 2 equal groups. 5 in each."
- Bigger numbers: partition into tens and ones, double or halve each, then add ("Double 36: double 30 is 60, double 6 is 12. 60 + 12 = 72").
- Near doubles when the card uses them: "6 + 7 is double 6 and 1 more."

## teen-numbers (K-G1)
- Ten frames: "The full frame is 1 ten: 10. Count on the dots: 11, 12, 13, 14, 15." / "So 10 + 5 = 15."
- "15 is 1 ten and 5 ones."
- Charts: ones first, then the tens, as the See it does.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
