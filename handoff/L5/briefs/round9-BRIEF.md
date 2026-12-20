# L5 Write it brief: subtract-2-digit-exchange, position-direction, compare-fractions (18 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 28693fbd35). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## subtract-2-digit-exchange (G1-G3)
- Columns, ones under ones (or a place value chart / number line when the See it uses one).
- "Ones: 2 is less than 7. Exchange 1 ten for 10 ones: 12 − 7 = 5." / "Tens: 5 is now 4. 4 − 1 = 3." / "So 62 − 17 = 45."
- Always "exchange", never borrow or regroup.

## position-direction (K-G2, grids, left, right, up, down, forward, backward, turns)
- "Put your finger on the counter." Move 1 square at a time; do not count the square you start on. Say "move", not "hop" (qc2 bans "hop").
- One line per move: "Move 2 squares left: 1, 2." / "Then 1 square up."
- Directions with their words: left, right, up, down, forward, backward (US spelling, no "s"), clockwise, counterclockwise; quarter, half, three-quarter and full turns.
- Position words as the card uses them: above, below, next to, between, in front of, behind.
- Draw-a-dot cards: the answer says where the dot goes, as the key does.

## compare-fractions (G2-G5)
- Fraction bars as the See it does: "Draw 2 bars the same length, in 4 and 6 equal parts."
- Same numerator: "The more parts in a whole, the smaller each part. 1/4 > 1/6."
- Same denominator: "The parts are the same size. Compare the shaded parts: 3/8 < 5/8."
- Different both: make the denominators the same as the See it does (or compare with 1/2), then compare numerators.
- The sign: the open side faces the bigger fraction. Keys often lost their slash ("14 > 16" is 1/4 > 1/6); write fractions with a plain slash, or in words when the card does ("2 ninths").

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
