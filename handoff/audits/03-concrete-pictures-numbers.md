# Audit 3: Concrete, then pictures, then numbers (decision 8)

Branch `audit-reports-4dec`, 4 Dec 2026. Report only: no lesson files were changed.

**Decision 8:** every lesson moves from concrete objects to pictures to numbers, and gives a **picture option from the start** for when the teacher has no objects, so older students can start from pictures and move to numbers.

## How this was checked (estimated, from the sources)
- 934 lessons from `lessons/_kit/lessons.py` and `defs/*.py` (`g1_the_5_and_10_times_tables` does not load and is left out).
- **Concrete step named:** the Learn guide (Introduce, Teaching point) and every I Do problem's notes and guide ("How to do it", "Teacher words") were searched for handling real things: build, cubes, counters, rods, base 10, beads, fingers, real objects, act out, coins, fold, pour, weigh and similar. Tier 2-3 and ELL notes were **not** counted (they are extra support, not the main route).
- **Picture:** every picture was sorted by what it draws: objects or counters (`obj`), base 10 or blocks (`blk`), number line (`nl`), numbers in boxes, tables or tracks (`num`), text only. Only `obj` and `blk` count as the picture stage; a number line or a number track counts as numbers. The sort reads the drawing (shapes against number labels), so a few tables drawn with icons may count as pictures.
- **Picture option:** the on-screen tools a teacher can open in I Do (`data-tools` in each problem guide) that show objects (counters, ten frame, bundles, base 10, coins, jug, fraction bar and similar).
- No renders were used. Counts are estimates; the lesson lists are for Tim to check by eye.

## Summary

| Check | Lessons flagged | What it means |
|---|---|---|
| Jump to numbers | **135** | No concrete step named AND no picture in Learn or I Do: the lesson starts with numbers |
| No picture in Learn or I Do | **163** | The Learn slide and every I Do problem show only numbers, a number line or text |
| No picture option at all | **63** | No picture in Learn or I Do and no object tool in I Do: a teacher with no objects has nothing to show |
| I Do 1 is numbers only | **284** | I Do 1 (the first worked example) has no picture, even if a later one does |
| Asks for objects, shows no picture | **142** | A Learn, I Do or We Do problem tells the teacher to use objects but the slide shows no picture of them |
| No concrete step named | **546** | The main teaching route never names real objects |

## Counts per strand

| Strand | Lessons | Jump to numbers | No picture in Learn or I Do | No picture option at all | I Do 1 is numbers only | Asks for objects, shows no picture | No concrete step named |
|---|---|---|---|---|---|---|---|
| Counting and Place Value | 147 | 12 | 19 | 13 | 31 | 30 | 64 |
| Addition and Subtraction | 81 | 12 | 13 | 11 | 19 | 17 | 30 |
| Multiplication, Division, Operations | 97 | 16 | 19 | 7 | 30 | 18 | 58 |
| Fractions, Decimals and Percentages | 88 | 19 | 21 | 6 | 36 | 10 | 73 |
| Measurement | 123 | 29 | 34 | 8 | 58 | 15 | 84 |
| Geometry | 89 | 5 | 11 | 0 | 24 | 16 | 37 |
| Statistics and Data | 20 | 4 | 4 | 3 | 8 | 1 | 14 |
| Enrichment | 260 | 33 | 37 | 11 | 72 | 34 | 166 |
| Not mapped | 29 | 5 | 5 | 4 | 6 | 1 | 20 |

## Jump to numbers: counts per grade

| Grade | Lessons | Flagged | % |
|---|---|---|---|
| PK4 | 110 | 1 | 0% |
| K | 119 | 8 | 6% |
| G1 | 127 | 8 | 6% |
| G2 | 149 | 28 | 18% |
| G3 | 144 | 28 | 19% |
| G4 | 150 | 31 | 20% |
| G5 | 135 | 31 | 22% |
| **All** | **934** | **135** | **14%** |

## No picture in Learn or I Do: counts per grade

| Grade | Lessons | Flagged | % |
|---|---|---|---|
| PK4 | 110 | 4 | 3% |
| K | 119 | 13 | 10% |
| G1 | 127 | 12 | 9% |
| G2 | 149 | 32 | 21% |
| G3 | 144 | 31 | 21% |
| G4 | 150 | 36 | 24% |
| G5 | 135 | 35 | 25% |
| **All** | **934** | **163** | **17%** |

## No picture option at all: counts per grade

| Grade | Lessons | Flagged | % |
|---|---|---|---|
| PK4 | 110 | 0 | 0% |
| K | 119 | 3 | 2% |
| G1 | 127 | 3 | 2% |
| G2 | 149 | 11 | 7% |
| G3 | 144 | 14 | 9% |
| G4 | 150 | 19 | 12% |
| G5 | 135 | 13 | 9% |
| **All** | **934** | **63** | **6%** |

## Asks for objects, shows no picture: counts per grade

| Grade | Lessons | Flagged | % |
|---|---|---|---|
| PK4 | 110 | 16 | 14% |
| K | 119 | 29 | 24% |
| G1 | 127 | 27 | 21% |
| G2 | 149 | 31 | 20% |
| G3 | 144 | 17 | 11% |
| G4 | 150 | 12 | 8% |
| G5 | 135 | 10 | 7% |
| **All** | **934** | **142** | **15%** |

