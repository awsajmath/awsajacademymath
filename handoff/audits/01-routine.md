# Audit 1: Lesson routine (decision 6)

Branch `audit-reports-4dec`, 4 Dec 2026. Report only: no lesson or assessment files were changed.

**Decision 6:** every lesson follows the same steps, icons and colors, with a small "you are here" step strip on each slide.

## How this was checked
- Sources: every lesson in `lessons/_kit/lessons.py` and `lessons/_kit/defs/*.py` (934 lessons load: 674 core, 260 enrichment). One def file does not load at all: `defs/g1_the_5_and_10_times_tables.py` fails an assertion ("no-pencil prompt must be one sentence", We Do 4), so its live page is a stale render and it cannot be rebuilt until that is fixed.
- Rendered pages: the section order of every `lessons/<slug>/index.html` (slides, read from `data-sec`) and `sheet.html` (the colored section bars). Grep only, no renders.
- Problem counts per section from the sources.

## Summary

| Check | Result |
|---|---|
| Slide step order, all 935 rendered lessons | Same in all: Title, Warm-up, Check, Learn, I Do, We Do, You Do, Exit |
| Extra Practice slides after Exit | 913 have them; **22 do not** |
| Sheet step order | 818 full; 110 PK4 sheets skip Learn, I Do, We Do on purpose (`sheet_skip`); **7 sheets have no I Do section** |
| Step names match decision 6 | **No, in all lessons** (template level; see Finding 1) |
| "You are here" step strip on slides | **Not built** (0 lessons). The only "you are here" is in the lesson menu (`lessons/player/nav.js`) |
| Lessons outside PK4 whose problem counts differ from the template | **166** |
| PK4 lessons that differ from the PK4 template | 8 |
| Def file that does not build | 1 (`g1_the_5_and_10_times_tables`) |

The routine is enforced by one renderer (`render_html.py`, `render_sheet2.py`), so the order is already the same everywhere. The real gaps are the **names**, the **missing step strip**, the **PK4 variant**, and a few lessons with **short sections**.

## Finding 1: step names differ from decision 6 (all lessons)

| Decision 6 wording | Slides now (`render_html.py` SEC) | Sheet now (`render_sheet2.py`) | Problem |
|---|---|---|---|
| Warm-up | Warm-up | Warm-up | OK |
| (not named) | **Check** (step 2: prerequisite check) | **Check: what do I already know?** | Decision 6 uses "Check" for the last step. The site uses it for step 2. Teachers and instructional assistants will mix them up. |
| Learn / I do | Learn, then I Do (two steps) | Learn box has no bar; I Do bar | Learn has no label on the sheet |
| We do | We Do | We Do | Capital "Do" on the site |
| You do | You Do | You Do | Capital "Do" |
| Check / exit | **Exit** (slide), "Exit ticket" (slide bar) | **Exit ticket** | Two names for one step |
| (none) | Extra Practice is tagged `You Do` and comes **after** Exit | not on the sheet | A step after the last step |

**Suggested fix (one change in the renderers, then re-render).** `handoff/DESIGN_RULES.md` (section 7, on main) names the routine **Warm-up, Learn, Practice together, On your own, Check**. Map the 7 current sections onto those 5 names:

| Now | Step name in DESIGN_RULES | Note |
|---|---|---|
| Warm-up | Warm-up | same |
| Check (prerequisite check, step 2) | **for Tim:** part of Warm-up, or its own name | "Check" is the **last** step in DESIGN_RULES, so step 2 cannot keep the name "Check". Suggest "Ready?" inside the Warm-up step. |
| Learn and I Do | Learn | I Do becomes the worked examples inside Learn |
| We Do | Practice together | |
| You Do | On your own | |
| Exit / Exit ticket | Check | one name on slides and sheets |
| Extra Practice (now tagged You Do after Exit) | optional, after Check, gray | not a second You Do |

1. Use one list of these names on slides, sheets, the group page, the player menu and the guides.
2. Add a "Learn" bar on the sheet (it is the only step with no label there).
3. Build the step strip: 5 small icons in the step colors already in `SEC`, with the current step filled. One component in `render_html.py`, so every lesson gets it on re-render.

