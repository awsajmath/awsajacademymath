# gaps-g4-g5: Grade 4 and 5 problems no other type claims

1,288 problems in 266 lessons. Almost every one is its own kind (True or False, explain the mistake, one-off geometry), so this type is data-driven: code draws, data teaches.

## Where things live
- `lessons/player/cpa_types.js`, block under "GAPS G4-G5": the drawing library (`GH.*`, 30 kinds) and the type. It runs last, so every type above it wins.
- `lessons/steps-write/<slug>.json`, key `<q>.pic`: `{"fp": "...", "make": [[step text, picture spec], ...], "see": [...]}` next to the Write it fields.
- At run time the block fetches the lesson's steps-write file once (Grades 4 and 5 only). `window.AWSAJ_STEPS_WRITE` replaces the fetch in `dump.js` and tests. `AwsajGaps = {pic, steps, fp, kinds, ready}`; browser scans must wait for `AwsajGaps.ready()`.
- `fp` is a fingerprint of the card's words. If the card changes (Regenerate, an edit), it no longer matches and the problem goes back to its old Steps, so a picture never shows another problem's numbers. After editing a card on purpose, check its steps, then set `fp` to `AwsajGaps.fp(words)`.

## Picture specs
`{"k": kind, ...}` or a list of 2. `"="` repeats the step before; `{"+": 1, key: value}` changes only those keys. "?" draws a gold box. The keys of each kind are in the comment above it in the code. Unknown keys throw. Kinds: line, open, pv, bar, frac, arr, area, col, sq100, tab, cards, eq, grid, shape, box, clock, chart, pie, bal, mach, grp, rule, jug, dial, angle, dline, tree, venn, money, rom, story.

## 23 Dec: K to Grade 3 too, and the card's own picture
The type now runs on K to G5 (3,200 more problems, data in `lessons/steps-write/`). Three rules from Tim:
- **The card's real picture comes first and stays.** See it step 1 is `{"k": "own"}` (money, clocks, graphs, objects); later steps are `[{"k": "own", "h": 150}, working picture]`.
- **Everything a step names is in its picture.**
- **Ask first, answer on the next click.** Step A "5 + 8 = ?" (part ringed, "?" in the picture), step B "5 + 8 = 13." Never both in one Make it / See it step.

New kinds:
- `own`: the card's own drawing, read live from the slide. Keys `n` (which svg, 0 first), `crop` [x, y, w, h], `h` (largest height), `marks` in the drawing's own viewBox units: ring, fill ("w" covers), dot, t, line, arrow, x, path.
- `gk`: the K-G3 blocks (cubes, ten frames, coins, rods, clocks). Key `p`.
- `sq100` `shade` needs `nums`. gk `b10` does not cross out when `a` and `x` are used together.

Make it / See it are written one `[text, picture]` a line in the json files.

## Rules used
- Warm-up and Check: See it only, 2 or 3 steps. All others: Make it 2 to 4, See it 3 to 5. A picture on every step, drawn to scale with the card's own numbers.
- The final answer is never told or drawn before the last Write it line, which starts with "So". Middle results are fine.
- Every problem was solved and looked at step by step by a second reader (picture, teaching, math).

## Known limits
- Counters of 10,000 and up have no number on them (the column head names them).
- The protractor shows one scale. Labels in very thin bar parts are small; use `under` braces.

## Card faults found, all corrected 22 Dec
The slide, Guide, student sheet, def file, Steps words and `pic.fp` were changed together, in 13 problems of 12 lessons.
Warm-up answers: "= " now comes only before a number or an amount (`aval_eq` in render_html.py), so no more "= <", "= =", "= yes".

