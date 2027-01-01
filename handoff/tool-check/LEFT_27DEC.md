# Tools left to mend (27 Dec 2026)

Every tool button in the lessons was played. A button that does not work through its whole problem is off the row (it stays in the Tools drawer). What is left:

1. **First three tools: 312 buttons on 228 problems are off** because Show me never says a part of the answer. Most are new problems of 27 Dec with 2 questions, where the tool works 1. Listed below.
2. **Buttons 4 and up:** `to-fix.csv` holds every one that is off. Most do not suit the problem and should stay off. A few new problems still carry a button from the old teacher notes; it is off by itself.
3. Two that suit and have no steps: g4-multiply-and-divide-decimals-missing-values wedo-0 (Zoom line), g4-recognise-equivalent-fractions exit-1 (Times chart).

## How to mend one

1. Write the two parts by hand in `lessons/player/tk/own/<grade>.js` (copy a line there; the rules are on top of `tk/ownparts.js`). For a button 4 and up use `tk/extra_f_*.js` or `tk/extra_e_last.js`.
2. `node lessons/_kit/tool_check.js LESSON` plays the lesson; the button comes back by itself when it says the whole answer.
3. `node lessons/_kit/handoff/team/tests/ownparts_test.js LESSON` and `python3 lessons/_kit/check_copies.py`; commit tool_check.json, toolsoff.js, to-fix.csv and copies.json.

## First three tools that are off

