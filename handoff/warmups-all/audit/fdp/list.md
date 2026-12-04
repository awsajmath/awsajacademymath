# Drawing audit: Fractions, Decimals and Percentages

30 random papers (seed 1). Contact sheet: contact.png.

Key: F = a problem in the fdp drawings or wording (fixed in fdp.py, fdp_draw.py); R = a render layout problem
(render.py, the coordinator's): a fraction answer (2 stacked 11 mm boxes, about 27 mm) in a 3-column homework card
leaves little or no height for the picture.

## First pass: 12 problems on 9 papers
- F (6): squares tiny on Support homework (01, 07, 25: a 3-line prompt); Core sum pictures tiny with a repeated "?"
  box (02, 12); "Find 2/4 of 8" (25).
- R (6, render): fraction-answer cards in the homework 3-column rows squeeze the picture: 01 card 7, 04 card 9,
  07 card 7, 09 card 9, 13 card 9, 21 card 9 (the same on every homework "Today" card of a fraction lesson).
- Fixed before this audit (seen in the first renders): squares drawn inside a fixed 460 x 230 box (now tight to the
  rectangle); groups of objects in a fixed box (now tight, laid out near 1.6 to 1); number line labels raised to
  font 32 to 34.
- Review cards of this bank on 10 other G2 papers (rendered apart: partition-numbers-to-1000, make-3d-shapes,
  subtract-money, compare-mass, compare-and-order fractions ...): halves and quarters shapes are 3 same-size bars,
  groups of bananas and dates count right, quarters count-on cards read clearly. No problem found.
- Seen but not fdp items: 06 card 10, a lesson Check "Circle the shape with 1 half shaded." prints no shapes.

## Fixes
- Prompts: "How many squares?"; Core add, subtract and partition the whole print the sum as the prompt
  ("3/9 + 4/9 =", "1 − 2/8 =", "3/7 + ? = 1") with no picture; Support keeps the colored bar under the sum.
- Non-unit fractions of an amount and the word problems use numerators with no common factor (3/4, 2/3, 5/8 ...).
- Every pictured item has min_h_mm (labels at least 3.5 mm: a number line about 19 mm, two lines about 29 mm, bars
  and groups 16 mm) for the one-page fit.

## Re-run (same seed 1): 0 F problems; 6 R problems remain (01, 04, 07, 09, 13, 21: the fraction-answer card layout in
render.py, reported to the coordinator).

| # | Grade | Lesson | Paper | Level | Problems (by eye) |
|---|---|---|---|---|---|
| 1 | G2 | g2-understand-the-denominators-of-unit-fractions | homework | Support | R card 7 (What fraction is shaded?): bar squeezed to 0 mm by the 2 stacked fraction boxes in the 3-column homework card. F card 8: squares tiny (3-line prompt). Re-run: card 8 fixed (prompt "How many squares?"); card 7 still R. |
| 2 | G2 | g2-subtract-fractions | homework | Core | F card 9 (1 − 2/8): the stacked-fraction sum picture printed tiny and its dashed "?" box repeated the answer boxes. Re-run: fixed: the sum is the prompt (1 − 2/8 =), no picture. |
| 3 | G2 | g2-unit-fractions-of-a-set-of-objects | homework | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 4 | G2 | g2-understand-the-whole | homework | Core | R card 9: pie about 6 mm high (3-line prompt + fraction boxes). Re-run: still R. |
| 5 | G2 | g2-understand-the-whole | warmup | Support | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 6 | G2 | g2-understand-the-denominators-of-unit-fractions | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 7 | G2 | g2-fractions-and-scales | homework | Support | R card 7: jug squeezed to 0 mm (fraction boxes). F card 8: squares tiny. Re-run: card 8 fixed; card 7 still R. |
| 8 | G2 | g2-count-in-fractions-on-a-number-line | warmup | Support | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 9 | G2 | g2-equivalent-fractions-on-a-number-line | homework | Core | R card 9: two number lines about 8 mm high, labels unreadable (fraction boxes). Re-run: still R. |
| 10 | G2 | g2-understand-the-whole | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 11 | G2 | g2-fractions-on-a-number-line | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 12 | G2 | g2-add-fractions | homework | Core | F card 9 (6/9 + 1/9): sum picture tiny, "?" box repeated the answer boxes. Re-run: fixed (prompt 6/9 + 1/9 =). |
| 13 | G2 | g2-count-in-fractions-on-a-number-line | homework | Core | R card 9: count-on number line labels about 2 mm (fraction boxes). Re-run: still R. |
| 14 | G2 | g2-equivalent-fractions-as-bar-models | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 15 | G2 | g2-subtract-fractions | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 16 | G2 | g2-add-fractions | warmup | Support | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 17 | G2 | g2-equivalent-fractions-on-a-number-line | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 18 | G2 | g2-reasoning-with-fractions-of-an-amount | homework | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 19 | G2 | g2-understand-the-numerators-of-non-unit-fractions | warmup | Support | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 20 | G2 | g2-understand-the-whole | warmup | Support | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 21 | G2 | g2-equivalent-fractions-as-bar-models | homework | Core | R card 9: two bars about 8 mm high, labels unreadable (fraction boxes). Re-run: still R. |
| 22 | G2 | g2-add-fractions | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 23 | G2 | g2-partition-a-rectangle-into-rows-and-columns-of-squares | warmup | Support | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 24 | G2 | g2-count-in-fractions-on-a-number-line | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 25 | G2 | g2-non-unit-fractions-of-a-set-of-objects | homework | Support | F card 7: "Find 2/4 of 8" (a fraction the lessons never use, not in simplest form). F card 8: squares tiny. Re-run: fixed: non-unit numerators have no common factor (3/4 of 8); squares prompt on 2 lines. |
| 26 | G2 | g2-fractions-on-a-number-line | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 27 | G2 | g2-partition-the-whole | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 28 | G2 | g2-subtract-fractions | warmup | Support | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 29 | G2 | g2-unit-fractions-of-a-set-of-objects | homework | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
| 30 | G2 | g2-add-fractions | warmup | Core | none for the fdp cards (squares, fractions of a set, number lines fill their cards) |
