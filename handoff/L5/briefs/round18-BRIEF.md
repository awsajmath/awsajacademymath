# L5 Write it brief: line-graph, times-as-many, make-10-to-add, divide-fractions, roman-numerals, pie-chart, measure-angles (19 Dec, agent team)

The Write it text for the last L6 types whose templates landed in PR 180 (commits c673089737, f620c2ce00). Students are ELL and SPED, K-5, so every line is short, plain and mathematically correct. The words follow each problem's own See it steps (given with the problem) and the card's method. Problem lists: lessons/_kit/handoff/l6/types/<type>.md (make-10-to-add-full.md for make-10-to-add); problems that already had an entry are left out.

## Entry format (all types)
- goal: starts "We find:" (or "We decide:" for yes/no, true/false or which-one). Never gives the answer.
- steps: 2 to 6 strings. Only the last starts with "So". Each step 15 words or fewer; the So line 17 or fewer (every token counts, numbers and symbols included).
- why: one sentence, the reason the method works.
- say: 2 to 4 chunks, each 7 words or fewer.
- answer: the full answer, agreeing with the key.
- note (only when needed): "The numbers are only in the card's picture; they are taken from the key and guide." / "The Exit key is empty in the lesson data; the answer is worked out from the guide."
- US spelling, no em dashes, never "swap, regroup, trade, borrow, carry" (say "exchange"). Every calculation written in a step must be correct. Write subtraction with "−" (U+2212), as the existing entries do. Several items on one card: one check line per item, then one So line (Q1).

## line-graph (G3-G5)
- "Find year 2 at the bottom. Go up to the line. Go across to the scale."
- Between marks: "halfway between 10 and 12 is 11." Name the unit.
- Changes: read both points, then subtract.

## times-as-many (G3-G5)
- Bars: "Rashid: 1 bar of 5. Ebtisam: 6 bars of 5." / "6 × 5 = 30." / "So Ebtisam has 30 bananas."
- "How many times as many": divide ("20 ÷ 5 = 4: 4 times as many").

## make-10-to-add (K-G2)
- "Start at 6. Jump 4 to the next ten: 10." Split the second number to make 10 as the See it does ("8 + 5: 8 + 2 = 10, then 3 more: 13").
- Multi-item cards: one line per sum, then one So line.

## divide-fractions (G5)
- Fraction ÷ whole: "Share the 6 shaded sevenths into 3 equal groups: 2 sevenths each." / "6/7 ÷ 3 = 2/7." If qc2 misreads a fraction line, say it in words.
- Whole ÷ unit fraction: "How many fourths in 3? Each whole has 4 fourths: 3 × 4 = 12."
- Keys may have lost their slash.

## roman-numerals (G3-G5)
- Split into parts: "XI is X and I: 10 + 1 = 11." Smaller before bigger means take away: "IX is 10 − 1 = 9."
- Writing numerals: split the number into tens and ones first ("24 is 20 and 4: XX and IV: XXIV").

## pie-chart (G5)
- "A full turn is 360°." / "360° ÷ 24 = 15° for each child." / "Red: 6 × 15° = 90°." Check the angles add to 360°.
- Fractions of a pie: "Half the circle is 1/2 of 40: 20."

## measure-angles (G4-G5, protractors)
- "Put the middle of the protractor on the vertex. Line up 0 with one arm."
- Use the scale that starts at that 0; count in 10s then 1s or 5s.
- Estimate first: acute (less than 90°) or obtuse (between 90° and 180°), to check the scale.
- Drawing cards: the answer says where the mark goes and the angle size.

## QC
- /tmp/l5c/qc2.py on every part: 0 flagged.
- Every answer agrees with the key (or the guide when the key is empty).
- steps_write_test on the changed lessons: 0 failed.