## Finding 1: lessons that jump to numbers (no concrete step, no picture in Learn or I Do)

Most are number line, rounding, large-number and written-method lessons in G2 to G5. The number line is used as the first model, with nothing before it.

**Suggested fix per lesson** (last column). The general rule: I Do 1 always has a picture of objects or base 10; the notes name the concrete step ("Build 34 with rods and cubes"); a number line, chart or written method comes in I Do 2 or We Do.

| Strand | Grade | Lesson | I Do tools now | Suggested fix |
|---|---|---|---|---|
| Counting and Place Value | K | `k-estimate-on-a-number-line-to-50` | numberline, numbertrack | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | K | `k-the-number-line-to-100` | bundles, numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | K | `k-the-number-line-to-50` | hundred, numberline, numbertrack | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G2 | `g2-estimate-on-a-number-line-to-1000` | flat, numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G2 | `g2-number-line-to-1000` | numberline, pvchart | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-10` | numberline, pvchart | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-10-100-or-1000` | numberline, pvchart | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-100` | numberline, pvchart | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G4 | `g4-number-line-to-1000000` | numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G4 | `g4-round-to-the-nearest-10-100-or-1000` | numberline, pvchart | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G5 | `g5-number-line-to-10000000` | numberline, pvchart | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G5 | `g5-round-any-integer` | numberline | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Addition and Subtraction | G1 | `g1-compare-number-sentences` | barmodel, compare, tenframe | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G1 | `g1-solve-one-step-word-problems-within-20-using-bar-models` | barmodel, counters, numberline, tenframe | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G2 | `g2-estimate-answers` | column, numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Addition and Subtraction | G2 | `g2-inverse-operations` | barmodel, partwhole | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G2 | `g2-make-decisions` | barmodel, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G3 | `g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models` | barmodel, column, numberline, pvchart | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-add-whole-numbers-with-more-than-four-digits` | column, pvchart | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-compare-calculations` | barmodel, compare | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G4 | `g4-find-missing-numbers` | barmodel, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G4 | `g4-inverse-operations-addition-and-subtraction` | barmodel, column, partwhole, pvchart | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-multi-step-addition-and-subtraction-problems` | barmodel, column | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-subtract-whole-numbers-with-more-than-four-digits` | column, pvchart | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Multiplication, Division, Operations | G2 | `g2-solve-one-step-word-problems-using-bar-models` | barmodel, bundles, column, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G2 | `g2-solve-two-step-word-problems-identifying-both-operations` | barmodel, coins, column | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G3 | `g3-7-times-table-and-division-facts` | array, equalgroups, factfamily, pvchart | Start with an array or equal groups picture (counters), then the number sentence. |
| Multiplication, Division, Operations | G3 | `g3-find-the-rule-in-an-input-output-table` | multchart, numberline, ruletable | Start with a picture pattern (cubes or counters in steps) and a function machine picture, then the symbols. |
| Multiplication, Division, Operations | G3 | `g3-the-3-6-and-9-times-tables` | array, equalgroups, multchart | Start with an array or equal groups picture (counters), then the number sentence. |
| Multiplication, Division, Operations | G3 | `g3-two-step-word-problems-with-the-four-operations` | barmodel, equalgroups | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G4 | `g4-multiples-of-10-100-and-1000` | barmodel, multchart, pvchart | Start with an array or equal groups picture (counters), then the number sentence. |
| Multiplication, Division, Operations | G4 | `g4-solve-problems-with-multiplication` | barmodel, column, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G4 | `g4-solve-problems-with-multiplication-and-division` | array, barmodel, column, numberline, pvchart | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G5 | `g5-add-and-subtract-integers` | barmodel, column, pvchart | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Multiplication, Division, Operations | G5 | `g5-consolidation-of-arithmetic` | array, column, equalgroups, grid, pvchart | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G5 | `g5-introduction-to-long-division` | column, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G5 | `g5-reason-from-known-facts` | array, barmodel, pvchart | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G5 | `g5-reasoning-tasks` | barmodel, counters, decimalgrid, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G5 | `g5-solve-problems-with-division` | barmodel, column, equalgroups, multchart, partwhole | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G5 | `g5-solve-problems-with-multiplication` | barmodel, column, pvchart | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Fractions, Decimals and Percentages | G2 | `g2-partition-a-rectangle-into-rows-and-columns-of-squares` | array, grid | Start with an array or equal groups picture (counters), then the number sentence. |
| Fractions, Decimals and Percentages | G3 | `g3-equivalent-fractions-on-a-number-line` | fractionlines | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Fractions, Decimals and Percentages | G4 | `g4-find-the-whole` | barmodel, fractionbar | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Fractions, Decimals and Percentages | G4 | `g4-fraction-of-an-amount` | barmodel, fractionbar | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G4 | `g4-multiply-a-mixed-number-by-an-integer` | fractionbar, mixedfrac, partwhole | Start with an array or equal groups picture (counters), then the number sentence. |
| Fractions, Decimals and Percentages | G4 | `g4-order-and-compare-any-decimals-with-up-to-3-decimal-places` | compare, numberline, pvchart | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G4 | `g4-order-and-compare-decimals-same-number-of-decimal-places` | numberline, pvchart | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G4 | `g4-round-to-1-decimal-place` | decimalgrid, numberline, pvchart | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Fractions, Decimals and Percentages | G4 | `g4-round-to-the-nearest-whole-number` | decimalgrid, numberline, pvchart | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Fractions, Decimals and Percentages | G4 | `g4-use-fractions-as-operators` | barmodel, equalgroups | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G5 | `g5-add-and-subtract-decimals` | column, pvchart | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G5 | `g5-equivalent-fractions-on-a-number-line` | fractionbar, fractionlines, numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Fractions, Decimals and Percentages | G5 | `g5-find-the-area-of-a-rectangle-with-fractional-side-lengths` | array, fractionbar | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G5 | `g5-fraction-of-an-amount` | barmodel, column, fractionbar | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G5 | `g5-fraction-of-an-amount-find-the-whole` | barmodel, fractionbar | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G5 | `g5-multi-step-problems` | barmodel, fractionlines | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Fractions, Decimals and Percentages | G5 | `g5-multiplication-as-scaling` | array, barmodel, counters, fractionbar | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Fractions, Decimals and Percentages | G5 | `g5-multiply-fractions-by-fractions` | array, fractionbar, grid | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Fractions, Decimals and Percentages | G5 | `g5-round-decimals` | numberline, pvchart | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Measurement | K | `k-compare-volume` | jug | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | K | `k-full-and-empty` | jug | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G1 | `g1-minutes-in-an-hour` | bar, barmodel, clock, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G1 | `g1-o-clock-and-half-past` | clock | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G1 | `g1-temperature` | numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G2 | `g2-compare-lengths` | barmodel, convert, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G2 | `g2-measure-in-metres-and-centimetres` | barmodel, convert, numberline, ruler | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G2 | `g2-measure-in-millimetres` | convert, numberline, ruler | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G2 | `g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit` | numberline, ruler | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G2 | `g2-minutes-and-seconds` | barmodel, convert, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G2 | `g2-read-time-on-a-digital-clock` | clock, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G2 | `g2-show-measurement-data-on-a-line-plot` | lineplot, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G2 | `g2-solve-longer-by-problems-using-bar-models` | barmodel, column, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G3 | `g3-build-a-line-plot-from-inch-measurements` | lineplot, numberline, ruler | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G3 | `g3-calculate-the-perimeter-of-rectilinear-shapes` | barmodel, grid | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G3 | `g3-convert-from-the-24-hour-clock` | clock, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G3 | `g3-convert-to-the-24-hour-clock` | clock, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G3 | `g3-find-missing-lengths-in-rectilinear-shapes` | barmodel | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G3 | `g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l` | jug, scale | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Measurement | G3 | `g3-measure-to-the-half-and-quarter-inch` | numberline, ruler | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G3 | `g3-perimeter-of-regular-polygons` | equalgroups, shapes2d | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G4 | `g4-area-of-compound-shapes` | array, grid | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G4 | `g4-convert-between-metric-and-imperial-units` | barmodel, convert, numberline, ruler | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G4 | `g4-kilograms-and-kilometres` | barmodel, convert, pvchart | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G4 | `g4-line-plots-with-fractions` | fractionbar, lineplot, numberline | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Measurement | G4 | `g4-measurement-word-problems-distance-time-mass-money-and-capacity` | barmodel, clock, coins, column, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G4 | `g4-millimetres-and-millilitres` | convert, jug, pvchart | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Measurement | G4 | `g4-perimeter-of-polygons` | barmodel, numberline, ruler, shapes2d | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G5 | `g5-area-of-a-triangle-counting-squares` | array, fractionbar, grid | Start with an array or equal groups picture (counters), then the number sentence. |
| Geometry | PK4 | `pk-explain-shape-arrangements` | shapes2d | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Geometry | K | `k-describe-position-above-and-below` | shapes2d | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Geometry | G2 | `g2-measure-and-draw-accurately` | convert, ruler | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Geometry | G3 | `g3-polygons` | shapes2d | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Geometry | G5 | `g5-measure-and-classify-angles` | angle, barmodel, protractor | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Statistics and Data | G2 | `g2-interpret-bar-charts` | barchart, barmodel, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Statistics and Data | G3 | `g3-comparison-sum-and-difference` | bargraph, barmodel | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Statistics and Data | G5 | `g5-dual-bar-charts` | barchart, numberline, ruler | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Statistics and Data | G5 | `g5-line-graphs` | coordgrid, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | K | `k-tell-the-time-to-the-half-hour` | clock, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | K | `k-tell-the-time-to-the-hour` | clock, numbertrack | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G1 | `g1-measure-in-millilitres` | jug, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G1 | `g1-tell-time-past-the-hour` | clock, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G1 | `g1-use-lines-of-symmetry-to-complete-shapes` | geoboard, grid | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G2 | `g2-calculate-perimeter` | barmodel, convert, grid, shapes2d | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G2 | `g2-fractions-and-scales` | fractionbar, numberline | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Enrichment | G2 | `g2-fractions-on-a-number-line` | fractionbar, numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Enrichment | G2 | `g2-horizontal-and-vertical` | angle, grid, shapes2d | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G2 | `g2-measure-mass-in-kilograms-and-grams` | convert, numberline, scale | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G2 | `g2-measure-perimeter` | barmodel, ruler, shapes2d | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G2 | `g2-parallel-and-perpendicular` | angle, grid | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G2 | `g2-partition-the-whole` | barmodel, fractionbar, partwhole | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G2 | `g2-tell-the-time-to-the-minute` | barmodel, clock, numberline | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G2 | `g2-use-scales` | barmodel, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G3 | `g3-checking-strategies` | barmodel, column, money, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G3 | `g3-compare-and-order-angles` | angle | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G3 | `g3-count-beyond-1` | fractionbar, mixedfrac, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G3 | `g3-equivalent-lengths-kilometres-and-metres` | convert, numberline, pvchart | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G3 | `g3-estimate-answers` | column, numberline, pvchart | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Enrichment | G3 | `g3-identify-angles` | angle | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G3 | `g3-number-lines-with-mixed-numbers` | numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Enrichment | G4 | `g4-multiply-a-4-digit-number-by-a-2-digit-number` | column, pvchart | Start with an array or equal groups picture (counters), then the number sentence. |
| Enrichment | G4 | `g4-understand-negative-numbers` | numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G5 | `g5-angles-in-polygons` | barmodel, column, shapes2d | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G5 | `g5-area-of-a-right-angled-triangle` | array, grid | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G5 | `g5-area-of-any-triangle` | array, grid | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Enrichment | G5 | `g5-circles` | barmodel, ruler, shapes2d | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G5 | `g5-proportion-problems` | barmodel, convert, numberline, ruletable | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G5 | `g5-read-and-plot-points-in-four-quadrants` | numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G5 | `g5-reflections` | grid, numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G5 | `g5-similar-shapes` | grid, ruletable, shapes2d | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Enrichment | G5 | `g5-solve-problems-with-coordinates` | numberline | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Not mapped | G3 | `g3-round-to-the-nearest-whole-number` | numberline | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Not mapped | G3 | `g3-tenths-on-a-number-line` | numberline | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Not mapped | G4 | `g4-add-decimals-with-different-numbers-of-decimal-places` | column, pvchart | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Not mapped | G4 | `g4-add-decimals-with-the-same-number-of-decimal-places` | column, decimalgrid, pvchart | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |
| Not mapped | G4 | `g4-subtract-decimals-with-the-same-number-of-decimal-places` | column, pvchart | Start with a fraction strip or bar picture (or paper strips to fold), then the symbols. |

## Finding 2: no picture option from the start

Every lesson has on-screen tools, and most I Do problems have an object tool. So the gap is narrower than it looks: these lessons have **no picture in Learn or I Do and no object tool in I Do**. A teacher with no objects can only show numbers.

| Strand | Grade | Lesson | I Do tools now | Suggested fix |
|---|---|---|---|---|
| Counting and Place Value | K | `k-estimate-on-a-number-line-to-50` | numberline, numbertrack | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | K | `k-less-than-greater-than-equal-to` | compare, numbertrack | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | K | `k-the-number-line-to-50` | hundred, numberline, numbertrack | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G1 | `g1-10s-and-1s-on-the-number-line-to-100` | hundred, numberline, numbertrack | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G1 | `g1-estimate-numbers-on-a-number-line` | hundred, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G2 | `g2-number-line-to-1000` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-10` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-10-100-or-1000` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-100` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G4 | `g4-number-line-to-1000000` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G4 | `g4-round-to-the-nearest-10-100-or-1000` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G5 | `g5-number-line-to-10000000` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Counting and Place Value | G5 | `g5-round-any-integer` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G2 | `g2-estimate-answers` | column, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G2 | `g2-inverse-operations` | barmodel, partwhole | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G2 | `g2-make-decisions` | barmodel, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G3 | `g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models` | barmodel, column, numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G4 | `g4-add-whole-numbers-with-more-than-four-digits` | column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G4 | `g4-compare-calculations` | barmodel, compare | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G4 | `g4-find-missing-numbers` | barmodel, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G4 | `g4-inverse-operations-addition-and-subtraction` | barmodel, column, partwhole, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G4 | `g4-multi-step-addition-and-subtraction-problems` | barmodel, column | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G4 | `g4-round-to-check-answers` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Addition and Subtraction | G4 | `g4-subtract-whole-numbers-with-more-than-four-digits` | column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Multiplication, Division, Operations | G3 | `g3-find-the-rule-in-an-input-output-table` | multchart, numberline, ruletable | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Multiplication, Division, Operations | G4 | `g4-multiples-of-10-100-and-1000` | barmodel, multchart, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Multiplication, Division, Operations | G4 | `g4-multiplicative-comparison-times-as-many` | barmodel | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Multiplication, Division, Operations | G4 | `g4-solve-problems-with-multiplication` | barmodel, column, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Multiplication, Division, Operations | G5 | `g5-add-and-subtract-integers` | barmodel, column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Multiplication, Division, Operations | G5 | `g5-introduction-to-long-division` | column, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Multiplication, Division, Operations | G5 | `g5-solve-problems-with-multiplication` | barmodel, column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Fractions, Decimals and Percentages | G3 | `g3-equivalent-fractions-on-a-number-line` | fractionlines | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Fractions, Decimals and Percentages | G4 | `g4-order-and-compare-any-decimals-with-up-to-3-decimal-places` | compare, numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Fractions, Decimals and Percentages | G4 | `g4-order-and-compare-decimals-same-number-of-decimal-places` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Fractions, Decimals and Percentages | G5 | `g5-add-and-subtract-decimals` | column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Fractions, Decimals and Percentages | G5 | `g5-multi-step-problems` | barmodel, fractionlines | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Fractions, Decimals and Percentages | G5 | `g5-round-decimals` | numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G1 | `g1-temperature` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G2 | `g2-compare-lengths` | barmodel, convert, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G2 | `g2-minutes-and-seconds` | barmodel, convert, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G2 | `g2-show-measurement-data-on-a-line-plot` | lineplot, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G2 | `g2-solve-longer-by-problems-using-bar-models` | barmodel, column, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G2 | `g2-solve-shorter-by-problems-using-bar-models` | barmodel, column, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G3 | `g3-find-missing-lengths-in-rectilinear-shapes` | barmodel | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Measurement | G4 | `g4-kilograms-and-kilometres` | barmodel, convert, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Statistics and Data | G2 | `g2-interpret-bar-charts` | barchart, barmodel, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Statistics and Data | G3 | `g3-comparison-sum-and-difference` | bargraph, barmodel | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Statistics and Data | G5 | `g5-line-graphs` | coordgrid, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G2 | `g2-use-scales` | barmodel, numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G3 | `g3-equivalent-lengths-kilometres-and-metres` | convert, numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G3 | `g3-estimate-answers` | column, numberline, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G3 | `g3-estimate-on-a-number-line-to-10000` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G3 | `g3-number-lines-with-mixed-numbers` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G4 | `g4-multiply-a-4-digit-number-by-a-2-digit-number` | column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G4 | `g4-understand-negative-numbers` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G5 | `g5-find-pairs-of-values` | datatable, factorpairs, partwhole | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G5 | `g5-proportion-problems` | barmodel, convert, numberline, ruletable | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G5 | `g5-read-and-plot-points-in-four-quadrants` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Enrichment | G5 | `g5-solve-problems-with-coordinates` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Not mapped | G3 | `g3-round-to-the-nearest-whole-number` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Not mapped | G3 | `g3-tenths-on-a-number-line` | numberline | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Not mapped | G4 | `g4-add-decimals-with-different-numbers-of-decimal-places` | column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |
| Not mapped | G4 | `g4-subtract-decimals-with-the-same-number-of-decimal-places` | column, pvchart | Add an object tool to I Do (counters, bundles, ten frame, fraction bar) and draw the objects on I Do 1 |

