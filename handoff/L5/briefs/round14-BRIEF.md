# L5 Write it brief: shape-patterns, fraction-number-line, function-machine-rule (19 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit 8065950731). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## shape-patterns (K-G3, composing shapes, repeating and growing patterns)
- Composing: "Put the 2 triangles side by side, matching sides." / "Trace the outside: 4 sides, 4 vertices." / "So they make a square."
- Use "vertex / vertices" from G2, "corners" in K-G1 only when the card does.
- Repeating patterns: find the part that repeats ("circle, square, square"), then say what comes next.
- Growing patterns: say how much is added each time, then the next term.
- Never claim more about a picture than the key or guide says.

## fraction-number-line (G2-G5)
- "0 to 1 has 4 equal intervals. Each interval is 1 fourth."
- Count on 1 part at a time from 0 or a labeled mark: "1/4, 2/4, 3/4."
- Beyond 1: "4/4 is 1. Then 5/4." Mixed numbers when the card uses them.
- Keys lost their slash ("24 and 34" is 2/4 and 3/4).

## function-machine-rule (G1-G5)
- Input to output: "The machine does + 50. 231 + 50 = 281."
- Output to input: work backward with the opposite: "The opposite of + 50 is − 50. 495 − 50 = 445." / "Check: 445 + 50 = 495."
- Find the rule: compare input and output pairs; check the rule on every pair.
- Two-step machines: one line per step, in order (backward in reverse order).

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
