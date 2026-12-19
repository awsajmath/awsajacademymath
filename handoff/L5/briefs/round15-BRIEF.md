# L5 Write it brief: negative-numbers, fraction-times-whole, volume (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit c3b4062a3c). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## negative-numbers (G4-G5, number lines and thermometers)
- Vertical number line as the See it does: "Up the line the numbers get greater." / "−2 is higher than −6." / "So −6 < −2."
- Write negatives with the minus sign "−" (U+2212), as the cards do.
- Counting across 0: count each step: "From −3 up to 4: 3 steps to 0, then 4 more. 7 degrees."
- Temperatures with °C as the card writes them.

## fraction-times-whole (G4-G5)
- Repeated groups: "3 × 2/5 is 3 groups of 2 fifths: 6 fifths." / "5 fifths make 1 whole: 6/5 = 1 1/5."
- Mixed numbers: partition as the See it does: "2 × 3 = 6 wholes. 2/5 × 3 = 6/5 = 1 1/5. 6 + 1 1/5 = 7 1/5." If qc2 misreads a fraction line as a whole-number sum, say it in words ("6 and 1 1/5 make 7 1/5").
- Fraction of an amount when the card uses it: "1/4 of 20: 20 ÷ 4 = 5."
- Keys lost their slash ("715" is 7 1/5).

## volume (G2-G5, cubes, cm³, rectangular prisms)
- Count each cube once; count layers: "1 layer is 6 cubes. 4 layers: 6 × 4 = 24."
- Length × width × height when the card uses it: "5 × 3 = 15 in 1 layer. 15 × 2 = 30 cm³."
- Units: cm³ (or m³) as the card writes them; estimates say "about".

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