## Finding 3: the notes ask for objects but the slide shows none

In these problems the teacher notes or guide say "Build", "Use cubes", "Use counters" and so on, but the slide has no picture of the objects. With no objects in the room, the class sees only numbers. This is the most direct "picture option" gap for decision 8.

**Suggested fix:** add a picture of the objects the notes name (the kit already has `base10`, `base10_hto`, `frames`, `packs`, `counters` and similar helpers), or a "No objects? Open the ... tool" line in the notes.

| Strand | Grade | Lesson | Problems |
|---|---|---|---|
| Counting and Place Value | PK4 | `pk-continue-patterns-beyond-10-10-13` | We Do 3 |
| Counting and Place Value | PK4 | `pk-continue-patterns-beyond-10-14-20` | We Do 4 |
| Counting and Place Value | PK4 | `pk-represent-9-and-10` | We Do 4 |
| Counting and Place Value | K | `k-1-less` | I Do 3 |
| Counting and Place Value | K | `k-1-more` | I Do 3 |
| Counting and Place Value | K | `k-1-more-1-less` | We Do 1, We Do 2 |
| Counting and Place Value | K | `k-1-more-and-1-less` | We Do 2, We Do 3, We Do 4 |
| Counting and Place Value | K | `k-count-from-20-to-50` | I Do 1, We Do 1 |
| Counting and Place Value | K | `k-count-from-50-to-100` | I Do 1, We Do 1, We Do 2, We Do 4 |
| Counting and Place Value | K | `k-count-on-from-any-number` | I Do 2, I Do 3, We Do 3 |
| Counting and Place Value | K | `k-groups-of-tens-and-ones` | We Do 4 |
| Counting and Place Value | K | `k-less-than-greater-than-equal-to` | I Do 3, We Do 2 |
| Counting and Place Value | K | `k-the-number-line` | I Do 1, We Do 3 |
| Counting and Place Value | K | `k-the-number-line-to-100` | We Do 1 |
| Counting and Place Value | K | `k-the-number-line-to-20` | I Do 1, We Do 1, We Do 2 |
| Counting and Place Value | K | `k-understand-17-18-and-19` | We Do 4 |
| Counting and Place Value | K | `k-understand-20` | We Do 1, We Do 4 |
| Counting and Place Value | K | `k-use-a-number-line-to-20` | I Do 1, We Do 2 |
| Counting and Place Value | G1 | `g1-10s-and-1s-on-the-number-line-to-100` | I Do 1 |
| Counting and Place Value | G1 | `g1-10s-on-the-number-line-to-100` | I Do 2 |
| Counting and Place Value | G1 | `g1-count-in-3s` | I Do 3 |
| Counting and Place Value | G1 | `g1-count-on-to-120` | I Do 1 |
| Counting and Place Value | G1 | `g1-estimate-numbers-on-a-number-line` | I Do 1 |
| Counting and Place Value | G1 | `g1-flexibly-partition-numbers-to-100` | We Do 3 |
| Counting and Place Value | G1 | `g1-partition-numbers-to-100` | We Do 3 |
| Counting and Place Value | G2 | `g2-hundreds` | We Do 2, We Do 4 |
| Counting and Place Value | G2 | `g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form` | We Do 1 |
| Counting and Place Value | G2 | `g2-represent-numbers-to-100` | We Do 3 |
| Counting and Place Value | G4 | `g4-numbers-to-10000` | We Do 4 |
| Counting and Place Value | G4 | `g4-numbers-to-100000` | We Do 4 |
| Addition and Subtraction | K | `k-add-and-subtract-within-5-written-vertically-column-form` | I Do 3, We Do 3 |
| Addition and Subtraction | K | `k-fact-families-the-eight-facts` | I Do 2 |
| Addition and Subtraction | K | `k-find-a-part` | We Do 2 |
| Addition and Subtraction | K | `k-number-bonds-within-10` | We Do 4 |
| Addition and Subtraction | K | `k-part-whole-model` | We Do 3 |
| Addition and Subtraction | K | `k-subtraction-find-a-part` | We Do 2, We Do 3 |
| Addition and Subtraction | G1 | `g1-add-and-subtract-1s` | We Do 2 |
| Addition and Subtraction | G1 | `g1-bonds-to-100-tens` | We Do 3 |
| Addition and Subtraction | G1 | `g1-mixed-addition-and-subtraction` | We Do 1 |
| Addition and Subtraction | G1 | `g1-related-facts` | We Do 4 |
| Addition and Subtraction | G2 | `g2-add-10s-across-a-100` | I Do 1 |
| Addition and Subtraction | G2 | `g2-add-and-subtract-1s` | We Do 2 |
| Addition and Subtraction | G2 | `g2-add-two-numbers-across-a-100` | We Do 5 |
| Addition and Subtraction | G2 | `g2-add-up-to-four-two-digit-numbers` | We Do 3 |
| Addition and Subtraction | G2 | `g2-apply-number-bonds-within-10` | We Do 1 |
| Addition and Subtraction | G2 | `g2-subtract-10s-across-a-100` | I Do 1 |
| Addition and Subtraction | G2 | `g2-subtract-a-2-digit-number-from-a-3-digit-number` | We Do 1 |
| Multiplication, Division, Operations | PK4 | `pk-play-with-and-build-doubles` | We Do 2 |
| Multiplication, Division, Operations | G2 | `g2-multiples-of-10` | I Do 3, We Do 2 |
| Multiplication, Division, Operations | G2 | `g2-multiples-of-5-and-10` | I Do 3 |
| Multiplication, Division, Operations | G2 | `g2-odd-and-even-numbers` | We Do 2, We Do 3 |
| Multiplication, Division, Operations | G2 | `g2-solve-one-step-word-problems-using-bar-models` | We Do 3 |
| Multiplication, Division, Operations | G2 | `g2-the-3-times-table` | We Do 1, We Do 4 |
| Multiplication, Division, Operations | G2 | `g2-the-4-times-table` | We Do 1 |
| Multiplication, Division, Operations | G3 | `g3-6-times-table-and-division-facts` | We Do 4 |
| Multiplication, Division, Operations | G3 | `g3-find-the-rule-in-an-input-output-table` | We Do 3 |
| Multiplication, Division, Operations | G3 | `g3-multiply-three-numbers` | I Do 2 |
| Multiplication, Division, Operations | G3 | `g3-patterns-on-the-multiplication-table` | I Do 1 |
| Multiplication, Division, Operations | G3 | `g3-use-factor-pairs` | We Do 3 |
| Multiplication, Division, Operations | G4 | `g4-multi-step-word-problems-divide-and-interpret-the-remainder` | We Do 2, We Do 3 |
| Multiplication, Division, Operations | G4 | `g4-multiples` | I Do 1 |
| Multiplication, Division, Operations | G4 | `g4-multiplicative-comparison-times-as-many` | I Do 1 |
| Multiplication, Division, Operations | G5 | `g5-add-or-multiply` | We Do 4 |
| Multiplication, Division, Operations | G5 | `g5-introduction-to-long-division` | We Do 3 |
| Multiplication, Division, Operations | G5 | `g5-rules-of-divisibility` | I Do 2 |
| Fractions, Decimals and Percentages | G1 | `g1-equal-and-unequal-parts` | We Do 1, We Do 4 |
| Fractions, Decimals and Percentages | G1 | `g1-recognise-a-half` | I Do 1, I Do 3, We Do 3 |
| Fractions, Decimals and Percentages | G2 | `g2-understand-the-whole` | I Do 3 |
| Fractions, Decimals and Percentages | G3 | `g3-equivalent-fraction-families` | We Do 2 |
| Fractions, Decimals and Percentages | G3 | `g3-equivalent-fractions-on-a-number-line` | We Do 1 |
| Fractions, Decimals and Percentages | G3 | `g3-understand-improper-fractions` | We Do 4 |
| Fractions, Decimals and Percentages | G4 | `g4-calculate-a-fraction-of-a-quantity` | I Do 3 |
| Fractions, Decimals and Percentages | G4 | `g4-convert-improper-fractions-to-mixed-numbers` | We Do 4 |
| Fractions, Decimals and Percentages | G4 | `g4-recognise-equivalent-fractions` | I Do 1 |
| Fractions, Decimals and Percentages | G5 | `g5-divide-by-a-decimal` | We Do 4 |
| Measurement | PK4 | `pk-explore-length` | I Do 1, I Do 2 |
| Measurement | PK4 | `pk-find-a-balance` | We Do 3 |
| Measurement | K | `k-compare-lengths-and-heights` | We Do 3 |
| Measurement | K | `k-months-of-the-year` | We Do 4 |
| Measurement | G1 | `g1-compare-mass` | I Do 3, We Do 4 |
| Measurement | G1 | `g1-order-lengths-and-heights` | I Do 2 |
| Measurement | G2 | `g2-compare-lengths` | We Do 3 |
| Measurement | G2 | `g2-compare-units-inches-feet-yards-and-centimetres` | I Do 3 |
| Measurement | G2 | `g2-convert-pounds-and-pence-us-dollars-cents` | We Do 1 |
| Measurement | G2 | `g2-measure-and-estimate-in-inches-and-feet` | I Do 1, I Do 2, I Do 3, We Do 3 |
| Measurement | G2 | `g2-measure-in-centimetres-and-millimetres` | I Do 3, We Do 3 |
| Measurement | G2 | `g2-solve-longer-by-problems-using-bar-models` | We Do 2 |
| Measurement | G2 | `g2-solve-shorter-by-problems-using-bar-models` | I Do 3, We Do 3 |
| Measurement | G5 | `g5-fraction-line-plots` | I Do 2, We Do 2 |
| Measurement | G5 | `g5-imperial-measures` | I Do 3 |
| Geometry | PK4 | `pk-combine-shapes-with-4-sides` | I Do 2, We Do 2 |
| Geometry | PK4 | `pk-compare-circles-and-triangles` | I Do 2 |
| Geometry | PK4 | `pk-compose-shapes` | I Do 1, We Do 3 |
| Geometry | PK4 | `pk-decompose-shapes` | We Do 2 |
| Geometry | PK4 | `pk-explain-shape-arrangements` | We Do 3 |
| Geometry | PK4 | `pk-identify-and-name-circles-and-triangles` | I Do 1 |
| Geometry | PK4 | `pk-identify-and-name-shapes-with-4-sides` | I Do 1, I Do 2, We Do 1, We Do 2, We Do 3, We Do 4 |
| Geometry | PK4 | `pk-recognise-and-name-3-d-shapes` | We Do 4 |
| Geometry | PK4 | `pk-rotate-shapes` | We Do 3 |
| Geometry | PK4 | `pk-select-shapes-for-a-purpose` | I Do 1, We Do 1 |
| Geometry | K | `k-compose-shapes-from-smaller-shapes` | We Do 4 |
| Geometry | K | `k-describe-turns` | We Do 4 |
| Geometry | G2 | `g2-make-3d-shapes` | We Do 3 |
| Geometry | G2 | `g2-recognise-and-describe-2d-shapes` | I Do 1 |
| Geometry | G4 | `g4-classify-angles` | I Do 3 |
| Geometry | G4 | `g4-lines-of-symmetry` | I Do 1, I Do 2, I Do 3, We Do 4 |
| Statistics and Data | G4 | `g4-read-and-interpret-timetables` | I Do 2, We Do 1 |
| Enrichment | K | `k-compare-any-two-numbers` | We Do 4 |
| Enrichment | K | `k-find-a-half-of-an-object-or-a-shape` | I Do 1, We Do 1, We Do 3, We Do 4 |
| Enrichment | K | `k-find-a-quarter-of-an-object-or-a-shape` | I Do 1 |
| Enrichment | K | `k-measure-length-in-centimetres` | I Do 1, I Do 2, We Do 4 |
| Enrichment | G1 | `g1-count-in-fractions-up-to-a-whole` | We Do 2 |
| Enrichment | G1 | `g1-count-money-notes-and-coins-us-dollars-cents` | We Do 2 |
| Enrichment | G1 | `g1-count-money-pence-us-dollars-cents` | We Do 3 |
| Enrichment | G1 | `g1-count-money-pounds-and-pence` | We Do 4 |
| Enrichment | G1 | `g1-draw-pictograms-2-5-and-10` | We Do 1 |
| Enrichment | G1 | `g1-four-operations-with-lengths-and-heights` | I Do 3, We Do 2, We Do 4 |
| Enrichment | G1 | `g1-lines-of-symmetry-on-shapes` | I Do 1, We Do 1, We Do 2 |
| Enrichment | G1 | `g1-recognise-the-equivalence-of-a-half-and-two-quarters` | I Do 1 |
| Enrichment | G1 | `g1-the-10-times-table` | We Do 3 |
| Enrichment | G1 | `g1-the-2-times-table` | We Do 2, We Do 4 |
| Enrichment | G1 | `g1-the-5-times-table` | We Do 4 |
| Enrichment | G1 | `g1-use-lines-of-symmetry-to-complete-shapes` | We Do 2, We Do 4 |
| Enrichment | G2 | `g2-compare-and-order-unit-fractions` | I Do 2 |
| Enrichment | G2 | `g2-equivalent-fractions-as-bar-models` | I Do 1 |
| Enrichment | G2 | `g2-non-unit-fractions-of-a-set-of-objects` | We Do 1 |
| Enrichment | G2 | `g2-related-calculations` | We Do 3 |
| Enrichment | G2 | `g2-roman-numerals-to-12` | I Do 2 |
| Enrichment | G3 | `g3-compare-numbers-to-10000` | We Do 2 |
| Enrichment | G3 | `g3-estimate-on-a-number-line-to-10000` | I Do 1 |
| Enrichment | G3 | `g3-find-1-10-100-1000-more-or-less` | We Do 4 |
| Enrichment | G3 | `g3-lines-of-symmetry` | I Do 1, I Do 2, I Do 3, We Do 4 |
| Enrichment | G3 | `g3-number-line-to-10000` | We Do 3 |
| Enrichment | G3 | `g3-order-numbers-to-10000` | We Do 1 |
| Enrichment | G3 | `g3-partition-numbers-to-10000` | We Do 2 |
| Enrichment | G3 | `g3-thousands` | We Do 1 |
| Enrichment | G4 | `g4-estimate-volume` | I Do 2, We Do 2, We Do 4 |
| Enrichment | G5 | `g5-form-equations` | We Do 3 |
| Enrichment | G5 | `g5-introduction-to-the-ratio-symbol` | We Do 3 |
| Enrichment | G5 | `g5-ratio-and-fractions` | We Do 3 |
| Enrichment | G5 | `g5-square-and-cube-numbers` | We Do 3 |
| Not mapped | G3 | `g3-hundredths-as-fractions` | We Do 3 |

