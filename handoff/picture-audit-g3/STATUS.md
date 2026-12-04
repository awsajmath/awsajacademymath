# Picture audit G3: status

Branch `picture-audit-g3`. Report: `handoff/picture-audit/G3.md`. Report only: no lesson, slide, sheet or assessment file was changed.

## Done
- Assessments and keys: done (earlier pass).
- Lessons: 60 of 144 checked by eye (slides with answers shown, sheet.html and extra.html pages). G3 has no No-writing cards.

## Left
- 84 lessons. g3-efficient-subtraction, g3-equivalent-fraction-families, g3-equivalent-fractions-on-a-number-line, g3-equivalent-lengths-kilometres-and-metres, g3-estimate-answers, g3-estimate-on-a-number-line-to-10000, g3-estimate-with-money-us-dollars-cents, g3-factor-pairs, g3-find-1-10-100-1000-more-or-less, g3-find-missing-lengths-in-rectilinear-shapes, g3-find-the-rule-in-an-input-output-table, g3-flexible-partitioning-of-numbers-to-10000, g3-flexibly-partition-decimals, g3-fractions-on-a-number-line, g3-halves-and-quarters-as-decimals, g3-hours-minutes-and-seconds, g3-hundredths-as-decimals, g3-hundredths-as-fractions, g3-hundredths-on-a-place-value-chart, g3-identify-angles, g3-informal-written-methods-for-multiplication, g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l, g3-measure-in-kilometres-and-metres, g3-measure-to-the-half-and-quarter-inch, g3-multiples-of-3, g3-multiply-a-2-digit-number-by-a-1-digit-number, g3-multiply-a-3-digit-number-by-a-1-digit-number, g3-multiply-and-divide-by-6, g3-multiply-and-divide-by-7, g3-multiply-and-divide-by-9, g3-multiply-by-1-and-0, g3-multiply-by-10, g3-multiply-by-100, g3-multiply-three-numbers, g3-number-line-to-1000, g3-number-line-to-10000, g3-number-lines-with-mixed-numbers, g3-order-decimals, g3-order-numbers-to-10000, g3-partition-a-mixed-number, g3-partition-decimals, g3-partition-numbers-to-1000, g3-partition-numbers-to-10000, g3-partition-shapes-into-equal-areas, g3-patterns-on-the-multiplication-table, g3-perimeter-of-a-rectangle, g3-perimeter-of-polygons, g3-perimeter-of-rectilinear-shapes, g3-perimeter-of-regular-polygons, g3-perimeter-on-a-grid, g3-plot-coordinates, g3-polygons, g3-pounds-tens-ones-and-pence-us-dollars-cents, g3-properties-of-multiplication-commutative-identity-and-distributive, g3-round-to-the-nearest-10, g3-round-to-the-nearest-10-100-or-1000, g3-round-to-the-nearest-100, g3-round-to-the-nearest-1000, g3-round-to-the-nearest-whole-number, g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models, g3-solve-problems-with-money-us-dollars-cents, g3-subtract-from-mixed-numbers, g3-subtract-from-whole-amounts, g3-subtract-two-4-digit-numbers-more-than-one-exchange, g3-subtract-two-4-digit-numbers-no-exchange, g3-subtract-two-4-digit-numbers-one-exchange, g3-subtract-two-fractions, g3-tenths-as-decimals, g3-tenths-as-fractions, g3-tenths-on-a-number-line, g3-tenths-on-a-place-value-chart, g3-the-3-6-and-9-times-tables, g3-thousands, g3-translate-on-a-grid, g3-triangles, g3-two-step-word-problems-with-the-four-operations, g3-understand-angles-as-turns, g3-understand-improper-fractions, g3-understand-the-numerators-of-non-unit-fractions, g3-understand-the-whole, g3-use-factor-pairs, g3-what-is-area, g3-write-money-using-decimals, g3-years-months-weeks-and-days.

## Counts (whole grade, assessments plus lessons)
- Total findings (rows): 274. By severity: wrong 3, misleading 119, cosmetic 152.

| Fault type | Rows | Wrong | Misleading | Cosmetic |
|---|---|---|---|---|
| wrong count or answer | 10 | 3 | 6 | 1 |
| cut off or overlapping | 101 | 0 | 54 | 47 |
| picture unfinished | 26 | 0 | 7 | 19 |
| details do not match (words, labels, scale) | 12 | 0 | 5 | 7 |
| answer box missing or not matching | 24 | 0 | 15 | 9 |
| choices unclear or stacked | 41 | 0 | 14 | 27 |
| too small | 28 | 0 | 14 | 14 |
| layout (wrap, order, glitch) | 30 | 0 | 3 | 27 |
| other | 2 | 0 | 1 | 1 |

## Screenshots and examples
- Capture PNGs were kept outside the repo (scratchpad), not committed.
- Example crops: `handoff/picture-audit/examples/g3/` (list in its README.md).
- 11 crops (10 lesson faults, 1 assessment fault): wrong count (01), symbols printed as code (02), words vs picture (03), cut off by the answer pill (04, 05, 07), run-together choices (06), too small (08, 09), answer box missing (10), unclear count on an assessment (11).
- Note: the assessment cut-out `lessons/tests/g3-shape/paper/G3_G_1-essential-post-1.png` now shows 3 answer boxes (row 29 says 2), so it may already have been re-rendered; check the key before fixing.

## Questions for Tim
- The two lesson folders "add-two-4-digit-numbers-one-exchange" and "...-more-than-one-exchange" teach 3-digit addition (page titles say "Add two 3-digit numbers"). Recommendation: keep the content (it matches the WRM step) and fix the folder or menu name only if the menu shows it.
- The money lessons named "US: dollars & cents" use only QR and dh. Recommendation: keep QR and dh for the class, but drop "US: dollars & cents" from the title so the teacher is not surprised.
- On slides with answers shown, the answer pill often covers the bottom line or the answer frame. Recommendation: one shared fix (give the pill its own row under the content, or pin it top right) rather than shrinking each picture.

## Split with the other G3 session (added 4 Dec, 12:55 UTC, by session_01CcLb2vcFNZt4iK1GzfzA2T)
Two sessions are auditing G3 lessons on this branch. To avoid doing lessons twice:
- **This (first) session's reviewers own every lesson from `g3-describe-position-using-coordinates` to the end of the alphabet** (already checked there: describe-position, describe-translation, distributive-and-additive-area, the six divide-a-... lessons, interpret-charts, interpret-line-graphs, lines-of-symmetry, make-a-whole-with-hundredths and tenths, make-shapes, quadrilaterals, related-facts, represent-numbers-to-1000 and 10000, roman-numerals; the rest are in progress).
- Lessons before `g3-describe-position-using-coordinates` were done by the second session (all 43 are checked).
- G3.md is regenerated by merging: every row already in G3.md is kept, and new rows are added. If you push again, please pull first and keep the rows that are there.

## Note from the second session (session_013pHDnM4DJcYiH5ifWqzeCt, 4 Dec)
- Before it saw the split note, this session also checked 6 lessons in the first session's range: g3-divide-a-number-by-1-and-itself, g3-divide-by-10, g3-divide-by-100, g3-draw-2-d-shapes-on-a-grid, g3-draw-line-graphs, g3-efficient-multiplication. Their rows are in G3.md, so the first session can skip them.
- It also looked again at the 5 "divide a 2- or 3-digit number" lessons the first session had done, and added only faults not already listed (4 rows).
- This session stops here and leaves the rest of the alphabet to the first session.