## Finding 2: PK4 uses a different routine (110 lessons)

Every PK4 lesson has 2 Check problems, 3 or 4 We Do, 4 You Do, 1 exit ticket problem, and its sheet leaves out Learn, I Do and We Do (`sheet_skip`, "class-activity parts stay on the slides only"). This is deliberate and consistent inside PK4, so it is a second template, not 110 errors.

**Suggested fix:** keep the shorter PK4 lesson but give it the same 5 step names and the same step strip, so PK4 and K look like one routine. Ask Tim whether the PK4 sheet should show a small "We did this together" picture for Learn, I Do and We Do so the strip on the sheet matches the slides.

## Finding 3: Extra Practice missing (22 lessons)

| Grade | Lessons | Flagged | % |
|---|---|---|---|
| PK4 | 110 | 4 | 3% |
| K | 119 | 0 | 0% |
| G1 | 127 | 0 | 0% |
| G2 | 149 | 0 | 0% |
| G3 | 144 | 4 | 2% |
| G4 | 150 | 5 | 3% |
| G5 | 135 | 9 | 6% |
| **All** | **934** | **22** | **2%** |

Lessons: `pk-doubles-to-10-find-a-double`, `g5-read-and-write-numbers-to-10000000`, `g3-correspondence-problems`, `g3-find-the-rule-in-an-input-output-table`, `g4-follow-a-given-rule-to-extend-a-number-pattern`, `g5-evaluate-expressions-with-parentheses-brackets-and-braces`, `g5-introduction-to-long-division`, `g5-long-division-with-remainders`, `g4-round-to-1-decimal-place`, `g4-round-to-the-nearest-whole-number`, `g4-subtract-fractions`, `g5-compare-and-order-denominator`, `g5-compare-and-order-numerator`, `pk-find-a-balance`, `g3-convert-to-the-24-hour-clock`, `pk-explore-mapping`, `pk-manipulate-shapes`, `g3-interpret-charts`, `g4-translation-with-coordinates`, `g5-formulae`, `g5-solve-1-step-equations`, `g5-square-and-cube-numbers`.

**Suggested fix:** check each lesson's def for a missing extra-practice list and re-render; or, if they were left out on purpose (for example long-division lessons), mark them so the menu does not offer Extra Practice.

## Finding 4: sheets with no I Do section (7 lessons)

`g2-subtract-two-numbers-across-a-100` (`sheet_skip: ido`), and six K lessons whose I Do problems all have `sheet: False` (slides only): `k-addition-add-more`, `k-addition-add-together`, `k-addition-problems`, `k-fact-families-the-eight-facts`, `k-represent-objects`, `k-sort-into-categories-count-each-group-and-find-the-total`.

**Suggested fix:** keep at least one I Do problem on the sheet (the worked example the student copies from), or show the I Do bar with "Watch the teacher" so the step strip stays complete.

## Finding 5: short or long sections outside PK4

Template: 3 Check, 2 or 3 I Do, 4 We Do, 8 You Do, 2 exit ticket problems.

| Difference | PK4 | K | G1 | G2 | G3 | G4 | G5 | All |
|---|---|---|---|---|---|---|---|---|
| only 1 I Do problem | 0 | 14 | 1 | 0 | 1 | 0 | 0 | 16 |
| We Do count is not 4 | 0 | 19 | 13 | 20 | 14 | 11 | 20 | 97 |
| You Do count is not 8 | 0 | 23 | 9 | 11 | 4 | 6 | 14 | 67 |
| only 1 exit ticket problem | 0 | 2 | 1 | 1 | 0 | 1 | 1 | 6 |
| no Learn guide | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |

(PK4 counts here are only differences from the PK4 template, for example the 4 PK4 lessons with no Learn guide.)

**Why it matters:** a lesson with 1 I Do, 2 We Do or 4 to 5 You Do gives less practice of the one idea before students work alone (see Audit 2). A lesson with 1 exit ticket problem gives the teacher one data point.

**Suggested fix:** bring each lesson to the template: add the missing We Do (a partly worked problem, see Audit 2) first, then You Do. K lessons with 1 I Do (14) are the biggest group: add a second worked example.