## Finding 4: older students starting from pictures

Decision 8 also asks that older students can start from pictures with picture scaffolds and move to numbers. In G3 to G5, **166 of 429** lessons start I Do 1 with numbers only. Suggested fix: a small "picture first" version of I Do 1 (the same numbers drawn as base 10, a bar or an array) on the slide, and the same picture as a scaffold strip on the student sheet, so the teacher can start there and fade it.

## Worst examples (Counting and Place Value first)

| Strand | Grade | Lesson | Findings | Suggested fix |
|---|---|---|---|---|
| Counting and Place Value | K | `k-estimate-on-a-number-line-to-50` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | K | `k-less-than-greater-than-equal-to` | No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (I Do 3, We Do 2) | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Counting and Place Value | K | `k-the-number-line-to-100` | Jump to numbers; No picture in Learn or I Do; I Do 1 is numbers only; Asks for objects, shows no picture (We Do 1) | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | K | `k-the-number-line-to-50` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G1 | `g1-10s-and-1s-on-the-number-line-to-100` | No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (I Do 1) | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G1 | `g1-estimate-numbers-on-a-number-line` | No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (I Do 1) | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G2 | `g2-number-line-to-1000` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-10` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-10-100-or-1000` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G3 | `g3-round-to-the-nearest-100` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G4 | `g4-number-line-to-1000000` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G4 | `g4-round-to-the-nearest-10-100-or-1000` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Counting and Place Value | G5 | `g5-number-line-to-10000000` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Counting and Place Value | G5 | `g5-round-any-integer` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with a picture of the number built in base 10 on a number line section (for example 34 as 3 rods, 4 cubes between 30 and 40); "Which ten is closer?". Then the bare line. |
| Addition and Subtraction | G2 | `g2-estimate-answers` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Addition and Subtraction | G2 | `g2-inverse-operations` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G2 | `g2-make-decisions` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G3 | `g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-add-whole-numbers-with-more-than-four-digits` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-compare-calculations` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G4 | `g4-find-missing-numbers` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Addition and Subtraction | G4 | `g4-inverse-operations-addition-and-subtraction` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-multi-step-addition-and-subtraction-problems` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Addition and Subtraction | G4 | `g4-subtract-whole-numbers-with-more-than-four-digits` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only | Start with base 10 or a bar model picture of the same numbers, then the written method. |
| Multiplication, Division, Operations | G2 | `g2-solve-one-step-word-problems-using-bar-models` | Jump to numbers; No picture in Learn or I Do; I Do 1 is numbers only; Asks for objects, shows no picture (We Do 3) | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Multiplication, Division, Operations | G3 | `g3-find-the-rule-in-an-input-output-table` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (We Do 3) | Start with a picture pattern (cubes or counters in steps) and a function machine picture, then the symbols. |
| Multiplication, Division, Operations | G5 | `g5-introduction-to-long-division` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (We Do 3) | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |
| Fractions, Decimals and Percentages | G3 | `g3-equivalent-fractions-on-a-number-line` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (We Do 1) | Start I Do 1 with a picture: cubes or a bead string laid along the line (a "number path"), then the bare line. Add a cubes or bundles tool to I Do. |
| Measurement | G2 | `g2-compare-lengths` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (We Do 3) | Start with a picture of the real object or measuring tool (ruler, jug, scale, clock, coins), then the numbers. |
| Measurement | G2 | `g2-solve-longer-by-problems-using-bar-models` | Jump to numbers; No picture in Learn or I Do; No picture option at all; I Do 1 is numbers only; Asks for objects, shows no picture (We Do 2) | Add a picture model (base 10, counters or bar) to I Do 1 and name the concrete step in the I Do notes. |

## Recommended order
1. **Counting and Place Value** (pilot): the number line and rounding lessons in Finding 1 (K to G5), then the Finding 3 problems in PK4 to G2.
2. Add one rule to the lesson checker: I Do 1 must have an `obj` or `blk` picture, and any notes that say Build / Use cubes / Use counters must have a picture or an object tool on that slide.
3. Then the other strands, G3 to G5 first (most lessons start with numbers there).
