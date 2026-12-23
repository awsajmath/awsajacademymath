# L5 Write it brief: measure-length, shapes-3d, pictogram-tally (18 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 5ac0b5c550). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## measure-length (K-G3, rulers, nonstandard units, cm, m, inches)
- Line up one end with 0. "The line starts at 0."
- Count units or read the mark at the other end: "The other end is at 7. So the line is 7 cm long."
- Not starting at 0: subtract the start from the end ("From 2 to 9: 9 − 2 = 7 cm").
- Nearest unit: name the two marks either side and the halfway mark, then say which is nearer.
- Nonstandard units: count the cubes or paper clips end to end, no gaps.
- Compare lengths: measure both, then subtract or say longer or shorter.

## shapes-3d (K-G5)
- Use the words the card uses: face, edge, vertex (vertices), flat, curved. A face is a flat surface; an edge is where 2 faces meet; a vertex is where edges meet.
- Count in parts as the See it does (top, bottom, sides; front, back, joining edges), then add: "4 + 4 + 4 = 12."
- Name shapes by their faces: "6 square faces: a cube."
- Never claim more about a picture than the key or guide says.

## pictogram-tally (K-G5, pictograms, tally charts, bar charts, tables)
- Find the row or column first, then the key: "Each picture is 2 children." / "Each shaded block is 1."
- Count tallies in 5s, then the ones: "5, 10, 11, 12."
- Half pictures: "Half a picture is 1."
- How many more or fewer: read both values, then subtract ("Yellow is 11 and red is 5. 11 − 5 = 6.").
- Totals: add the values. Most or least: compare the values.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