## Counts per grade (lessons with at least one routine finding, PK4 template allowed)

| Grade | Lessons | Flagged | % |
|---|---|---|---|
| PK4 | 110 | 8 | 7% |
| K | 119 | 42 | 35% |
| G1 | 127 | 18 | 14% |
| G2 | 149 | 28 | 18% |
| G3 | 144 | 20 | 13% |
| G4 | 150 | 19 | 12% |
| G5 | 135 | 39 | 28% |
| **All** | **934** | **174** | **18%** |

| Strand | Lessons | Flagged |
|---|---|---|
| Counting and Place Value | 147 | 23 |
| Addition and Subtraction | 81 | 27 |
| Multiplication, Division, Operations | 97 | 26 |
| Fractions, Decimals and Percentages | 88 | 18 |
| Measurement | 123 | 18 |
| Geometry | 89 | 11 |
| Statistics and Data | 20 | 4 |
| Enrichment | 260 | 41 |
| Not mapped | 29 | 6 |

## Worst examples

| Strand | Grade | Lesson | Findings | Suggested fix |
|---|---|---|---|---|
| Counting and Place Value | K | `k-count-within-20` | 1 I Do; 2 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Counting and Place Value | K | `k-order-objects-and-numbers` | 3 We Do; 7 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Counting and Place Value | G4 | `g4-round-within-100000` | 3 We Do; 7 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | K | `k-find-a-part` | 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | K | `k-part-whole-model` | 1 I Do; 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | K | `k-systematic-number-bonds-within-10` | 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | K | `k-write-number-sentences` | 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | G1 | `g1-add-and-subtract-10s` | 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | G1 | `g1-add-two-2-digit-numbers-not-across-a-10` | 6 You Do; 1 exit ticket problem | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | G2 | `g2-estimate-answers` | 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Addition and Subtraction | G2 | `g2-inverse-operations` | 2 We Do; 7 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Enrichment | K | `k-count-in-coins` | 1 I Do; 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Enrichment | K | `k-make-arrays` | 3 We Do; 6 You Do; 1 exit ticket problem | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Enrichment | K | `k-related-facts` | 1 I Do; 5 You Do; 1 exit ticket problem | Bring sections to the template; add a 2nd worked example and a partly worked We Do |
| Enrichment | G1 | `g1-subtract-from-a-10` | 1 I Do; 3 We Do; 5 You Do | Bring sections to the template; add a 2nd worked example and a partly worked We Do |

## All lessons with a routine finding (Counting and Place Value first)

