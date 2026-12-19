# L5 Write it brief: read-scales, bar-model-word-problem, missing-angles (18 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 0d11616f05). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## read-scales (G2-G5, length, mass, capacity, thermometers)
- Find the step size first: two labeled marks and the small steps between them. "From 100 to 200 there are 4 small steps." / "100 ÷ 4 = 25, so each step is 25 mL."
- Pointer on a labeled mark: "The pointer is right on a labeled mark. Read the label."
- Pointer between marks: count steps up from the labeled mark below it. "200, 225, 250: 2 steps past 200."
- So line names the amount with its unit: "So the jug holds 250 mL."
- Differences between two readings: read both, then subtract.

## bar-model-word-problem (G1-G5)
- Name the bar: "Draw a bar model. The parts are 35 and 48. The whole is the ? box."
- Unknown whole: add the parts. Unknown part: take the known part from the whole. Comparison bars: the difference is the extra piece of the longer bar.
- Equal parts (multiply/divide bars): "There are 4 equal parts of 12. 4 × 12 = 48."
- Two-step problems: one line per step, each calculation correct.
- So line answers the question in words with its unit: "So Sara has 83 stickers."

## missing-angles (G4-G5)
- Facts: angles on a straight line make 180°, around a point 360°, a right angle 90°, angles in a triangle 180°, in a quadrilateral 360°.
- "Add the angles you know: 35° + 90° = 125°." / "Take that from 180°: 180° − 125° = 55°."
- Vertically opposite angles are equal when the card uses them.
- So line: "So a = 55°."

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