## Problems
- g4-10-100-1000-10000-100000-more-or-less: warm-1, wedo-1, youdo-5, youdo-6
- g4-3d-shapes: pre-1, warm-2, wedo-3, youdo-4, youdo-6
- g4-add-and-subtract-decimals-across-1: pre-0, wedo-2, youdo-5, youdo-7
- g4-add-and-subtract-fractions-with-the-same-denominator: warm-2
- g4-add-decimals-with-different-numbers-of-decimal-places: pre-0, youdo-6, youdo-7
- g4-add-decimals-with-the-same-number-of-decimal-places: exit-1, wedo-2, youdo-5, youdo-7
- g4-add-fractions-within-1: warm-1
- g4-add-whole-numbers-with-more-than-four-digits: pre-1, warm-1, wedo-2, youdo-4, youdo-5, youdo-6
- g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle: pre-1
- g4-area-of-compound-shapes: warm-1, warm-2, youdo-7
- g4-area-of-rectangles: youdo-6
- g4-calculate-a-fraction-of-a-quantity: exit-1, pre-1, wedo-2, wedo-3, youdo-4, youdo-6, youdo-7
- g4-calculate-angles-around-a-point: youdo-5
- g4-calculate-angles-on-a-straight-line: youdo-6
- g4-calculate-with-timetables: pre-2, wedo-3, youdo-4, youdo-7
- g4-classify-angles: youdo-7
- g4-common-factors: warm-1, wedo-2, wedo-3, youdo-2, youdo-4, youdo-6, youdo-7
- g4-common-multiples: wedo-3, youdo-0, youdo-2, youdo-5, youdo-6, youdo-7
- g4-compare-and-order-negative-numbers: wedo-1, wedo-3, youdo-5, youdo-6, youdo-7
- g4-compare-and-order-numbers-to-100000: pre-2, wedo-3, youdo-4, youdo-6
- g4-compare-and-order-numbers-to-1000000: pre-0, pre-1, pre-2, wedo-4, youdo-2, youdo-6, youdo-7
- g4-compare-calculations: ido-1, pre-0, pre-2, warm-1, wedo-0, wedo-1, wedo-2, wedo-3, youdo-0, youdo-1, youdo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g4-compare-fractions-less-than-1: pre-1, pre-2, warm-0
- g4-compare-volume: pre-0, youdo-7
- g4-complements-to-1: ido-2, pre-0, pre-1, youdo-3, youdo-4, youdo-6
- g4-convert-between-metric-and-imperial-units: pre-0, warm-2, youdo-4, youdo-5, youdo-6, youdo-7
- g4-convert-improper-fractions-to-mixed-numbers: pre-1
- g4-convert-mixed-numbers-to-improper-fractions: pre-2, warm-2, warm-3
- g4-convert-units-of-length: warm-2, wedo-2, wedo-3, youdo-4, youdo-6, youdo-7
- g4-convert-units-of-time: ido-0, wedo-3, youdo-5, youdo-6, youdo-7
- g4-count-through-zero-in-1s: wedo-2, youdo-5, youdo-6, youdo-7
- g4-count-through-zero-in-multiples: pre-1, wedo-1, wedo-2, youdo-4, youdo-5, youdo-6, youdo-7
- g4-cube-numbers: wedo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g4-cubic-centimetres: youdo-5, youdo-7
- g4-customary-capacity-cups-pints-quarts-and-gallons: youdo-7
- g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds: exit-1, wedo-0, wedo-3, youdo-5, youdo-8
- g4-decimal-sequences: warm-1
- g4-decimals-up-to-2-decimal-places: wedo-1, youdo-5, youdo-7
- g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings: pre-2
- g4-divide-a-4-digit-number-by-a-1-digit-number: pre-0, youdo-0, youdo-2, youdo-6
- g4-divide-by-10-100-and-1000: exit-1, warm-2, youdo-3, youdo-4, youdo-5
- g4-divide-with-an-area-model: pre-0, pre-1, pre-2
- g4-divide-with-remainders: pre-1, pre-2, wedo-2, youdo-4, youdo-5, youdo-7
- g4-draw-line-graphs: ido-1, pre-0, warm-2, wedo-1, wedo-3, youdo-1, youdo-2, youdo-4, youdo-5, youdo-7
- g4-draw-lines-and-angles-accurately: wedo-3
- g4-efficient-division: pre-0, pre-1, wedo-2, youdo-1, youdo-5, youdo-6, youdo-7
- g4-efficient-strategies-for-adding-and-subtracting-decimals: wedo-3, youdo-6, youdo-7
- g4-equivalent-fractions-and-decimals: warm-3, wedo-3, youdo-6
- g4-equivalent-fractions-and-decimals-hundredths: exit-1, warm-2
- g4-equivalent-fractions-and-decimals-tenths: youdo-3, youdo-4, youdo-5
- g4-equivalent-fractions-decimals-and-percentages: exit-1, wedo-1, youdo-4, youdo-6
- g4-estimate-angles: pre-1, warm-1
- g4-estimate-area: warm-3, youdo-5, youdo-7
- g4-estimate-capacity: wedo-2, youdo-2, youdo-4, youdo-5, youdo-7
- g4-estimate-volume: pre-2, wedo-2, youdo-4, youdo-6
- g4-extend-growing-shape-patterns: warm-1
- g4-factors: pre-1, pre-2, youdo-2, youdo-5, youdo-6, youdo-7
- g4-find-emergent-features-e-g-units-digit-cycle: pre-1
- g4-find-fractions-equivalent-to-a-non-unit-fraction: pre-0, warm-1, warm-2, warm-3
- g4-find-fractions-equivalent-to-a-unit-fraction: pre-0, warm-1, warm-2
- g4-find-missing-numbers: pre-0, youdo-6
- g4-find-the-difference: warm-1, youdo-5, youdo-7
- g4-find-the-whole: warm-3, wedo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g4-follow-a-given-rule-to-extend-a-number-pattern: youdo-5
- g4-fraction-of-an-amount: pre-2, warm-3, wedo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g4-inverse-operations-addition-and-subtraction: pre-1, warm-2, warm-3, wedo-0, wedo-1, youdo-0, youdo-3, youdo-4, youdo-5
- g4-kilograms-and-kilometres: wedo-2, wedo-3, youdo-3, youdo-4, youdo-7
- g4-lengths-and-angles-in-shapes: warm-2, warm-3
- g4-lines-of-symmetry: pre-2
- g4-measure-angles-up-to-180: pre-2, warm-1
- g4-measurement-word-problems-distance-time-mass-money-and-capacity: pre-1
- g4-mental-strategies: ido-0, ido-1, pre-2, warm-1, wedo-0, wedo-1, wedo-3, youdo-1, youdo-2, youdo-3, youdo-4, youdo-6, youdo-7
- g4-millimetres-and-millilitres: warm-2, wedo-2, wedo-3, youdo-3, youdo-4, youdo-7
- g4-multi-step-addition-and-subtraction-problems: warm-1, youdo-5
- g4-multi-step-word-problems-divide-and-interpret-the-remainder: pre-2, youdo-6, youdo-7
- g4-multiples: ido-1, pre-0, pre-2, youdo-3, youdo-5, youdo-6
- g4-multiples-of-10-100-and-1000: youdo-1, youdo-2, youdo-4, youdo-5, youdo-6
- g4-multiplicative-comparison-times-as-many: warm-1
- g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier: youdo-3, youdo-6, youdo-7
- g4-multiply-a-2-digit-number-by-a-2-digit-number: exit-1, pre-0, youdo-0, youdo-7
- g4-multiply-a-2-digit-number-by-a-2-digit-number-area-model: pre-0, pre-1, wedo-2, youdo-2, youdo-7
- g4-multiply-a-3-digit-number-by-a-2-digit-number: pre-1, warm-2, wedo-1, wedo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g4-multiply-a-4-digit-number-by-a-2-digit-number: exit-1, pre-1, pre-2, wedo-1, wedo-2, youdo-2, youdo-4, youdo-6, youdo-7
- g4-multiply-a-mixed-number-by-an-integer: wedo-2, wedo-3, youdo-5, youdo-6, youdo-7
- g4-multiply-a-non-unit-fraction-by-an-integer: pre-1, warm-2, wedo-2, wedo-3, youdo-1, youdo-6, youdo-7
- g4-multiply-a-unit-fraction-by-an-integer: pre-2, warm-1, youdo-7
- g4-multiply-and-divide-decimals-missing-values: pre-0, pre-1, warm-3, youdo-3, youdo-5
- g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30: exit-1, ido-1, ido-2, wedo-2, wedo-3, wedo-4, youdo-1, youdo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7, youdo-8
- g4-multiply-by-10-100-and-1000: warm-1, youdo-1, youdo-4, youdo-5, youdo-7
- g4-multiply-up-to-a-4-digit-number-by-a-1-digit-number: pre-2, wedo-2, youdo-2, youdo-6, youdo-7
- g4-number-line-to-1000000: warm-1, warm-2, wedo-4, youdo-7
- g4-numbers-to-10000: exit-1, wedo-4, youdo-3, youdo-5, youdo-7, youdo-9
- g4-numbers-to-100000: pre-2, warm-2, wedo-2, wedo-4, youdo-3, youdo-5, youdo-8, youdo-9
- g4-numbers-to-1000000: pre-1, pre-2, wedo-3, youdo-3, youdo-5, youdo-8, youdo-9
- g4-order-and-compare-any-decimals-with-up-to-3-decimal-places: warm-2, wedo-3, youdo-6, youdo-7
- g4-order-and-compare-decimals-same-number-of-decimal-places: youdo-6
- g4-order-fractions-less-than-1: pre-2
- g4-partition-numbers-to-1000000: warm-1, warm-2, warm-3, youdo-6, youdo-8
- g4-percentages-as-decimals: wedo-1, wedo-3, youdo-3, youdo-5
- g4-percentages-as-fractions: youdo-3, youdo-6, youdo-7
- g4-perimeter-of-polygons: pre-2
- g4-perimeter-of-rectangles: pre-1, warm-2, wedo-3, youdo-7
- g4-perimeter-of-rectilinear-shapes: pre-2
- g4-place-value-10-times-and-one-tenth-of-a-digit-s-value: youdo-6
- g4-powers-of-10: pre-0, pre-1, pre-2, warm-1, wedo-1, youdo-3, youdo-5, youdo-6, youdo-7, youdo-8, youdo-9
- g4-prime-numbers: exit-1, pre-0, warm-1, youdo-2, youdo-6, youdo-7
- g4-read-and-interpret-line-graphs: pre-0, pre-1, warm-1, warm-3, youdo-7
- g4-read-and-interpret-timetables: warm-3
- g4-read-and-plot-coordinates: pre-0, warm-1
- g4-read-and-write-numbers-to-1000000: pre-0, pre-1, warm-3, wedo-3, youdo-5, youdo-6, youdo-8, youdo-9
- g4-reflection-in-horizontal-and-vertical-lines: wedo-3, youdo-3
- g4-regular-and-irregular-polygons: warm-1, warm-2
- g4-roman-numerals-to-1000: pre-0, pre-2, wedo-2, youdo-3, youdo-4, youdo-6, youdo-7
- g4-round-to-1-decimal-place: pre-1, wedo-2, youdo-11, youdo-12, youdo-3, youdo-6, youdo-7
- g4-round-to-check-answers: ido-2, pre-2, warm-1, warm-3, wedo-1, wedo-2, youdo-2, youdo-3, youdo-4, youdo-6, youdo-7
- g4-round-to-the-nearest-10-100-or-1000: pre-1, pre-2, wedo-2, wedo-3, youdo-4, youdo-7, youdo-8
- g4-round-to-the-nearest-whole-number: pre-2, warm-1, warm-2, wedo-2, youdo-10, youdo-12, youdo-3, youdo-6, youdo-7
- g4-round-within-100000: pre-1, warm-1, warm-2, wedo-3, youdo-5, youdo-6, youdo-7
- g4-round-within-1000000: pre-1, warm-2, wedo-4, youdo-6, youdo-7, youdo-8
- g4-short-division: warm-2, youdo-0, youdo-5
- g4-solve-problems-with-multiplication: pre-2, warm-1, warm-3, wedo-3, youdo-3, youdo-4, youdo-6, youdo-7
- g4-solve-problems-with-multiplication-and-division: exit-1, pre-0, youdo-4, youdo-7
- g4-square-numbers: wedo-1, youdo-2, youdo-3, youdo-4, youdo-6, youdo-7
- g4-subtract-decimals-with-different-numbers-of-decimal-places: pre-1, warm-1, wedo-1, youdo-4, youdo-7
- g4-subtract-decimals-with-the-same-number-of-decimal-places: youdo-5, youdo-6, youdo-7
- g4-subtract-fractions: youdo-5
- g4-subtract-from-a-mixed-number-breaking-the-whole: warm-1
- g4-subtract-whole-numbers-with-more-than-four-digits: pre-2, wedo-1, wedo-3, youdo-4, youdo-5, youdo-6
- g4-thousandths-as-decimals: warm-2, youdo-6, youdo-7
- g4-thousandths-as-fractions: exit-1, pre-1, pre-2, wedo-2, wedo-3, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g4-thousandths-on-a-place-value-chart: wedo-1, youdo-4, youdo-7
- g4-translation: warm-2
- g4-translation-with-coordinates: pre-1, wedo-2, wedo-3, youdo-11, youdo-12, youdo-3, youdo-7
- g4-two-way-tables: warm-1, warm-2
- g4-understand-and-use-degrees: warm-2, wedo-3, youdo-5, youdo-7
- g4-understand-negative-numbers: pre-2, wedo-2, wedo-3, youdo-3, youdo-4, youdo-7
- g4-understand-percentages: youdo-4, youdo-6
- g4-use-fractions-as-operators: wedo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g4-use-known-facts-to-add-and-subtract-decimals-within-1: wedo-2, youdo-5, youdo-7
- g5-1-step-function-machines: pre-1, pre-2, warm-1, warm-2
- g5-2-step-function-machines: pre-1, warm-3, youdo-6
- g5-add-and-subtract-decimals: youdo-6
- g5-add-and-subtract-integers: pre-2, wedo-3, youdo-5, youdo-6, youdo-7
- g5-add-or-multiply: pre-0, pre-1, wedo-3, youdo-3, youdo-5, youdo-6, youdo-7
- g5-angles-in-a-triangle: wedo-2, wedo-3, youdo-4
- g5-angles-in-a-triangle-special-cases: pre-0, pre-2, warm-2, youdo-6, youdo-7
- g5-angles-in-polygons: pre-0, pre-1, wedo-1, wedo-3, youdo-1, youdo-3, youdo-7
- g5-angles-in-quadrilaterals: pre-0, warm-1, warm-3, wedo-3, youdo-4
- g5-area-and-perimeter: pre-2, warm-2, wedo-3, youdo-2, youdo-5, youdo-6
- g5-area-of-a-parallelogram: pre-2, youdo-5, youdo-7
- g5-area-of-a-right-angled-triangle: pre-2, wedo-3, youdo-2, youdo-5, youdo-6, youdo-7
- g5-area-of-a-triangle-counting-squares: pre-1, youdo-2
- g5-area-of-any-triangle: warm-3, wedo-3, youdo-5, youdo-6
- g5-calculate-angles: pre-2
- g5-calculate-with-metric-measures: ido-0, wedo-0, wedo-1, wedo-3, youdo-1, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-circles: pre-1, wedo-2, youdo-4
- g5-common-factors: warm-3, wedo-2, wedo-3, youdo-4, youdo-5, youdo-7
- g5-common-multiples: pre-0, pre-2, warm-1, warm-3, youdo-1, youdo-6, youdo-7
- g5-compare-and-order-any-integers: pre-0, pre-2, wedo-2, wedo-4, youdo-6, youdo-7
- g5-compare-and-order-denominator: pre-1
- g5-compare-and-order-numerator: pre-2
- g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left: warm-2, youdo-3, youdo-5, youdo-6, youdo-7
- g5-consolidation-of-arithmetic: wedo-3, youdo-10, youdo-8
- g5-convert-customary-units-of-length-inches-feet-yards-miles: youdo-5, youdo-6, youdo-7, youdo-8
- g5-convert-customary-units-of-weight-and-capacity: youdo-5, youdo-7, youdo-8
- g5-convert-metric-measures: pre-0, pre-1, warm-1, wedo-2, wedo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-decimal-and-fraction-equivalents: wedo-1, wedo-2, youdo-4, youdo-5, youdo-6, youdo-7
- g5-divide-a-fraction-by-an-integer: wedo-1, youdo-4, youdo-5, youdo-6
- g5-divide-a-whole-number-by-a-unit-fraction: pre-0, youdo-7
- g5-divide-any-fraction-by-an-integer: warm-2, wedo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-divide-by-10-100-and-1000: pre-0, pre-2, warm-3, wedo-3, youdo-1, youdo-3, youdo-4, youdo-6
- g5-divide-by-a-2-digit-number-with-an-area-model: pre-0, pre-2
- g5-divide-by-a-decimal: pre-0, warm-1, wedo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-divide-decimals-by-integers: youdo-1, youdo-5, youdo-6, youdo-7
- g5-division-using-factors: exit-1, pre-2, wedo-1, wedo-2, wedo-3, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-draw-pie-charts: pre-0, pre-1, pre-2, warm-0, wedo-1, youdo-1, youdo-4, youdo-6, youdo-7
- g5-draw-shapes-accurately: ido-2, pre-2, wedo-3, youdo-4, youdo-7
- g5-dual-bar-charts: pre-1, pre-2, wedo-2
- g5-end-of-year-investigation-projects: ido-0, ido-1, ido-2, pre-2, warm-1, wedo-2, youdo-2, youdo-3, youdo-5, youdo-6, youdo-7
- g5-equivalent-fractions-and-simplifying: pre-1, pre-2, warm-2, youdo-6
- g5-equivalent-fractions-decimals-and-percentages: pre-0, wedo-2, wedo-3, youdo-6, youdo-7
- g5-evaluate-expressions-with-parentheses-brackets-and-braces: warm-1
- g5-factors: pre-2, wedo-2, wedo-3, youdo-2, youdo-4, youdo-5, youdo-6, youdo-7
- g5-find-a-percent-of-a-number-with-a-percent-bar: pre-2
- g5-find-pairs-of-values: pre-2, warm-3, wedo-2, youdo-2, youdo-3, youdo-4
- g5-form-equations: ido-2, pre-1, wedo-2, wedo-3, youdo-3, youdo-4, youdo-5, youdo-7
- g5-form-expressions: pre-1, pre-2, warm-3, youdo-3
- g5-form-ordered-pairs-from-corresponding-terms: pre-0, pre-2
- g5-formulae: pre-2, warm-2, wedo-1, wedo-2, wedo-3, youdo-10, youdo-12, youdo-3, youdo-6, youdo-7
- g5-fraction-of-an-amount: pre-0, pre-1, pre-2, wedo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-fraction-of-an-amount-find-the-whole: pre-0, pre-1, wedo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-fractions-as-division: pre-2, warm-2, wedo-0, wedo-3, youdo-0, youdo-4, youdo-5, youdo-7
- g5-fractions-to-percentages: pre-0, pre-2, youdo-6, youdo-7
- g5-generate-two-sequences-using-two-different-rules: pre-2
- g5-imperial-measures: ido-0, pre-2, wedo-2, wedo-3, youdo-10, youdo-4, youdo-5, youdo-7, youdo-8, youdo-9
- g5-introduction-to-long-division: pre-1, wedo-2, youdo-11, youdo-12, youdo-4, youdo-5, youdo-6, youdo-7
- g5-introduction-to-the-ratio-symbol: wedo-2, youdo-5, youdo-6
- g5-line-graphs: warm-2
- g5-long-division-with-remainders: exit-1, pre-2, wedo-1, wedo-2, youdo-2, youdo-4, youdo-5, youdo-6, youdo-7
- g5-measure-and-classify-angles: youdo-7
- g5-mental-calculations-and-estimation: exit-1, pre-2, wedo-0, wedo-1, wedo-3, youdo-0, youdo-1, youdo-2, youdo-7
- g5-metric-measures: exit-1, pre-0, pre-1, wedo-1, wedo-2, youdo-0, youdo-1, youdo-4, youdo-5, youdo-6
- g5-miles-and-kilometres: pre-2, warm-2, wedo-2, youdo-0, youdo-2, youdo-6, youdo-7
- g5-mixed-questions-with-fractions: ido-1, warm-3, wedo-1, wedo-2, wedo-3, youdo-3, youdo-5, youdo-6, youdo-7
- g5-multiplication-as-scaling: exit-1, ido-2, pre-2, wedo-0, wedo-1, wedo-2, youdo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-8
- g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern: pre-1, pre-2, youdo-0, youdo-6, youdo-7
- g5-multiply-and-divide-decimals-in-context: pre-2, warm-1, youdo-1, youdo-5, youdo-6
- g5-multiply-by-10-100-and-1000: pre-0, pre-2, wedo-3, youdo-1, youdo-3, youdo-4, youdo-7
- g5-multiply-decimals-by-decimals: warm-1, wedo-1, youdo-0, youdo-3, youdo-4, youdo-5
- g5-multiply-decimals-by-integers: warm-3, youdo-2, youdo-5, youdo-7
- g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number: pre-1, wedo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-negative-numbers: wedo-3, youdo-2, youdo-6, youdo-7
- g5-nets-of-3d-shapes: wedo-3, youdo-7
- g5-number-line-to-10000000: pre-0, youdo-8
- g5-numbers-to-1000000: wedo-4, youdo-5, youdo-8, youdo-9
- g5-numbers-to-10000000: pre-1, pre-2, warm-2, wedo-4, youdo-3, youdo-6, youdo-9
- g5-order-fractions-decimals-and-percentages: ido-1, pre-1, wedo-2, wedo-3, youdo-0, youdo-1, youdo-2, youdo-5, youdo-6, youdo-7
- g5-order-of-operations: warm-1, youdo-6, youdo-7
- g5-percentage-of-an-amount-multi-step: warm-3, wedo-1, wedo-2, youdo-1, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-percentage-of-an-amount-one-step: pre-1, pre-2, wedo-1, wedo-2, wedo-3, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-percentages-missing-values: pre-1, wedo-1, wedo-2, wedo-3, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-pie-charts-with-percentages: wedo-3, youdo-7
- g5-place-value-integers-and-decimals: wedo-2, youdo-5, youdo-6, youdo-7
- g5-place-value-within-1: youdo-4, youdo-5, youdo-6, youdo-7
- g5-powers-of-10: pre-2, wedo-4, youdo-4, youdo-5, youdo-7, youdo-8
- g5-primes-to-100: pre-2, wedo-1, wedo-3, youdo-0, youdo-1, youdo-3, youdo-6, youdo-7
- g5-problem-solving-across-strands: ido-2, wedo-0, wedo-3, youdo-1, youdo-5, youdo-7
- g5-proportion-problems: pre-1, warm-2, wedo-1, youdo-4, youdo-7
- g5-ratio-and-fractions: exit-1, wedo-2, youdo-5, youdo-6, youdo-7
- g5-ratio-problems: warm-1, warm-2, warm-3, wedo-1, wedo-3, youdo-4, youdo-7
- g5-read-and-interpret-pie-charts: warm-2
- g5-read-and-plot-points-in-four-quadrants: pre-2, warm-1, warm-2, wedo-3, youdo-2, youdo-4
- g5-read-and-write-numbers-to-10000000: pre-0, warm-1, wedo-3, wedo-4, youdo-5, youdo-6, youdo-8, youdo-9
- g5-reason-from-known-facts: ido-0, pre-1, wedo-0, wedo-2, youdo-0, youdo-1, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-reasoning-tasks: ido-0, ido-1, ido-2, pre-2, wedo-0, wedo-2, wedo-3, youdo-0, youdo-1, youdo-2, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-recipes: pre-2, wedo-3, youdo-4, youdo-7
- g5-reflections: exit-1, pre-0, pre-1, wedo-2, youdo-3, youdo-5, youdo-6
- g5-round-any-integer: pre-0, warm-1, wedo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-round-decimals: pre-2, warm-2, youdo-2, youdo-6, youdo-7
- g5-rules-of-divisibility: pre-1, pre-2, wedo-1, wedo-2, youdo-0, youdo-1, youdo-5, youdo-6, youdo-7
- g5-scale-drawing: pre-2, warm-2, wedo-3, youdo-5
- g5-shapes-same-area: ido-2, pre-2, wedo-3, youdo-7
- g5-short-division: youdo-4, youdo-7
- g5-similar-shapes: warm-2, wedo-3, youdo-4, youdo-7
- g5-solve-1-step-equations: pre-0, warm-2, wedo-2, youdo-6
- g5-solve-2-step-equations: pre-2, warm-2, youdo-4, youdo-5, youdo-7
- g5-solve-multi-step-problems: pre-1, warm-1, wedo-1, youdo-2, youdo-3, youdo-8, youdo-9
- g5-solve-one-step-equations-with-a-bar-model: pre-1
- g5-solve-problems-with-coordinates: pre-1, pre-2, warm-1, warm-2, wedo-2, youdo-3, youdo-4, youdo-6, youdo-7
- g5-solve-problems-with-division: exit-1, ido-1, ido-2, wedo-2, youdo-2, youdo-4, youdo-6, youdo-7
- g5-solve-problems-with-multiplication: ido-2, pre-2, warm-3, wedo-0, wedo-1, youdo-1, youdo-3, youdo-4, youdo-6, youdo-7
- g5-solve-problems-with-two-unknowns: wedo-3, youdo-4, youdo-5, youdo-6
- g5-solve-ratio-problems-with-a-ratio-table: pre-1
- g5-square-and-cube-numbers: warm-2, wedo-1, wedo-2, wedo-3, youdo-3, youdo-4, youdo-5, youdo-6, youdo-7
- g5-substitution: pre-1, wedo-2, youdo-4, youdo-7
- g5-subtract-mixed-numbers: pre-2
- g5-the-first-quadrant: pre-1, pre-2, warm-1
- g5-the-mean: warm-3, youdo-5
- g5-translations: pre-2, warm-2, youdo-3, youdo-5, youdo-7
- g5-understand-percentages: warm-2, wedo-3, youdo-6, youdo-7
- g5-use-ratio-language: warm-1, youdo-5, youdo-7
- g5-use-scale-factors: wedo-2, wedo-3, youdo-2, youdo-4, youdo-5, youdo-7
- g5-volume-counting-cubes: warm-2, youdo-5, youdo-7
- g5-volume-of-a-cuboid: wedo-2, youdo-4, youdo-7
- g5-volume-of-composite-solids: warm-2
- g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words: pre-2, warm-1, youdo-6, youdo-7

