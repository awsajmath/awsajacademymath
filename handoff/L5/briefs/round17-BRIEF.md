# L5 Write it brief: symmetry, tables-data, bar-chart (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 2f9fb524ab). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## symmetry (G1-G4)
- Fold test as the See it does: "Picture folding the left half onto the right half." / "The halves fit exactly, vertex on vertex." / "So this is a line of symmetry."
- Vertical line goes straight down; horizontal goes straight across.
- Completing a figure: each point is the same distance from the line on the other side.
- Yes / No cards: goal starts "We decide:". Never claim more about a picture than the key or guide says.

## tables-data (G1-G5, tables, two-way tables, tally tables)
- Find the row and column first: "Chocolate is 13 and vanilla is 7."
- How many more: subtract ("13 − 7 = 6"). Totals: add the parts. Most / least: compare.
- Two-way tables: name the row and the column for each number you read.

## bar-chart (G1-G5)
- Find the bar, then the scale: "The scale goes up in 2s."
- Read across from the top of the bar to the scale: "Red is 7."
- Bars between marks: halfway between two marks is half a step ("halfway between 10 and 20 is 15").
- Draw-a-bar cards: "Draw the bar from 0 up to 5." The answer says the bar's height.
- How many more / total / most, as in tables-data.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