| Lesson | Problem | Tool | What is missing |
|---|---|---|---|
| g1-10s-and-1s-on-the-number-line-to-100 | Exit 1 (exit-0) | 🔍 Zoom number line | never says 53 |
| g1-10s-and-1s-on-the-number-line-to-100 | I Do 2 (ido-1) | 🔍 Zoom number line | never says 47 |
| g1-block-diagrams | I Do 2 (ido-1) | ▪ One cube | never says 5 |
| g1-bonds-to-10 | I Do 2 (ido-1) | 🍒 Part-whole model | never says 7 (says 1, 2) |
| g1-calculate-with-money | We Do 3 (wedo-2) | 🪙 Money | never says 5 |
| g1-choose-notes-and-coins | Extra Practice 4 ★★★ (youdo-7) | 📏 Number line | never says 4 (says 15, 11, 10, 6) |
| g1-compare-number-sentences | I Do 2 (ido-1) | ▭ Bar model | never compares 17 − 3 and 17 − 8 |
| g1-compare-numbers | You Do 4 ★★★ (youdo-14) | 🧱 Base-ten blocks | never says 6, 7, 8, 9 |
| g1-count-in-2s-5s-and-10s | You Do 4 ★★★ (youdo-13) | 🔢 Number track | never says 20 (says 10) |
| g1-divide-by-10 | You Do 3 ★★★ (youdo-6) | ⠿ Array | never says 3, 50, 60 (says 40) |
| g1-doubling-and-halving | Exit 1 (exit-0) | 🍽 Equal groups | never says 18 (says 10) |
| g1-find-change-us-dollars-cents | Exit 1 (exit-0) | 📏 Number line | never says 7 (says 46) |
| g1-find-change-us-dollars-cents | I Do 2 (ido-1) | 📏 Number line | never says 3 (says 72) |
| g1-find-change-us-dollars-cents | I Do 2 (ido-1) | 📏 Number line | never says 3 (says 72) |
| g1-find-change-us-dollars-cents | I Do 2 (ido-1) | 🧱 Base-ten blocks | never says 3 (says 72) |
| g1-find-the-missing-number-within-20 | Exit 1 (exit-0) | ▭ Bar model | never says 16 (says 9) |
| g1-four-operations-with-mass | Exit 2 (exit-1) | 🧱 Base-ten blocks | never says 40 |
| g1-four-operations-with-volume-and-capacity | You Do 3 ★★★ (youdo-6) | 🧱 Base-ten blocks | never says 35 |
| g1-four-operations-with-volume-and-capacity | You Do 3 ★★★ (youdo-6) | 📏 Number line | never says 35 |
| g1-interpret-pictograms-1-1 | I Do 2 (ido-1) | 🔵 Picture graph | never says 15 (says 2) |
| g1-interpret-pictograms-1-1 | I Do 2 (ido-1) | ▭ Bar model | never says 15 (says 2) |
| g1-make-equal-groups-grouping | You Do 5 ★★★ (youdo-9) | 🍽 Equal groups | never says 3 (says 2) |
| g1-make-equal-groups-grouping | You Do 5 ★★★ (youdo-9) | ⠿ Array | never says 3 (says 2) |
| g1-make-equal-groups-grouping | You Do 5 ★★★ (youdo-9) | ▭ Bar model | never says 3 (says 2) |
| g1-mixed-addition-and-subtraction | Extra Practice 6 ★★★ (youdo-7) | 🧱 Base-ten blocks | never says 27 (says 2, 57) |
| g1-mixed-addition-and-subtraction | Extra Practice 6 ★★★ (youdo-7) | ▭ Bar model | never says 27 (says 2, 57) |
| g1-quarter-past-and-quarter-to | Exit 1 (exit-0) | 🕒 Clock | never says 10 (says 9) |
| g1-quarter-past-and-quarter-to | Exit 1 (exit-0) | ◕ Fraction circles | never says 10 (says 9) |
| g1-quarter-past-and-quarter-to | Exit 1 (exit-0) | ↻ Turns and directions | never says 10 (says 9) |
| g1-recognise-the-equivalence-of-a-half-and-two-quarters | You Do 3 ★★★ (youdo-6) | 🟦 Fraction wall | never says 6, 1 |
| g1-the-5-times-table | Exit 1 (exit-0) | ✖️ Times chart | never says 50 |
| g1-the-5-times-table | Extra Practice 8 ★★★ (youdo-10) | ⠿ Array | never says 2, 3, 4 |
| g1-the-5-times-table | Extra Practice 8 ★★★ (youdo-10) | 📏 Number line | never says 2, 3, 4 |
| g1-the-5-times-table | You Do 3 ★★ (youdo-3) | ✖️ Times chart | never says 55 (says 7) |
| g1-use-lines-of-symmetry-to-complete-shapes | We Do 3 (wedo-2) | 📌 Geoboard | never says 2 (says 1) |
| g1-use-lines-of-symmetry-to-complete-shapes | We Do 3 (wedo-2) | ▦ Grid paper | never says 2 (says 1) |
| g1-word-problems-join-and-take-away | Exit 1 (exit-0) | 📏 Number line | never says 10 (says 7) |
| g2-add-and-subtract-10s | Extra Practice 7 ★★★ (youdo-7) | ▭ Bar model | never says 10, 20, 30 (says 40) |
| g2-add-fractions | You Do 3 ★★★ (youdo-6) | ▤ Fraction bars | never says 2 |
| g2-add-fractions | You Do 3 ★★★ (youdo-6) | ◕ Fraction circles | never says 2 |
| g2-add-within-20-pick-a-fast-way | Exit 1 (exit-0) | 🍒 Part-whole model | never says 15 |
| g2-compare-and-order-non-unit-fractions | I Do 2 (ido-1) | ⚖ Compare (<, >, =) | never says 0.6 (says 0.3, 0.375) |
| g2-compare-and-order-non-unit-fractions | Extra Practice 4 ★★★ (youdo-8) | ▤ Fraction bars | never says 4, 5, 6 (says 3) |
| g2-doubling-and-halving | You Do 4 ★★★ (youdo-8) | ▥ Place value chart | never says 6, 7, 8, 9 |
| g2-draw-pictograms | I Do 2 (ido-1) | ▭ Bar model | never says 3 (says 5) |
| g2-how-many-ways | Extra Practice 4 ★★★ (youdo-7) | 📏 Number line | never says 5, 6 (says 7) |
| g2-interpret-bar-charts | Exit 1 (exit-0) | 📊 Bar graph | never says 2 (says 11) |
| g2-interpret-bar-charts | Exit 1 (exit-0) | 📏 Number line | never says 2 (says 11) |
| g2-interpret-pictograms | I Do 2 (ido-1) | 🔵 Picture graph | never says 35 (says 5) |
| g2-interpret-pictograms | I Do 2 (ido-1) | ▭ Bar model | never says 35 (says 5) |
| g2-inverse-operations | Exit 1 (exit-0) | 🧱 Base-ten blocks | never says 60 |
| g2-make-connections | We Do 3 (wedo-2) | ▥ Place value chart | never says 590 |
| g2-make-connections | We Do 3 (wedo-2) | 🧱 Base-ten blocks | never says 590 |
| g2-make-connections | You Do 4 ★★★ (youdo-8) | 🔟 Ten frame | never says 1, 0 |
| g2-make-connections | You Do 4 ★★★ (youdo-8) | 📏 Number line | never says 1, 0 |
| g2-measure-and-draw-accurately | Exit 1 (exit-0) | 📏 Ruler | never says 7 |
| g2-measure-capacity-and-volume-in-millilitres | Exit 1 (exit-0) | ▭ Bar model | never says 400 (says 100) |
| g2-measure-in-metres-and-centimetres | Exit 1 (exit-0) | 📏 Ruler | never says 70 (says 4, 1) |
| g2-measure-in-metres-and-centimetres | Extra Practice 7 ★★★ (youdo-7) | 🔟 Ten frame | never says 3, 4, 5, 6 (says 1) |
| g2-measure-in-millimetres | Extra Practice 3 ★★ (youdo-9) | ⇄ Convert units | never says 0 |
| g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit | You Do 6 ★★★ (youdo-6) | 📏 Number line | never says 5 (says 1) |
| g2-multiples-of-10 | You Do 3 ★★★ (youdo-6) | ↔️ Place value slider | never says 21, 22, 23, 24 (says 25) |
| g2-multiples-of-10 | You Do 3 ★★★ (youdo-6) | ▦ Column method | never says 21, 22, 23, 24 (says 25) |
| g2-multiples-of-2 | Exit 1 (exit-0) | 📏 Number line | never says 7 (says 140) |
| g2-non-unit-fractions-of-a-set-of-objects | You Do 3 ★★★ (youdo-6) | 📏 Number line | never says 3 (says 2) |
| g2-number-line-to-100 | Exit 1 (exit-0) | ▭ Bar model | never says 30 (says 10) |
| g2-odd-and-even-numbers | Exit 1 (exit-0) | ▪ Cube towers | never says 9 (says 7) |
| g2-odd-and-even-numbers | Exit 1 (exit-0) | 🍽️ Share and group | never says 9 (says 7) |
| g2-read-time-on-a-digital-clock | Exit 1 (exit-0) | 🕒 Clock | never says 9, 45 (says 4, 6, 7) |
| g2-read-time-on-a-digital-clock | Exit 1 (exit-0) | 🕒 Clock | never says 9, 45 (says 4, 6, 7) |
| g2-read-time-on-a-digital-clock | I Do 3 (ido-2) | 📏 Number line | never says 10, 11 (says 8) |
| g2-read-time-on-a-digital-clock | You Do 1 ★★ (youdo-0) | 📏 Number line | never says 4 (says 5) |
| g2-reasoning-about-multiplication | Exit 1 (exit-0) | 🍽 Equal groups | never compares 30 ÷ 5 and 30 ÷ 3 |
| g2-reasoning-about-multiplication | Exit 1 (exit-0) | ⠿ Array | never compares 30 ÷ 5 and 30 ÷ 3 |
| g2-reasoning-about-multiplication | You Do 4 ★★★ (youdo-9) | ⠿ Array | never says 1, 12, 2 (says 24) |
| g2-reasoning-about-multiplication | You Do 4 ★★★ (youdo-9) | 🍽 Equal groups | never says 1, 12, 2 (says 24) |
| g2-reasoning-with-fractions-of-an-amount | We Do 4 (wedo-3) | 🍽️ Share and group | never says 12 (says 3) |
| g2-represent-numbers-to-100 | You Do 4 ★★★ (youdo-11) | ▥ Place value chart | never says 15, 24, 33, 51, 60 (says 42) |
| g2-represent-numbers-to-100 | Extra Practice 7 ★★★ (youdo-6) | 🥢 Hundreds, tens and ones bundles | never says 52 (says 82, 85) |
| g2-represent-numbers-to-100 | Extra Practice 7 ★★★ (youdo-6) | ▥ Place value chart | never says 52, 82 (says 85) |
| g2-tell-the-time-to-5-minutes | Exit 1 (exit-0) | 🕒 Clock | never says 20 (says 8, 5) |
| g2-tell-the-time-to-5-minutes | Exit 1 (exit-0) | 📏 Number line | never says 20 (says 8, 5) |
| g2-the-3-times-table | I Do 2 (ido-1) | ✖️ Times chart | never says 7, 12 (says 8) |
| g2-the-3-times-table | I Do 2 (ido-1) | 📏 Number line | never says 8, 12 (says 7) |
| g2-the-4-times-table | You Do 4 ★★★ (youdo-6) | ⠿ Array | never says 3, 5, 6, 7 |
| g2-the-4-times-table | You Do 4 ★★★ (youdo-6) | 📏 Number line | never says 3, 5, 6, 7 |
| g2-two-way-tables | Exit 1 (exit-0) | 🧱 Base-ten blocks | never says 21 (says 39) |
| g2-two-way-tables | I Do 3 (ido-2) | 🍒 Part-whole model | never says 9 (says 5) |
| g2-understand-the-denominators-of-unit-fractions | Exit 1 (exit-0) | ◕ Fraction circles | never says 2 (says 4) |
| g2-understand-the-denominators-of-unit-fractions | Exit 1 (exit-0) | ✂ Equal parts | never says 2 (says 4) |
| g2-use-arrays | You Do 5 ★★★ (youdo-9) | ⠿ Array | never says 1, 4, 6 (says 3) |
| g2-use-arrays | You Do 5 ★★★ (youdo-9) | 🍽 Equal groups | never says 1, 4, 6 (says 3) |
| g2-use-scales | Exit 1 (exit-0) | ▭ Bar model | never says 90 (says 30) |
| g3-12-times-table-and-division-facts | Extra Practice 5 ★★★ (youdo-7) | ▭ Bar model | never says 38, 26, 14 (says 2) |
| g3-7-times-table-and-division-facts | I Do 2 (ido-1) | ⠿ Array | never says 2 (says 5) |
| g3-7-times-table-and-division-facts | I Do 2 (ido-1) | ✖️ Times chart | never says 2 (says 5) |
| g3-7-times-table-and-division-facts | Extra Practice 7 ★★★ (youdo-9) | ⠿ Array | never says 56, 8, 70, 10, 77, 11 |
| g3-7-times-table-and-division-facts | Extra Practice 7 ★★★ (youdo-9) | 🍽 Equal groups | never says 56, 8, 70, 10, 77, 11 |
| g3-add-and-subtract-1s-10s-100s-and-1000s | You Do 2 ★ (youdo-2) | 🧱 Base-ten blocks | never says 7378, 5078, 5288 (says 6078) |
| g3-add-and-subtract-1s-10s-100s-and-1000s | You Do 2 ★ (youdo-2) | 📏 Number line | never says 5078, 6078, 5288 (says 7378) |
| g3-add-and-subtract-1s-10s-100s-and-1000s | You Do 2 ★ (youdo-2) | ▥ Place value chart | never says 5078, 6078, 5288 (says 7378) |
| g3-build-a-line-plot-from-inch-measurements | Exit 1 (exit-0) | 📏 Ruler | never says 1.5 (says 2, 2.5, 1) |
| g3-build-a-line-plot-from-inch-measurements | Exit 1 (exit-0) | 📏 Number line | never says 1.5, 2, 2.5 (says 1) |
| g3-compare-and-order-non-unit-fractions | You Do 5 ★★★ (youdo-6) | 📏 Compare fraction lines | never says 5, 6, 7 |
| g3-compare-decimals | Extra Practice 4 ★★ (youdo-5) | ▦ Decimal grid | works 1 of 2 lines |
| g3-compare-decimals | Extra Practice 4 ★★ (youdo-5) | ▥ Place value chart | works 1 of 2 lines |
| g3-convert-between-analogue-and-digital-times | I Do 2 (ido-1) | 📏 Number line | never says 7 (says 55) |
| g3-convert-between-analogue-and-digital-times | Extra Practice 4 ★★★ (youdo-8) | ⠿ Array | never says 1, 12 (says 50) |
| g3-convert-to-the-24-hour-clock | You Do 7 ★★★ (youdo-6) | 📏 Number line | never says 19, 20 (says 18) |
| g3-correspondence-problems | You Do 7 ★★★ (youdo-6) | ⠿ Array | never says 2, 1 (says 9) |
| g3-count-beyond-1 | Exit 2 (exit-1) | ◔ Mixed numbers | never says 0.5714 (says 1) |
| g3-count-squares | You Do 4 ★★★ (youdo-8) | ▦ Grid paper | never says 4, 2, 6, 8 (says 3, 1) |
| g3-count-squares | You Do 4 ★★★ (youdo-8) | 📌 Geoboard | never says 4, 2, 6, 8 (says 3, 1) |
| g3-divide-a-1-digit-number-by-10 | You Do 4 ★★★ (youdo-6) | ↔️ Place value slider | never says 5, 6, 7 (says 4) |
| g3-divide-a-1-or-2-digit-number-by-100 | You Do 3 ★★★ (youdo-5) | ↔️ Place value slider | never says 0.75 |
| g3-divide-a-2-digit-number-by-10 | Extra Practice 7 ★★★ (youdo-7) | ↔️ Place value slider | never says 62, 63, 64 (says 61) |
| g3-divide-a-2-digit-number-by-a-1-digit-number-1 | Exit 1 (exit-0) | 🍒 Part-whole model | never says 26 |
| g3-divide-a-2-digit-number-by-a-1-digit-number-1 | You Do 6 ★★★ (youdo-6) | ▦ Column method | never says 68, 72, 76 (says 64) |
| g3-divide-a-2-digit-number-by-a-1-digit-number-1 | You Do 6 ★★★ (youdo-6) | ▭ Bar model | never says 68, 72, 76 (says 64) |
| g3-equivalent-fractions-on-a-number-line | Extra Practice 8 ★★★ (youdo-7) | ▭ Bar model | never says 6, 9 (says 3) |
| g3-flexible-partitioning-of-numbers-to-10000 | Exit 1 (exit-0) | 🍒 Part-whole model | never says 40 (says 140) |
| g3-fractions-on-a-number-line | You Do 3 ★★★ (youdo-6) | ▤ Fraction bars | never says 5, 7 (says 2) |
| g3-fractions-on-a-number-line | You Do 3 ★★★ (youdo-6) | 🟦 Fraction wall | never says 5, 7 (says 2) |
| g3-halves-and-quarters-as-decimals | Extra Practice 3 ★★★ (youdo-7) | ▦ Decimal grid | never says 0.5 |
| g3-hundredths-as-fractions | Exit 1 (exit-0) | ▦ Decimal grid | never says 0.38 |
| g3-hundredths-as-fractions | Exit 1 (exit-0) | ▦ Decimal grid | never says 0.38 |
| g3-multiply-by-100 | Extra Practice 5 ★★★ (youdo-7) | ↔️ Place value slider | never says 25, 26, 27, 28 |
| g3-one-step-multiplication-and-division-word-problems | You Do 3 ★★★ (youdo-8) | 🍽 Equal groups | never says 8 (says 6, 4) |
| g3-one-step-multiplication-and-division-word-problems | You Do 3 ★★★ (youdo-8) | ▭ Bar model | never says 8 (says 6, 4) |
| g3-partition-a-mixed-number | Exit 1 (exit-0) | ◔ Mixed numbers | never says 1.4444 (says 3, 0.4444) |
| g3-partition-shapes-into-equal-areas | Exit 1 (exit-0) | ✂ Equal parts | never says 2 (says 0.1667) |
| g3-perimeter-of-a-rectangle | You Do 3 ★★★ (youdo-6) | ⬠ 2D shapes | never says 7 (says 4) |
| g3-properties-of-multiplication-commutative-identity-and-distributive | Exit 2 (exit-1) | ✖️ Times chart | never says 37 (says 48) |
| g3-properties-of-multiplication-commutative-identity-and-distributive | You Do 4 ★★★ (youdo-8) | ⠿ Array | never says 2, 6, 1 |
| g3-tenths-as-decimals | You Do 4 ★★★ (youdo-6) | ▦ Decimal grid | never says 6, 7, 8, 9 |
| g3-tenths-on-a-number-line | Exit 1 (exit-0) | 📏 Number line | never says 1.3, 1.4, 1.5 |
| g3-tenths-on-a-number-line | Exit 1 (exit-0) | ▭ Bar model | never says 1.3, 1.4, 1.5 |
| g3-the-3-6-and-9-times-tables | Extra Practice 4 ★★★ (youdo-10) | ⠿ Array | never says 30, 45 (says 15) |
| g3-the-3-6-and-9-times-tables | Extra Practice 4 ★★★ (youdo-10) | ▭ Bar model | never says 30, 45 (says 15) |
| g3-two-step-word-problems-with-the-four-operations | Warm-up 1 (warm-0) | ⇢ Rule table | never says 6 |
| g3-two-step-word-problems-with-the-four-operations | Warm-up 1 (warm-0) | ⚙ Function machine | never says 6 |
| g4-calculate-a-fraction-of-a-quantity | Exit 1 (exit-0) | ▭ Bar model | never says 18 (says 6) |
| g4-compare-and-order-fractions-greater-than-1 | You Do 5 ★★★ (youdo-9) | 📏 Compare fraction lines | never says 16, 17, 18, 19 (says 15) |
| g4-compare-and-order-fractions-greater-than-1 | You Do 5 ★★★ (youdo-9) | 🟦 Fraction wall | never says 16, 17, 18, 19 (says 15) |
| g4-compare-and-order-fractions-greater-than-1 | You Do 5 ★★★ (youdo-9) | ◔ Mixed numbers | never says 16, 17, 18, 19 (says 15) |
| g4-compare-and-order-numbers-to-1000000 | You Do 4 ★★★ (youdo-8) | ⚖ Compare (<, >, =) | never says 6 (says 0, 5) |
| g4-convert-improper-fractions-to-mixed-numbers | Extra Practice 3 ★★★ (youdo-7) | ◔ Mixed numbers | never says 5, 9 (says 7) |
| g4-divide-a-4-digit-number-by-a-1-digit-number | You Do 5 ★★★ (youdo-6) | ▭ Bar model | never says 2, 4 (says 1) |
| g4-divide-with-remainders | We Do 4 (wedo-3) | ▦ Area model | never says 3 (says 0, 1, 318) |
| g4-fraction-of-an-amount | You Do 4 ★★★ (youdo-8) | ▭ Bar model | never says 6, 7 (says 5) |
| g4-lengths-and-angles-in-shapes | Exit 2 (exit-1) | ▭ Bar model | never says 6 (says 7) |
| g4-multi-step-word-problems-divide-and-interpret-the-remainder | I Do 2 (ido-1) | ▭ Bar model | never says 7 |
| g4-multi-step-word-problems-divide-and-interpret-the-remainder | I Do 2 (ido-1) | 🍽 Equal groups | never says 7 |
| g4-multiply-a-2-digit-number-by-a-2-digit-number | You Do 3 ★★★ (youdo-6) | ▦ Area model | never says 27, 29 |
| g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30 | Exit 1 (exit-0) | ✖️ Times chart | never says 4200 (says 8) |
| g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30 | Exit 1 (exit-0) | 📏 Number line | never says 4200 (says 8) |
| g4-number-line-to-1000000 | Exit 1 (exit-0) | ▭ Bar model | never says 760000, 700000 |
| g4-numbers-to-10000 | Exit 1 (exit-0) | ▥ Place value chart | never says 200 (says 4263) |
| g4-order-and-compare-decimals-same-number-of-decimal-places | Exit 1 (exit-0) | ▥ Place value chart | never compares 0.756 and 0.719 |
| g4-order-fractions-less-than-1 | Warm-up 3 (warm-2) | ▭ Bar model | never says 7 |
| g4-percentages-as-decimals | Exit 1 (exit-0) | ▦ Decimal grid | never says 0.02 (says 0.38) |
| g4-percentages-as-decimals | Exit 1 (exit-0) | ▥ Place value chart | never says 0.02 (says 0.38) |
| g4-percentages-as-decimals | Exit 2 (exit-1) | ▦ Decimal grid | never says 9 (says 70) |
| g4-percentages-as-decimals | Exit 2 (exit-1) | ▥ Place value chart | never says 9 (says 70) |
| g4-perimeter-of-rectilinear-shapes | Exit 1 (exit-0) | ▭ Bar model | never says 32 (says 8) |
| g4-read-and-interpret-timetables | Exit 1 (exit-0) | ▦ Table | never says 50 (says 15, 20) |
| g4-round-within-100000 | Extra Practice 2 ★ (exit-1) | 📏 Number line | never says 38000 (says 38500) |
| g4-thousandths-as-fractions | Exit 1 (exit-0) | ▦ Decimal grid | never says 0.3, 0.02, 0.006 (says 0.326) |
| g4-thousandths-on-a-place-value-chart | Extra Practice 2 ★★ (youdo-8) | ▦ Decimal grid | never says 0.02 (says 0.005) |
| g4-translation | Exit 1 (exit-0) | 🗺 Grid map moves | never says 6 (says 2) |
| g4-two-way-tables | We Do 2 (wedo-1) | 📏 Number line | never says 28 (says 13) |
| g4-understand-percentages | I Do 2 (ido-1) | ▤ Fraction bars | never says 10 (says 4) |
| g4-understand-percentages | I Do 2 (ido-1) | ▦ Decimal grid | never says 10 (says 4) |
| g4-understand-percentages | Extra Practice 7 ★★★ (youdo-9) | 🟦 Fraction wall | never says 5 (says 100) |
| g4-use-known-facts-to-add-and-subtract-decimals-within-1 | Exit 1 (exit-0) | ▦ Decimal grid | never says 0.54 (says 0.89) |
| g4-use-known-facts-to-add-and-subtract-decimals-within-1 | Exit 1 (exit-0) | 📏 Number line | never says 0.54 (says 0.89) |
| g4-use-known-facts-to-add-and-subtract-decimals-within-1 | Exit 1 (exit-0) | ▭ Bar model | never says 0.89, 0.54 |
| g5-1-step-function-machines | Exit 1 (exit-0) | ⚙ Function machine | never says 100 (says 42) |
| g5-1-step-function-machines | Exit 1 (exit-0) | ⇢ Rule table | never says 100 (says 42) |
| g5-1-step-function-machines | Exit 1 (exit-0) | 📏 Number line | never says 100 (says 42) |
| g5-add-or-multiply | We Do 3 (wedo-2) | ▭ Bar model | never says 5 (says 16) |
| g5-area-and-perimeter | Exit 1 (exit-0) | 📏 Walk the edge | never says 40 (says 34) |
| g5-circles | Exit 1 (exit-0) | 📏 Ruler | never says 18 |
| g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left | Extra Practice 9 ★★★ (youdo-11) | ↔️ Place value slider | never says 4427, 7244, 2447 |
| g5-convert-customary-units-of-weight-and-capacity | Extra Practice 5 ★★★ (youdo-8) | 🍽 Equal groups | never says 1 |
| g5-convert-customary-units-of-weight-and-capacity | Extra Practice 5 ★★★ (youdo-8) | ⠿ Array | never says 1 |
| g5-decimal-and-fraction-equivalents | Extra Practice 5 ★★★ (youdo-9) | ▦ Decimal grid | never says 12, 15, 30 |
| g5-decimal-and-fraction-equivalents | Extra Practice 5 ★★★ (youdo-9) | ▤ Fraction bars | never says 12, 15, 30 |
| g5-division-using-factors | I Do 1 (ido-0) | ⠿ Array | never says 15, 5, 6 (says 1, 2, 3, 10) |
| g5-division-using-factors | I Do 1 (ido-0) | ▦ Area model | never says 15, 5, 6 (says 1, 2, 3, 10) |
| g5-division-using-factors | You Do 5 ★★ (youdo-4) | ⠿ Array | never says 675 (says 75) |
| g5-draw-pie-charts | Exit 1 (exit-0) | ↻ Turns and directions | never says 3 (says 120, 150, 90) |
| g5-draw-pie-charts | You Do 2 ★ (youdo-1) | ↻ Turns and directions | never says 3 |
| g5-draw-pie-charts | You Do 2 ★ (youdo-1) | ◠ Protractor | never says 3 |
| g5-draw-pie-charts | You Do 2 ★ (youdo-1) | ▭ Bar model | never says 3 |
| g5-end-of-year-investigation-projects | Exit 1 (exit-0) | ▭ Bar model | never says 55 (says 45) |
| g5-equivalent-fractions-decimals-and-percentages | You Do 4 ★★★ (youdo-8) | ▦ Decimal grid | never says 5, 6, 7 |
| g5-equivalent-fractions-on-a-number-line | Exit 2 (exit-1) | 📏 Compare fraction lines | never says 0.6 |
| g5-equivalent-fractions-on-a-number-line | Exit 2 (exit-1) | 🟦 Fraction wall | never says 0.6 |
| g5-equivalent-fractions-on-a-number-line | Extra Practice 4 ★★★ (youdo-7) | ▭ Bar model | never says 8, 9 (says 4, 3) |
| g5-evaluate-expressions-with-parentheses-brackets-and-braces | I Do 2 (ido-1) | ▭ Bar model | never says 8 (says 4, 12, 3) |
| g5-evaluate-expressions-with-parentheses-brackets-and-braces | You Do 6 ★★★ (youdo-6) | 🔟 Ten frame | never says 0 (says 7) |
| g5-evaluate-expressions-with-parentheses-brackets-and-braces | You Do 6 ★★★ (youdo-6) | 📏 Number line | never says 0 (says 7) |
| g5-evaluate-expressions-with-parentheses-brackets-and-braces | Extra Practice 2 ★★★ (youdo-7) | ⠿ Array | never says 26 |
| g5-evaluate-expressions-with-parentheses-brackets-and-braces | Extra Practice 2 ★★★ (youdo-7) | 🍽 Equal groups | never says 26 |
| g5-find-pairs-of-values | I Do 2 (ido-1) | 🍽 Equal groups | never says 3, 5 (says 1) |
| g5-fraction-line-plots | I Do 3 (ido-2) | ✕ Line plot | never says 1.5 (says 0.75) |
| g5-generate-two-sequences-using-two-different-rules | Exit 1 (exit-0) | 📏 Number line | never says 6, 16 (says 24) |
| g5-introduction-to-the-ratio-symbol | You Do 5 ★★★ (youdo-6) | ▪ One cube | works 1 of 3 lines |
| g5-introduction-to-the-ratio-symbol | You Do 6 ★★★ (youdo-8) | 📏 Number line | never says 6, 3, 8, 1 |
| g5-long-division-with-remainders | Exit 1 (exit-0) | ▥ Place value chart | never says 46 |
| g5-multi-step-problems | Exit 2 (exit-1) | 📏 Compare fraction lines | never says 0.9167 |
| g5-multi-step-problems | Exit 2 (exit-1) | 🟦 Fraction wall | never says 0.9167 |
| g5-multi-step-problems | You Do 8 ★★ (youdo-7) | 📏 Compare fraction lines | never says 2.125 |
| g5-multi-step-problems | You Do 8 ★★ (youdo-7) | 🟦 Fraction wall | never says 2.125 |
| g5-multi-step-problems | You Do 8 ★★ (youdo-7) | ▤ Fraction bars | never says 2.125 |
| g5-multiplication-as-scaling | Exit 1 (exit-0) | 📏 Number line | never compares 5 × 40 and 40 · 5 × 40 and 40 |
| g5-multiply-decimals-by-decimals | I Do 2 (ido-1) | ▦ Area model | never says 0.36 (says 36) |
| g5-multiply-decimals-by-decimals | You Do 4 ★★★ (youdo-6) | ▥ Place value chart | never says 0.3, 4 (says 0.8) |
| g5-negative-numbers | You Do 7 ★★★ (youdo-8) | 📏 Number line | never says 2 |
| g5-order-of-operations | You Do 3 ★★★ (youdo-6) | 📏 Number line | never says 11, 13 (says 17) |
| g5-percentage-of-an-amount-one-step | I Do 2 (ido-1) | ▭ Bar model | never says 8 (says 200) |
| g5-place-value-integers-and-decimals | Extra Practice 6 ★★★ (youdo-9) | ▦ Decimal grid | never says 35, 0 (says 1, 45) |
| g5-powers-of-10 | Extra Practice 10 ★★★ (youdo-13) | ↔️ Place value slider | never says 42, 43, 44 (says 41, 4) |
| g5-read-and-interpret-pie-charts | Exit 1 (exit-0) | ▭ Bar model | never says 0.6, 60 |
| g5-read-and-interpret-pie-charts | Exit 1 (exit-0) | ▤ Fraction bars | never says 60 (says 0.6) |
| g5-read-and-interpret-pie-charts | Exit 1 (exit-0) | ◕ Fraction circles | never says 60 (says 0.6) |
| g5-read-and-interpret-pie-charts | I Do 2 (ido-1) | ▤ Fraction bars | never says 12 (says 0.4) |
| g5-read-and-interpret-pie-charts | I Do 2 (ido-1) | ◕ Fraction circles | never says 12 (says 0.4) |
| g5-read-and-interpret-pie-charts | You Do 4 ★★ (youdo-3) | ▤ Fraction bars | never says 360 (says 0.3) |
| g5-read-and-interpret-pie-charts | You Do 4 ★★ (youdo-3) | ◕ Fraction circles | never says 360 (says 0.3) |
| g5-read-and-interpret-pie-charts | Extra Practice 4 ★★★ (youdo-7) | 🍽 Equal groups | never says 12, 18, 24, 30, 36, 2 (says 6) |
| g5-read-and-interpret-pie-charts | Extra Practice 4 ★★★ (youdo-7) | ▭ Bar model | never says 12, 18, 24, 30, 36, 2 (says 6) |
| g5-read-and-interpret-pie-charts | You Do 6 ★★★ (youdo-8) | 🟦 Fraction wall | never says 2 (says 1) |
| g5-reasoning-tasks | You Do 4 ★★★ (youdo-6) | 🔴 Counter | never says 9 (says 12) |
| g5-reasoning-tasks | You Do 4 ★★★ (youdo-6) | 📏 Number line | never says 9 (says 12) |
| g5-recipes | You Do 4 ★★★ (youdo-6) | ⠿ Array | never says 12, 16 |
| g5-recipes | You Do 4 ★★★ (youdo-6) | ▭ Bar model | never says 12, 16 |
| g5-round-any-integer | You Do 2 ★★★ (youdo-11) | 📏 Number line | never says 64999 (says 64500) |
| g5-rules-of-divisibility | We Do 4 (wedo-3) | ▦ Column method | never says 93 (says 36, 2, 3, 6) |
| g5-scale-drawing | Exit 1 (exit-0) | ⇄ Convert units | never says 18 |
| g5-scale-drawing | Exit 1 (exit-0) | 📏 Number line | never says 18 |
| g5-solve-problems-with-division | Exit 1 (exit-0) | 🍒 Part-whole model | never says 32 |
| g5-solve-ratio-problems-with-a-ratio-table | Extra Practice 6 ★★★ (youdo-7) | 🔟 Ten frame | never says 12, 18 |
| g5-substitution | I Do 2 (ido-1) | 🧮 Expression steps | never says 14 (says 19) |
| g5-the-first-quadrant | Exit 1 (exit-0) | 🗺 Grid map moves | never says (9, 4) |
| g5-the-first-quadrant | I Do 2 (ido-1) | 🗺 Grid map moves | never says (0, 8) |
| g5-translations | I Do 3 (ido-2) | 📏 Number line | never says 6 |
| g5-understand-percentages | You Do 3 ★★★ (youdo-6) | ▦ Decimal grid | never says 2, 40 (says 80) |
| g5-volume-of-composite-solids | Extra Practice 3 ★★★ (youdo-8) | ▭ Bar model | never says 16 (says 18, 30) |
| g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words | You Do 6 ★★★ (youdo-6) | 🍽 Equal groups | never says 15, 20 |
| k-1-less | Extra Practice 10 ★★★ (youdo-8) | 🔟 Ten frame | never says 8 (says 4) |
| k-1-more-1-less | You Do 4 ★★★ (youdo-11) | 🔢 Number track | never says 6, 23, 24, 32, 34, 42, 43 |
| k-20-30-40-and-50 | We Do 5 (wedo-4) | 🔟 Ten frame | never says 4 |
| k-add-and-subtract-within-5-written-vertically-column-form | Exit 1 (exit-0) | 🐸 Story mat | never says 5 (says 1) |
| k-add-and-subtract-within-5-written-vertically-column-form | Exit 1 (exit-0) | 📏 Number line | never says 5 (says 1) |
| k-add-ones-using-number-bonds | Extra Practice 7 ★★★ (youdo-6) | 🔟 Ten frame | never says 13, 12, 5 |
| k-compare-mass | Exit 1 (exit-0) | ⚖ Balance | never says 5, 3 |
| k-compare-mass | I Do 2 (ido-1) | ⚖ Balance | never says 4 (says 1) |
| k-compare-mass | You Do 5 ★★★ (youdo-9) | 📏 Number line | never says 5, 4 (says 2, 1) |
| k-count-in-5s | You Do 4 ★★★ (youdo-9) | 🔢 1 to 100 chart | never says 20 (says 10) |
| k-count-in-coins | I Do 1 (ido-0) | 📏 Number line | never says 60 (says 30) |
| k-count-objects-from-a-larger-group | You Do 2 ★★★ (youdo-10) | 🔟 Ten frame | never says 8 (says 2) |
| k-count-objects-from-a-larger-group | You Do 2 ★★★ (youdo-10) | 🔴 Counter | never says 8 (says 2) |
| k-count-within-20 | Exit 1 (exit-0) | 🔟 Ten frame | never says 18, 19 (says 17) |
| k-estimate-on-a-number-line-to-20 | Exit 1 (exit-0) | 📏 Number line | never says 15 (says 10) |
| k-find-a-half-of-a-quantity | You Do 5 ★★★ (youdo-10) | 🔴 Counter | never says 1 |
| k-introduce-parts-and-wholes | Extra Practice 3 ★★★ (youdo-6) | 🔴 Counter | never says 0, 8 |
| k-make-arrays | You Do 4 ★★★ (youdo-7) | 🔟 Ten frame | never says 4, 3, 6 |
| k-recognise-numbers-as-words | You Do 4 ★★★ (youdo-11) | 🔟 Ten frame | never says 10 (says 7) |
| k-represent-objects | You Do 4 ★★★ (youdo-11) | 🔟 Ten frame | never says 4, 9 (says 6) |
| k-subtract-ones-using-number-bonds | You Do 5 ★★★ (youdo-9) | 🔟 Ten frame | never says 0, 14, 16, 18, 5 |
| k-subtraction-finding-the-difference | Extra Practice 6 ★★★ (youdo-6) | 📏 Number line | never says 10 (says 6) |
| k-systematic-number-bonds-within-10 | You Do 3 ★★★ (youdo-6) | 🍒 Part-whole model | never says 4 (says 0) |
| k-tell-the-time-to-the-hour | Exit 1 (exit-0) | 🕒 Clock | never says 7 (says 12) |
| k-the-number-line-to-100 | I Do 3 (ido-2) | 📏 Number line | never says 10, 30, 60 |
| k-the-number-line-to-100 | I Do 3 (ido-2) | 🔢 1 to 100 chart | never says 10, 30, 60 |
| k-understand-10 | Exit 1 (exit-0) | 🔟 Ten frame | never says 8, 10 |
| k-understand-10 | Exit 1 (exit-0) | 🥢 Hundreds, tens and ones bundles | never says 8 (says 10) |
| k-understand-17-18-and-19 | You Do 4 ★★★ (youdo-11) | 🔟 Ten frame | never says 3, 1 |
| k-unitising | Extra Practice 8 ★★★ (youdo-7) | 🍽 Equal groups | never says (5, 10) |
| k-use-a-number-line-to-20 | Exit 1 (exit-0) | 📏 Number line | never says 16 (says 15) |
| k-write-number-sentences | Extra Practice 6 ★★★ (youdo-7) | 🔟 Ten frame | never says 0 (says 1, 2) |
| pk-1-less | Extra Practice 5 ★★★ (youdo-5) | 🔟 Ten frame | never says 4, 5 |
| pk-1-less | Extra Practice 5 ★★★ (youdo-5) | 🔢 Number track | never says 4, 5 |
| pk-1-more | Exit 1 (exit-0) | 🔟 Ten frame | never says 5 (says 4) |
| pk-1-more | Exit 1 (exit-0) | 🔢 Number track | never says 5 (says 4) |
| pk-1-more | Exit 1 (exit-0) | ✋ Fingers | never says 5 (says 4) |
| pk-1-more | You Do 3 ★★★ (youdo-6) | 🔟 Ten frame | never says 3, 4 (says 2) |
| pk-bonds-to-10-3-parts | Warm-up 2 (warm-1) | 🧸 Position | never says 2 |
| pk-bonds-to-10-3-parts | Warm-up 2 (warm-1) | 🧭 Position scene | never says 2 |
| pk-build-numbers-beyond-10-10-13 | You Do 3 ★★★ (youdo-6) | 🧮 Rekenrek | never says 12, 13, 3, 11, 1 |
| pk-build-numbers-beyond-10-14-20 | You Do 3 ★★★ (youdo-6) | 🔟 Ten frame | never says 4, 7, 17, 9, 19 (says 14) |
| pk-build-numbers-beyond-10-14-20 | You Do 3 ★★★ (youdo-6) | 🧮 Rekenrek | never says 4, 7, 17, 9, 19 (says 14) |
| pk-compare-circles-and-triangles | I Do 1 (ido-0) | 🔎 Shape hunt | never says 2 (says 3) |
| pk-continue-patterns-beyond-10-14-20 | Extra Practice 4 ★★★ (youdo-5) | 🔟 Ten frame | never says 3 |
| pk-even-and-odd-sharing | Extra Practice 2 ★★★ (youdo-3) | 🔴 Counter | never says 4, 6 (says 8) |
| pk-explore-even-and-odd | Extra Practice 4 ★★★ (youdo-7) | 🔴 Counter | never says 3, 5 (says 7) |
| pk-explore-even-and-odd | Extra Practice 4 ★★★ (youdo-7) | 🔟 Ten frame | never says 3, 5 (says 7) |
| pk-explore-grouping | Exit 1 (exit-0) | 🔴 Counter | never says 3 |
| pk-explore-sharing | Exit 1 (exit-0) | 🔴 Counter | never says 4 |
| pk-find-4-and-5 | Extra Practice 4 ★★★ (youdo-6) | 🔟 Ten frame | never says 5 |
| pk-find-4-and-5 | Extra Practice 4 ★★★ (youdo-6) | 🔴 Counter | never says 5 |
| pk-find-a-balance | Exit 1 (exit-0) | ⚖️ Scale | never says 3 |
| pk-find-a-balance | Exit 1 (exit-0) | ⚖️ Scale | never says 3 |
| pk-grouping | Extra Practice 2 ★★★ (youdo-3) | 🔟 Ten frame | never says 6 |
| pk-how-many-did-i-add | Extra Practice 2 ★★★ (youdo-3) | 🔴 Counter | never says 1, 3 |
| pk-how-many-did-i-take-away | Extra Practice 2 ★★★ (youdo-3) | 🔟 Ten frame | never says 5, 10, 7 |
| pk-make-arrangements-of-10 | You Do 4 ★★★ (youdo-6) | 🔴 Counter | never says 8, 9, 1 (says 2) |
| pk-make-pairs-odd-and-even | Exit 1 (exit-0) | 🔗 Match and compare | never says 8, 4 (says 5, 2, 1) |
| pk-make-pairs-odd-and-even | Extra Practice 4 ★★★ (youdo-6) | 🔴 Counter | never says 3, 4, 6 (says 8) |
| pk-make-pairs-odd-and-even | Extra Practice 4 ★★★ (youdo-6) | 🔟 Ten frame | never says 3, 4, 6 (says 8) |