## 23 Dec: Write it, and two cards with the same words

- Write it keeps the checked See it pictures. `ghNear` pairs each written step with the See it step whose words are nearest (never going
  back; the last written step takes the last picture). To choose by hand, add `"w": [0, 1, 1, 3]` to `<q>.pic`: one See it picture number per
  written step (counted from 0, only steps that have a picture).
- When the written method is another one than See it (long multiplication), `"write": [spec, ...]` gives each written step its own picture
  ("=" keeps the one before). Better: make Write it use the same method as See it.
- probsteps.js shows the written steps word for word for this type (`gp`): no general model and no steps scripted from one. The Part 1 / Part 2
  tabs are off (`.cpa-gaps`).
- The card is found by its words (`fp`) AND its key: probsteps.js sets `el.awsajQ = q`. 360 cards share their words with another card of the
  same lesson (only the picture's numbers differ), and showed that other card's steps before this.
- The last picture's ? turns into the answer only when the answer is one number.
- `"first": true` in `<q>.pic`: this problem's own checked pictures win over the general type that would claim it (used for g4-cube-numbers,
  where the general type drew flat arrays). It also works on exit tickets and warm-ups, which open on Write it only.
- A problem whose only steps are in steps-write (it has `steps` and `pic` there, but the lesson gives none) now gets its Steps button too.