| Strand | Grade | Lesson | Findings |
|---|---|---|---|
| Counting and Place Value | PK4 | `pk-doubles-to-10-find-a-double` | no Extra Practice slides |
| Counting and Place Value | K | `k-count-backwards-within-10` | 3 We Do |
| Counting and Place Value | K | `k-count-objects` | 7 You Do |
| Counting and Place Value | K | `k-count-objects-from-a-larger-group` | 7 You Do |
| Counting and Place Value | K | `k-count-within-20` | 1 I Do; 2 We Do; 5 You Do |
| Counting and Place Value | K | `k-groups-of-tens-and-ones` | 6 You Do |
| Counting and Place Value | K | `k-less-than-greater-than-equal-to` | 3 We Do |
| Counting and Place Value | K | `k-order-objects-and-numbers` | 3 We Do; 7 You Do |
| Counting and Place Value | K | `k-partition-into-tens-and-ones` | 7 You Do |
| Counting and Place Value | K | `k-represent-objects` | 3 We Do |
| Counting and Place Value | K | `k-tens-to-100` | 3 We Do |
| Counting and Place Value | K | `k-the-number-line` | 3 We Do |
| Counting and Place Value | K | `k-the-number-line-to-50` | 3 We Do |
| Counting and Place Value | K | `k-understand-14-15-and-16` | 3 We Do |
| Counting and Place Value | G1 | `g1-count-objects-to-100-by-making-10s` | 3 We Do |
| Counting and Place Value | G1 | `g1-flexibly-partition-numbers-to-100` | 3 We Do |
| Counting and Place Value | G1 | `g1-use-a-place-value-chart` | 3 We Do |
| Counting and Place Value | G1 | `g1-write-numbers-to-100-in-expanded-form` | 3 We Do |
| Counting and Place Value | G2 | `g2-hundreds` | 9 You Do |
| Counting and Place Value | G2 | `g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form` | 9 You Do |
| Counting and Place Value | G4 | `g4-place-value-10-times-and-one-tenth-of-a-digit-s-value` | 10 You Do |
| Counting and Place Value | G4 | `g4-round-within-100000` | 3 We Do; 7 You Do |
| Counting and Place Value | G5 | `g5-read-and-write-numbers-to-10000000` | no Extra Practice slides |
| Addition and Subtraction | K | `k-add-or-subtract-1-or-2` | 3 We Do |
| Addition and Subtraction | K | `k-doubles` | 6 You Do |
| Addition and Subtraction | K | `k-fact-families-addition-facts` | 4 You Do |
| Addition and Subtraction | K | `k-find-a-part` | 3 We Do; 5 You Do |
| Addition and Subtraction | K | `k-introduce-parts-and-wholes` | 7 You Do |
| Addition and Subtraction | K | `k-missing-number-problems` | 5 You Do |
| Addition and Subtraction | K | `k-number-bonds-within-10` | 6 You Do |
| Addition and Subtraction | K | `k-part-whole-model` | 1 I Do; 3 We Do; 5 You Do |
| Addition and Subtraction | K | `k-subtraction-finding-the-difference` | 1 I Do |
| Addition and Subtraction | K | `k-subtraction-take-away-cross-out-how-many-left` | 6 You Do |
| Addition and Subtraction | K | `k-systematic-number-bonds-within-10` | 3 We Do; 5 You Do |
| Addition and Subtraction | K | `k-write-number-sentences` | 3 We Do; 5 You Do |
| Addition and Subtraction | G1 | `g1-add-across-a-10` | 9 You Do |
| Addition and Subtraction | G1 | `g1-add-and-subtract-10s` | 3 We Do; 5 You Do |
| Addition and Subtraction | G1 | `g1-add-by-making-10` | 3 We Do |
| Addition and Subtraction | G1 | `g1-add-two-2-digit-numbers-not-across-a-10` | 6 You Do; 1 exit ticket problem |
| Addition and Subtraction | G1 | `g1-compare-number-sentences` | 10 You Do |
| Addition and Subtraction | G1 | `g1-missing-number-problems` | 5 You Do |
| Addition and Subtraction | G1 | `g1-related-facts` | 7 You Do |
| Addition and Subtraction | G2 | `g2-add-1s-across-a-10` | 3 We Do |
| Addition and Subtraction | G2 | `g2-add-2-digit-and-3-digit-numbers` | 5 We Do |
| Addition and Subtraction | G2 | `g2-add-two-numbers-across-a-100` | 5 We Do |
| Addition and Subtraction | G2 | `g2-estimate-answers` | 3 We Do; 5 You Do |
| Addition and Subtraction | G2 | `g2-inverse-operations` | 2 We Do; 7 You Do |
| Addition and Subtraction | G2 | `g2-make-connections` | 3 We Do; 7 You Do |
| Addition and Subtraction | G2 | `g2-subtract-1s-across-a-10` | 3 We Do |
| Addition and Subtraction | G2 | `g2-subtract-two-numbers-across-a-100` | sheet skips ido |
| Multiplication, Division, Operations | PK4 | `pk-explore-grouping` | no Learn guide |
| Multiplication, Division, Operations | PK4 | `pk-explore-sharing` | no Learn guide |
| Multiplication, Division, Operations | PK4 | `pk-sharing` | no Learn guide |
| Multiplication, Division, Operations | K | `k-count-in-10s` | 1 I Do; 3 We Do |
| Multiplication, Division, Operations | K | `k-make-doubles` | 1 I Do |
| Multiplication, Division, Operations | G2 | `g2-multiply-by-4` | 6 You Do |
| Multiplication, Division, Operations | G2 | `g2-solve-two-step-word-problems-identifying-both-operations` | 6 You Do |
| Multiplication, Division, Operations | G3 | `g3-correspondence-problems` | no Extra Practice slides |
| Multiplication, Division, Operations | G3 | `g3-find-the-rule-in-an-input-output-table` | no Extra Practice slides |
| Multiplication, Division, Operations | G3 | `g3-multiply-and-divide-by-6` | 3 We Do |
| Multiplication, Division, Operations | G3 | `g3-multiply-and-divide-by-9` | 3 We Do |
| Multiplication, Division, Operations | G3 | `g3-properties-of-multiplication-commutative-identity-and-distributive` | 10 You Do |
| Multiplication, Division, Operations | G3 | `g3-two-step-word-problems-with-the-four-operations` | 1 I Do; 5 You Do |
| Multiplication, Division, Operations | G4 | `g4-follow-a-given-rule-to-extend-a-number-pattern` | no Extra Practice slides |
| Multiplication, Division, Operations | G4 | `g4-multiply-a-2-digit-number-by-a-2-digit-number` | 2 We Do |
| Multiplication, Division, Operations | G5 | `g5-consolidation-of-arithmetic` | 11 You Do |
| Multiplication, Division, Operations | G5 | `g5-evaluate-expressions-with-parentheses-brackets-and-braces` | no Extra Practice slides |
| Multiplication, Division, Operations | G5 | `g5-form-ordered-pairs-from-corresponding-terms` | 3 We Do |
| Multiplication, Division, Operations | G5 | `g5-introduction-to-long-division` | no Extra Practice slides |
| Multiplication, Division, Operations | G5 | `g5-long-division-with-remainders` | no Extra Practice slides |
| Multiplication, Division, Operations | G5 | `g5-multiply-up-to-a-4-digit-number-by-a-2-digit-number` | 3 We Do |
| Multiplication, Division, Operations | G5 | `g5-reason-from-known-facts` | 3 We Do |
| Multiplication, Division, Operations | G5 | `g5-short-division` | 3 We Do |
| Multiplication, Division, Operations | G5 | `g5-solve-multi-step-problems` | 2 We Do; 10 You Do |
| Multiplication, Division, Operations | G5 | `g5-solve-problems-with-division` | 3 We Do |
| Multiplication, Division, Operations | G5 | `g5-solve-problems-with-multiplication` | 3 We Do |
| Fractions, Decimals and Percentages | G1 | `g1-introduction-to-parts-and-whole` | 3 We Do |
| Fractions, Decimals and Percentages | G4 | `g4-equivalent-fractions-and-decimals-tenths` | 2 We Do; 7 You Do |
| Fractions, Decimals and Percentages | G4 | `g4-round-to-1-decimal-place` | no Extra Practice slides |
| Fractions, Decimals and Percentages | G4 | `g4-round-to-the-nearest-whole-number` | no Extra Practice slides |
| Fractions, Decimals and Percentages | G4 | `g4-subtract-fractions` | no Extra Practice slides |
| Fractions, Decimals and Percentages | G5 | `g5-add-and-subtract-decimals` | 3 We Do; 7 You Do |
| Fractions, Decimals and Percentages | G5 | `g5-compare-and-order-denominator` | no Extra Practice slides |
| Fractions, Decimals and Percentages | G5 | `g5-compare-and-order-numerator` | no Extra Practice slides |
| Fractions, Decimals and Percentages | G5 | `g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left` | 10 You Do |
| Fractions, Decimals and Percentages | G5 | `g5-divide-a-fraction-by-an-integer` | 3 We Do |
| Fractions, Decimals and Percentages | G5 | `g5-divide-a-whole-number-by-a-unit-fraction` | 10 You Do |
| Fractions, Decimals and Percentages | G5 | `g5-multi-step-problems` | 11 You Do |
| Fractions, Decimals and Percentages | G5 | `g5-multiplication-as-scaling` | 9 You Do |
| Fractions, Decimals and Percentages | G5 | `g5-multiply-and-divide-decimals-in-context` | 3 We Do; 7 You Do |
| Fractions, Decimals and Percentages | G5 | `g5-multiply-decimals-by-decimals` | 2 We Do; 6 You Do |
| Fractions, Decimals and Percentages | G5 | `g5-place-value-integers-and-decimals` | 3 We Do |
| Fractions, Decimals and Percentages | G5 | `g5-place-value-within-1` | 3 We Do |
| Fractions, Decimals and Percentages | G5 | `g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form` | 10 You Do |
| Measurement | PK4 | `pk-find-a-balance` | no Extra Practice slides |
| Measurement | K | `k-sort-into-categories-count-each-group-and-find-the-total` | 9 You Do |
| Measurement | G2 | `g2-add-lengths` | 3 We Do |
| Measurement | G2 | `g2-measure-and-estimate-in-inches-and-feet` | 9 You Do |
| Measurement | G2 | `g2-solve-longer-by-problems-using-bar-models` | 7 You Do |
| Measurement | G2 | `g2-subtract-money-us-dollars-cents` | 3 We Do |
| Measurement | G3 | `g3-convert-to-the-24-hour-clock` | no Extra Practice slides |
| Measurement | G3 | `g3-perimeter-of-polygons` | 3 We Do |
| Measurement | G3 | `g3-perimeter-on-a-grid` | 3 We Do |
| Measurement | G3 | `g3-pounds-tens-ones-and-pence-us-dollars-cents` | 2 We Do |
| Measurement | G4 | `g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds` | 9 You Do |
| Measurement | G4 | `g4-estimate-area` | 3 We Do |
| Measurement | G4 | `g4-estimate-capacity` | 3 We Do |
| Measurement | G4 | `g4-line-plots-with-fractions` | 9 You Do |
| Measurement | G5 | `g5-convert-customary-units-of-length-inches-feet-yards-miles` | 9 You Do |
| Measurement | G5 | `g5-imperial-measures` | 11 You Do |
| Measurement | G5 | `g5-volume-counting-cubes` | 3 We Do |
| Measurement | G5 | `g5-volume-of-a-cuboid` | 3 We Do |
| Geometry | PK4 | `pk-explore-mapping` | no Extra Practice slides |
| Geometry | PK4 | `pk-find-2-d-shapes-within-3-d-shapes-summer` | no Learn guide |
| Geometry | PK4 | `pk-manipulate-shapes` | no Extra Practice slides |
| Geometry | K | `k-recognise-and-name-2d-shapes` | 9 You Do |
| Geometry | K | `k-sort-3-d-shapes` | 1 I Do |
| Geometry | G1 | `g1-compose-and-recompose-shapes` | 5 We Do; 9 You Do |
| Geometry | G2 | `g2-right-angles` | 3 We Do |
| Geometry | G2 | `g2-turns-and-angles` | 3 We Do |
| Geometry | G4 | `g4-classify-angles` | 3 We Do; 1 exit ticket problem |
| Geometry | G5 | `g5-classify-two-dimensional-figures-in-a-hierarchy` | 9 You Do |
| Geometry | G5 | `g5-the-first-quadrant` | 9 You Do |
| Statistics and Data | G1 | `g1-draw-pictograms-1-1` | 3 We Do |
| Statistics and Data | G2 | `g2-interpret-bar-charts` | 3 We Do |
| Statistics and Data | G2 | `g2-interpret-pictograms` | 5 You Do; 1 exit ticket problem |
| Statistics and Data | G3 | `g3-interpret-charts` | no Extra Practice slides; 2 We Do |
| Enrichment | K | `k-count-in-5s` | 1 I Do |
| Enrichment | K | `k-count-in-coins` | 1 I Do; 3 We Do; 5 You Do |
| Enrichment | K | `k-find-a-half-of-a-quantity` | 1 I Do |
| Enrichment | K | `k-hours-minutes-and-seconds` | 7 You Do |
| Enrichment | K | `k-make-arrays` | 3 We Do; 6 You Do; 1 exit ticket problem |
| Enrichment | K | `k-make-equal-groups-grouping` | 1 I Do |
| Enrichment | K | `k-make-equal-groups-sharing` | 1 I Do |
| Enrichment | K | `k-recognise-a-half-of-a-quantity` | 1 I Do |
| Enrichment | K | `k-recognise-a-quarter-of-a-quantity` | 1 I Do |
| Enrichment | K | `k-recognise-a-quarter-of-an-object-or-a-shape` | 3 We Do |
| Enrichment | K | `k-recognise-coins` | 3 We Do; 5 You Do |
| Enrichment | K | `k-related-facts` | 1 I Do; 5 You Do; 1 exit ticket problem |
| Enrichment | G1 | `g1-divide-by-2` | 3 We Do |
| Enrichment | G1 | `g1-divide-by-5` | 3 We Do |
| Enrichment | G1 | `g1-subtract-a-1-digit-number-from-a-2-digit-number-across-a-10` | 2 We Do; 5 You Do |
| Enrichment | G1 | `g1-subtract-from-a-10` | 1 I Do; 3 We Do; 5 You Do |
| Enrichment | G2 | `g2-add-and-subtract-mass` | 3 We Do |
| Enrichment | G2 | `g2-compare-angles` | 3 We Do |
| Enrichment | G2 | `g2-link-multiplication-and-division` | 3 We Do |
| Enrichment | G2 | `g2-multiply-a-2-digit-number-by-a-1-digit-number-no-exchange` | 3 We Do; 7 You Do |
| Enrichment | G2 | `g2-parallel-and-perpendicular` | 3 We Do |
| Enrichment | G2 | `g2-related-calculations` | 3 We Do |
| Enrichment | G2 | `g2-the-2-4-and-8-times-tables` | 3 We Do |
| Enrichment | G2 | `g2-what-is-perimeter` | 3 We Do |
| Enrichment | G3 | `g3-add-and-subtract-1s-10s-100s-and-1000s` | 7 You Do |
| Enrichment | G3 | `g3-divide-a-3-digit-number-by-a-1-digit-number` | 3 We Do |
| Enrichment | G3 | `g3-divide-by-100` | 3 We Do |
| Enrichment | G3 | `g3-measure-in-kilometres-and-metres` | 3 We Do |
| Enrichment | G4 | `g4-cubic-centimetres` | 3 We Do |
| Enrichment | G4 | `g4-equivalent-fractions-decimals-and-percentages` | 2 We Do |
| Enrichment | G4 | `g4-multiply-a-3-digit-number-by-a-2-digit-number` | 3 We Do |
| Enrichment | G4 | `g4-square-numbers` | 3 We Do |
| Enrichment | G4 | `g4-translation-with-coordinates` | no Extra Practice slides |
| Enrichment | G5 | `g5-area-of-a-parallelogram` | 3 We Do |
| Enrichment | G5 | `g5-circles` | 3 We Do |
| Enrichment | G5 | `g5-draw-pie-charts` | 2 We Do; 1 exit ticket problem |
| Enrichment | G5 | `g5-find-pairs-of-values` | 3 We Do |
| Enrichment | G5 | `g5-formulae` | no Extra Practice slides |
| Enrichment | G5 | `g5-read-and-interpret-pie-charts` | 3 We Do |
| Enrichment | G5 | `g5-solve-1-step-equations` | no Extra Practice slides |
| Enrichment | G5 | `g5-square-and-cube-numbers` | no Extra Practice slides |
| Not mapped | G3 | `g3-compare-decimals` | 3 We Do |
| Not mapped | G3 | `g3-divide-a-1-or-2-digit-number-by-100` | 2 We Do; 7 You Do |
| Not mapped | G3 | `g3-halves-and-quarters-as-decimals` | 3 We Do |
| Not mapped | G3 | `g3-hundredths-as-fractions` | 3 We Do |
| Not mapped | G3 | `g3-order-decimals` | 3 We Do |
| Not mapped | G4 | `g4-multiply-and-divide-decimals-missing-values` | 3 We Do; 7 You Do |

## Recommended order
1. Rename the steps and add the step strip in the renderers (one change, all lessons).
2. Fix `defs/g1_the_5_and_10_times_tables.py` so it builds again.
3. Counting and Place Value (pilot): bring the K lessons with 1 I Do or 2 to 3 We Do to the template.
4. The 22 lessons with no Extra Practice and the 7 sheets with no I Do.
5. The other strands, by grade.
