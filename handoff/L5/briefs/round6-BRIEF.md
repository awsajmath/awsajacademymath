# L5 Write it brief: identify-angles, compare-small, equal-groups (18 Dec, agent team)

The Write it text for three L6 types whose templates landed in PR 180 (commit c8a3481ce1). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md; problems that already had an entry are left out. Each type was split into parts of about 40 problems, one drafting agent per part, then reviewed and merged.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## identify-angles (G2-G5, right, acute, obtuse, straight, reflex; turns and compass points)
- Compare with a right angle (the corner of a paper square): "Smaller than a right angle: acute." / "Bigger than a right angle, smaller than a straight line: obtuse."
- Turns: a quarter turn is 1 right angle (90°), a half turn 2 (180°), a three-quarter turn 3 (270°), a full turn 4 (360°).
- Compass: N, E, S, W round the circle clockwise. "Each quarter turn moves 1 letter." One line per turn.
- Clockwise is the way clock hands go; counterclockwise (US spelling, not anticlockwise) is the other way.

## compare-small (K-G1, numbers to 20, more, fewer, greater, less, <, >, =)
- Match one to one, as the See it does: "Match each dot with a partner. 3 of the 7 dots have no partner."
- "7 is more than 4." Then the sign: "The open side faces the bigger number: 7 > 4."
- Number line or counting: "4 comes before 7 when we count, so 4 is less."
- Equal: "Every dot has a partner. They are equal: 5 = 5."
- How many more: count the dots with no partner.

## equal-groups (K-G3, equal groups, repeated addition, arrays, sharing)
- Name the groups first: "There are 3 equal groups. Each group has 6."
- Repeated addition: "6 + 6 + 6 = 18." One addend per group. Count in that number: "6, 12, 18."
- Multiplication when the card uses it: "3 groups of 6: 3 × 6 = 18."
- Arrays: rows are the groups. Sharing: "Share 12 into 3 equal groups: 4 in each."
- Not equal groups: say which group has a different number.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