## 23 Dec: `keep`, for one problem of any other type

When the Write it picture of a typed problem is not what its written step says ("Draw a number line" beside a book), add `keep` to that problem
in steps-write/<slug>.json, beside `steps` (not inside `pic`). It holds one entry per written step, in order:
- a number: that See it picture (its place, from 0); `"m0"`: that Make it picture;
- a picture spec, the same ones as in `pic.see`: `{"k": "line", "lo": 40, "hi": 50, "lab": "ends"}`;
- `-1`: leave the type's own picture.
The list is used only when it has as many entries as there are written steps. A type that draws its written steps itself (`always: 'all'`) always
wins over `keep`. cpa.js `keepList` reads it. It works on exit tickets too, which open on Write it only.
- `seePics` / `makePics` beside `keep`: the same picture specs for the See it / Make it steps of that one problem, one entry per step of that stage
  (-1: the type's own picture). For problems where the type shows one still picture beside several different steps. `keep` numbers then point at the new ones.
- grid `cir`: [[x, y, radius, color]] dots in rows (used by the compare-small `keep` pictures).
- Pre-K: a PK problem with `keep` in steps-write shows those pictures (cpa.js `pre`); other PK problems have no stages, as before.

## The last step's picture is finished (23 Dec)

On the last written step the words give the answer, so the picture must show it too (cpa.js, `fillLast`). In this order:

- `ringPick`: "So circle No." rings that choice in blue, when it stands once in a box of its own beside another choice. "Circle A, B and C" rings all of them or none.
- `<q>.box`: what goes in each empty white answer box of the picture, in drawing order (`null`: stays empty).
- `<q>.fill`: what goes in each "?" of the picture, in order (`null`: stays, `"=(3, 2)"`: replaces the whole text).
- No `fill`: the player only finishes a whole number sentence that the last step says, or that can be worked out ("4 × 6 = ?").

A `write` picture for the last step (`pic.write`, or `keep` for other types) should hold the numbers themselves; then drop `fill` and `box`. When a last picture changes, its lists no longer fit: a list of the wrong length is ignored. `window.AWSAJ_FILL_OFF = true` switches all of this off for checks.

## Middle steps and PreK (23 Dec, second part)
- `<q>.mid = {"<written step, from 1>": [one value per "?"]}`: what goes in each "?" of a step on the way, when the words of that step already say the number. Without `mid` the player fills only the sum the step itself says ("3 × 8 = 24"). `null` leaves a "?" open.
- PreK (110 lessons, 2,017 problems) has written steps only: no Make it, no See it. Every PreK problem has `pic: {fp, first: true, see: [], write: [one spec per written step]}`: the card's own picture first, then the same picture marked, the last one finished. With `see: []` the pictures come from `write` alone (ghWrite in cpa_types.js).
- New `own` marks: `["ring", x, y, w, h, "b"]` (blue, the answer), `["oval", x, y, w, h, color]`, `["paint", "M..Z", color, 1]` (1 = the strong color of the cards).
- The K to G3 one-off problems (gaps-k-g3) keep their pictures in `keep`, one entry per written step.
- After a change, open the problem in the real player: a sheet drawn from the data alone does not show whether the player uses it.
