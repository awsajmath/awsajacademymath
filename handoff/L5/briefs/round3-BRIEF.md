# L5 Write it brief: money-calculation, coordinates, add-sub-fractions (18 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 852278fe84). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Several items on one card: one check line per item, then one So line (Q1).

## money-calculation (G1-G5, riyals and dirhams, QAR)
- 1 riyal = 100 dirhams. Write amounts as the card does ("QR 3.50", "350 dh", "3 riyals 50 dirhams").
- Totals: add riyals, then dirhams; 100 dh is exchanged for 1 riyal ("120 dh is 1 riyal 20 dirhams").
- Change: count up from the price to the money given (a number line with jumps: "Jump 50 dh to QR 4. Jump QR 1 to QR 5."), then add the jumps; or subtract when the card does.
- Bar models: "The parts are 45 dh and 30 dh. The whole is the total."
- Charts: "Write the amounts in a chart: riyals and dirhams."

## coordinates (G4-G5, first quadrant, translation, reflection)
- Read a point: "Start at 0. Go along the x-axis to 4, then up to 3." / "So A is (4, 3): along first, then up."
- Plot: along first, then up ("Do not go up first.").
- Translate: "Each vertex moves 3 right and 2 up." / "A (1, 2) → (4, 4)." one line per vertex (pair them to stay within 15 words), then "So the new vertices are ...".
- Describe a move: "From A to A': 5 squares right, 2 squares down." Right or left first, then up or down.
- Reflect: "Each vertex is the same distance from the mirror line on the other side. A vertex on the line stays where it is."

## add-sub-fractions (G3-G5)
- Same denominator: "The parts are the same size: add the numerators. 2/7 + 3/7 = 5/7. The denominator stays 7."
- Different denominators: "The parts are not the same size." / "Fourths and eighths: split each fourth into 2. 3/4 = 6/8." / "6/8 + 1/8 = 7/8." Use the common denominator the card's See it names.
- Subtract by crossing out parts: "Cross out 2 of the 5 fifths: 3 fifths are left."
- Simplify or write as a mixed number only when the key does ("9/8 = 1 1/8").
- Fractions written a/b with a plain slash; mixed numbers "1 1/8".

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
