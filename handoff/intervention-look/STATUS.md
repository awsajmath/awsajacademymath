# Job 1e: Intervention pathway in the grade level look (branch `intervention-look`)

Plan: handoff/intervention-look/PLAN.md. Tim, 5 Dec: "look like the grade level pathway as much as possible", "much easier to see the organization", "the side color bar", "the smaller lesson chips", "all of the options immediately available: Sheet, Slides, Print, etc. Only thing that needs adding is the paperclips."

## What changed

- **One ladder, two places.** `lessons/intervention/pathway.js` now draws the ladder (`window.AwsajPathway.mount`) for the static strand pages (`/lessons/intervention/<strand>/`) and for the home app's Intervention pathway (index.html, `MaStrand`, which now only keeps its title line and "Open this ladder as a page"). So both look the same and Tim sees the new look wherever he opens a strand.
- **Shared CSS with the grade level.** The grade level lesson list CSS moved out of index.html (unchanged) into `home/lessonlist.css`; index.html links it, and so do the strand pages. The ladder uses the grade level's own classes: `ll-wk` (left timeline with markers), `ll-ub` (tinted card, top bar), `ll-ue` (STOP row), `ll-ls` (lesson row with the coloured side bar), `ll-lb` / `ll-b` (row buttons). `lessons/intervention/ladder.css` only adds the grade colours, the Before block, the folded grade, the paperclip and the pop-ups. `pathway.css` is now page-only (switch, nav, tiles).
- **Organization, top to bottom:** Critical path / Full chain and Open all / Close all (kept), then a **Start** marker with **1 Before the unit**: the strand assessment, Form A and Form B with Slides, Key and Key slides, and the note to alternate the forms from unit to unit. Then one section per grade, PK4 to Grade 5, each with a **grade marker** on the timeline (like the week markers) and its lesson count, a **tinted grade card** (kicker "Grade rung N of 7", Checklist chip, the grade name, the counts, **2 First day** rung pre-assessment, "More assessments"), the **lesson rows in chain order**, then **3 Last day · STOP** (rung post-assessment). The numbers follow the grade level (1 Before, 2 First day, 3 Last day).
- **Closed grades** (closed by default, remembered as before) show the card, a dashed bar "N lessons · open to see them, in order", and the STOP row, so the order and where each grade ends are visible at a glance.
- **Lesson rows** (the grade level row): title; a small line with "Unit: name", the unit code, the CCSS codes and a small Critical / Connection tag; "Builds on:" (and "Needed for:") as one small line of links; and on the same row **Sheet, Slides, Print, Group, HW** (same order and look as the grade level; HW from home/hw_index.json, "HW · coming" when there is none), then **Parts** and the **paperclip**. Side bar and card tint in the grade's colour (text colours checked at 4.5:1 or more, light and dark).
- **Parts:** in the home app it opens the home Parts dialog (unchanged). On the strand pages (no home app there) it opens a small Parts pop-up: Warm-up, Lesson, Exit ticket, Homework, Practice with Slides and Print / PDF links (the paper player for warm-up and homework papers).
- **Paperclips** (one per lesson, coral like the Weekly Pacing clip, with its count). `lessons/intervention/build_clips.js` opens the home app, finds each intervention lesson's entry in the grade level Weekly Pacing, renders that entry's own paperclip (the same `ResBadge` panel) and reads it, so every link is the pacing's link, none typed by hand. Kept: White Rose teach the lesson (video, guide, slides, PPT, the original WRM lesson), pupil practice (sheet, display, answers, true or false), instructional assistant / pre-teach, extra (transcript), White Rose teacher PD videos (block walkthrough, CPA), White Rose sign in, Twinkl, IXL skills, the MathWorksheets4Kids (WR4K) sheets with their keys (practise, prerequisite and related), and the standards (CC + EE). Left out: the READY box (presentation, student sheet, print, extra practice, already on the row) and the Tools. "TA" labels show as "instructional assistant".
- **Tools** are all recorded in `handoff/intervention-look/TOOLS.csv` (lesson id, grade, lesson, tool, source, link): **1,709 rows** for 570 lessons, 60 different tools (Toy Theater 656, White Rose digital tools 587, Polypad 309, Math Learning Center 69, MathsBot 50, Didax 38).
- Data: `lessons/intervention/clips.json` (580 lessons, 12,176 links). Rebuild after the pacing changes: serve the repo, then `NODE_PATH=$(npm root -g) node lessons/intervention/build_clips.js PORT` (it also rewrites TOOLS.csv and missing_clips.json).
- `lessons/tests/assess.js` exports its `ckBtn` (the Checklist chip) so the grade card can show it in its kicker line, as the grade level unit card does.
- build_pathways.py's page template links the two new stylesheets; the 9 static pages were rewritten from it (pathways.json untouched).
- Left as they are: the "at a glance" strips (job 4), the all-strands index page.

## Missing paperclips (94 lessons)

These intervention lessons are not in the grade level Weekly Pacing (no pacing entry opens them), so they have no paperclip links to copy. Their clip shows dashed with 0 and the tooltip "No outside resources for this lesson in the grade level Weekly Pacing yet". No links were invented. Also in `missing_clips.json`. (4 more lessons have a clip but White Rose has no file for the exact step, so their clip holds the note, Twinkl, IXL, worksheets and standards only.)

| Grade | Lesson | Strand | Folder |
|---|---|---|---|
| K | Add and subtract within 5 written vertically (column form) | Addition and Subtraction | lessons/k-add-and-subtract-within-5-written-vertically-column-form/ |
| K | Build and draw shapes | Geometry | lessons/k-build-and-draw-shapes/ |
| K | Compose shapes from smaller shapes | Geometry | lessons/k-compose-shapes-from-smaller-shapes/ |
| K | Sort 3D shapes | Geometry | lessons/k-sort-3d-shapes/ |
| K | Sort into categories, count each group and find the total | Measurement | lessons/k-sort-into-categories-count-each-group-and-find-the-total/ |
| G1 | Compose and recompose shapes | Geometry | lessons/g1-compose-and-recompose-shapes/ |
| G1 | Count on to 120 | Counting and Place Value | lessons/g1-count-on-to-120/ |
| G1 | Solve one-step word problems within 20 using bar models | Addition and Subtraction | lessons/g1-solve-one-step-word-problems-within-20-using-bar-models/ |
| G2 | Add and subtract within 100 on a number line (jumps of tens and ones) | Measurement | lessons/g2-add-and-subtract-within-100-on-a-number-line-jumps-of-tens-and-ones/ |
| G2 | Add up to four two-digit numbers | Addition and Subtraction | lessons/g2-add-up-to-four-two-digit-numbers/ |
| G2 | Compare units: inches, feet, yards and centimeters | Measurement | lessons/g2-compare-units-inches-feet-yards-and-centimetres/ |
| G2 | Doubling and halving | Multiplication and Division | lessons/g2-doubling-and-halving/ |
| G2 | Measure and estimate in inches and feet | Measurement | lessons/g2-measure-and-estimate-in-inches-and-feet/ |
| G2 | Measure lengths of a set of objects to the nearest whole unit | Measurement | lessons/g2-measure-lengths-of-a-set-of-objects-to-the-nearest-whole-unit/ |
| G2 | Odd and even numbers | Multiplication and Division | lessons/g2-odd-and-even-numbers/ |
| G2 | Partition a rectangle into rows and columns of squares | Fractions, Decimals and Percentages | lessons/g2-partition-a-rectangle-into-rows-and-columns-of-squares/ |
| G2 | Read and write numbers to 1,000 in words, numerals and expanded form | Counting and Place Value | lessons/g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form/ |
| G2 | Record the measurement data in a table | Measurement | lessons/g2-record-the-measurement-data-in-a-table/ |
| G2 | Show measurement data on a line plot | Measurement | lessons/g2-show-measurement-data-on-a-line-plot/ |
| G2 | Solve 'longer by' problems using bar models | Measurement | lessons/g2-solve-longer-by-problems-using-bar-models/ |
| G2 | Solve 'shorter by' problems using bar models | Measurement | lessons/g2-solve-shorter-by-problems-using-bar-models/ |
| G2 | Solve one-step word problems using bar models | Operations and Algebra | lessons/g2-solve-one-step-word-problems-using-bar-models/ |
| G2 | Solve two-step word problems identifying both operations | Operations and Algebra | lessons/g2-solve-two-step-word-problems-identifying-both-operations/ |
| G3 | Add two 4-digit numbers - more than one exchange | Addition and Subtraction | lessons/g3-add-two-4-digit-numbers-more-than-one-exchange/ |
| G3 | Add two 4-digit numbers - one exchange | Addition and Subtraction | lessons/g3-add-two-4-digit-numbers-one-exchange/ |
| G3 | Area as multiplication | Measurement | lessons/g3-area-as-multiplication/ |
| G3 | Build a line plot from inch measurements | Measurement | lessons/g3-build-a-line-plot-from-inch-measurements/ |
| G3 | Calculate with money (US: dollars & cents) | Measurement | lessons/g3-calculate-with-money-us-dollars-cents/ |
| G3 | Compare and order non-unit fractions | Fractions, Decimals and Percentages | lessons/g3-compare-and-order-non-unit-fractions/ |
| G3 | Convert between pounds and pence | Measurement | lessons/g3-convert-between-pounds-and-pence/ |
| G3 | Distributive and additive area | Measurement | lessons/g3-distributive-and-additive-area/ |
| G3 | Divide a 1- or 2-digit number by 100 | Fractions, Decimals and Percentages | lessons/g3-divide-a-1-or-2-digit-number-by-100/ |
| G3 | Divide a 1-digit number by 10 | Fractions, Decimals and Percentages | lessons/g3-divide-a-1-digit-number-by-10/ |
| G3 | Divide a 2-digit number by 10 | Fractions, Decimals and Percentages | lessons/g3-divide-a-2-digit-number-by-10/ |
| G3 | Estimate with money (US: dollars & cents) | Measurement | lessons/g3-estimate-with-money-us-dollars-cents/ |
| G3 | Find the rule in an input-output table | Operations and Algebra | lessons/g3-find-the-rule-in-an-input-output-table/ |
| G3 | Flexibly partition decimals | Fractions, Decimals and Percentages | lessons/g3-flexibly-partition-decimals/ |
| G3 | Fractions on a number line | Fractions, Decimals and Percentages | lessons/g3-fractions-on-a-number-line/ |
| G3 | Make a whole with hundredths | Fractions, Decimals and Percentages | lessons/g3-make-a-whole-with-hundredths/ |
| G3 | Make a whole with tenths | Fractions, Decimals and Percentages | lessons/g3-make-a-whole-with-tenths/ |
| G3 | Measure and estimate mass and liquid volume (g, kg, ml, l) | Measurement | lessons/g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l/ |
| G3 | Measure to the half and quarter inch | Measurement | lessons/g3-measure-to-the-half-and-quarter-inch/ |
| G3 | Partition decimals | Fractions, Decimals and Percentages | lessons/g3-partition-decimals/ |
| G3 | Partition shapes into equal areas | Measurement | lessons/g3-partition-shapes-into-equal-areas/ |
| G3 | Patterns on the multiplication table | Operations and Algebra | lessons/g3-patterns-on-the-multiplication-table/ |
| G3 | Pounds, tens, ones and pence (US: dollars & cents) | Measurement | lessons/g3-pounds-tens-ones-and-pence-us-dollars-cents/ |
| G3 | Properties of multiplication: commutative, identity and distributive | Operations and Algebra | lessons/g3-properties-of-multiplication-commutative-identity-and-distributive/ |
| G3 | Round to the nearest whole number | Fractions, Decimals and Percentages | lessons/g3-round-to-the-nearest-whole-number/ |
| G3 | Solve addition and subtraction word problems within 1,000 using bar models | Addition and Subtraction | lessons/g3-solve-addition-and-subtraction-word-problems-within-1000-using-bar-models/ |
| G3 | Solve problems with money (US: dollars & cents) | Measurement | lessons/g3-solve-problems-with-money-us-dollars-cents/ |
| G3 | Subtract two 4-digit numbers - one exchange | Addition and Subtraction | lessons/g3-subtract-two-4-digit-numbers-one-exchange/ |
| G3 | Two-step word problems with the four operations | Operations and Algebra | lessons/g3-two-step-word-problems-with-the-four-operations/ |
| G3 | Understand the numerators of non-unit fractions | Fractions, Decimals and Percentages | lessons/g3-understand-the-numerators-of-non-unit-fractions/ |
| G4 | Add decimals with the same number of decimal places | Fractions, Decimals and Percentages | lessons/g4-add-decimals-with-the-same-number-of-decimal-places/ |
| G4 | Add tenths and hundredths (rename tenths as hundredths) | Fractions, Decimals and Percentages | lessons/g4-add-tenths-and-hundredths-rename-tenths-as-hundredths/ |
| G4 | Angles are additive: find an unknown angle in a decomposed angle | Geometry | lessons/g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle/ |
| G4 | Customary capacity: cups, pints, quarts and gallons | Measurement | lessons/g4-customary-capacity-cups-pints-quarts-and-gallons/ |
| G4 | Customary length and weight - inches, feet, yards, ounces and pounds | Measurement | lessons/g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds/ |
| G4 | Decompose a fraction into a sum of fractions (equations and drawings) | Fractions, Decimals and Percentages | lessons/g4-decompose-a-fraction-into-a-sum-of-fractions-equations-and-drawings/ |
| G4 | Extend growing shape patterns | Operations and Algebra | lessons/g4-extend-growing-shape-patterns/ |
| G4 | Find emergent features (e.g., units digit cycle) | Operations and Algebra | lessons/g4-find-emergent-features-e-g-units-digit-cycle/ |
| G4 | Follow a given rule to extend a number pattern | Operations and Algebra | lessons/g4-follow-a-given-rule-to-extend-a-number-pattern/ |
| G4 | Line plots with fractions | Measurement | lessons/g4-line-plots-with-fractions/ |
| G4 | Measurement word problems: distance, time, mass, money and capacity | Measurement | lessons/g4-measurement-word-problems-distance-time-mass-money-and-capacity/ |
| G4 | Multi-step word problems: divide and interpret the remainder | Operations and Algebra | lessons/g4-multi-step-word-problems-divide-and-interpret-the-remainder/ |
| G4 | Multiplicative comparison word problems: how many times as many? (unknown multiplier) | Multiplication and Division | lessons/g4-multiplicative-comparison-word-problems-how-many-times-as-many-unknown-multiplier/ |
| G4 | Multiplicative comparison: times as many | Multiplication and Division | lessons/g4-multiplicative-comparison-times-as-many/ |
| G4 | Multiply and divide multiples of 10 using basic facts (e.g., 90 x 50, 300 ÷ 30) | Counting and Place Value | lessons/g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30/ |
| G4 | Order and compare decimals (same number of decimal places) | Fractions, Decimals and Percentages | lessons/g4-order-and-compare-decimals-same-number-of-decimal-places/ |
| G4 | Place value: 10 times and one tenth of a digit's value | Counting and Place Value | lessons/g4-place-value-10-times-and-one-tenth-of-a-digit-s-value/ |
| G4 | Points, lines, line segments and rays | Geometry | lessons/g4-points-lines-line-segments-and-rays/ |
| G4 | Round to 1 decimal place | Fractions, Decimals and Percentages | lessons/g4-round-to-1-decimal-place/ |
| G4 | Round to the nearest whole number | Fractions, Decimals and Percentages | lessons/g4-round-to-the-nearest-whole-number/ |
| G4 | Subtract decimals with the same number of decimal places | Fractions, Decimals and Percentages | lessons/g4-subtract-decimals-with-the-same-number-of-decimal-places/ |
| G4 | Thousandths as decimals | Fractions, Decimals and Percentages | lessons/g4-thousandths-as-decimals/ |
| G4 | Thousandths as fractions | Fractions, Decimals and Percentages | lessons/g4-thousandths-as-fractions/ |
| G4 | Thousandths on a place value chart | Fractions, Decimals and Percentages | lessons/g4-thousandths-on-a-place-value-chart/ |
| G5 | Classify two-dimensional figures in a hierarchy | Geometry | lessons/g5-classify-two-dimensional-figures-in-a-hierarchy/ |
| G5 | Compare digit values: a digit is worth 10 times the place to its right and 1/10 of the place to its left | Fractions, Decimals and Percentages | lessons/g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left/ |
| G5 | Convert customary units of length (inches, feet, yards, miles) | Measurement | lessons/g5-convert-customary-units-of-length-inches-feet-yards-miles/ |
| G5 | Divide a whole number by a unit fraction | Fractions, Decimals and Percentages | lessons/g5-divide-a-whole-number-by-a-unit-fraction/ |
| G5 | Divide by a decimal | Fractions, Decimals and Percentages | lessons/g5-divide-by-a-decimal/ |
| G5 | Evaluate expressions with parentheses, brackets and braces | Operations and Algebra | lessons/g5-evaluate-expressions-with-parentheses-brackets-and-braces/ |
| G5 | Factors | Multiplication and Division | lessons/g5-factors/ |
| G5 | Find the area of a rectangle with fractional side lengths | Fractions, Decimals and Percentages | lessons/g5-find-the-area-of-a-rectangle-with-fractional-side-lengths/ |
| G5 | Form ordered pairs from corresponding terms | Operations and Algebra | lessons/g5-form-ordered-pairs-from-corresponding-terms/ |
| G5 | Fraction line plots | Measurement | lessons/g5-fraction-line-plots/ |
| G5 | Generate two sequences using two different rules | Operations and Algebra | lessons/g5-generate-two-sequences-using-two-different-rules/ |
| G5 | Multiplication as scaling | Fractions, Decimals and Percentages | lessons/g5-multiplication-as-scaling/ |
| G5 | Multiply and divide decimals by powers of 10 written with exponents (10^1, 10^2, 10^3) and explain the pattern | Fractions, Decimals and Percentages | lessons/g5-multiply-and-divide-decimals-by-powers-of-10-written-with-exponents-10-1-10-2-10-3-and-explain-the-pattern/ |
| G5 | Multiply decimals by decimals | Fractions, Decimals and Percentages | lessons/g5-multiply-decimals-by-decimals/ |
| G5 | Read and write decimals to thousandths in word form and expanded form | Fractions, Decimals and Percentages | lessons/g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form/ |
| G5 | Volume of composite solids | Measurement | lessons/g5-volume-of-composite-solids/ |
| G5 | Write and interpret numerical expressions (words to expressions, expressions to words) | Operations and Algebra | lessons/g5-write-and-interpret-numerical-expressions-words-to-expressions-expressions-to-words/ |
Lessons listing an extra practice PDF that is not on disk (Parts shows "coming" for Practice on the strand pages, found by the new test): G3 Find the rule in an input-output table, G3 Interpret charts, G3 Multiply by 1 and 0, G4 Round to the nearest whole number, G5 Compare and order (denominator), G5 Compare and order (numerator), PK Explore simple patterns.

## Screenshots (deviceScaleFactor 2, Geometry strand, Critical path, Grade 1 open)

| | 1366 x 768 | 1920 x 1080 |
|---|---|---|
| Top of the page | before-1366x768-top.png, after-1366x768-top.png | before-1920x1080-top.png, after-1920x1080-top.png |
| Grade 1 card | before-1366x768-grade1.png, after-1366x768-grade1.png | before-1920x1080-grade1.png, after-1920x1080-grade1.png |
| Grade 1 lessons | before-1366x768-grade1-more.png, after-1366x768-grade1-more.png | before-1920x1080-grade1-more.png, after-1920x1080-grade1-more.png |

## Tests (branch merged with origin/main 6e5fdaab3; main had not moved)

| Test | Result |
|---|---|
| menus | 110 passed, 0 failed |
| lessonlist | 3057 passed, 0 failed |
| paper_player | 134 passed, 0 failed |
| papers_land | 8156 passed, 0 failed |
| home | 167 passed, 0 failed |
| guide_tabs | 660 passed, 0 failed |
| probsteps | 228 passed, 0 failed |
| fullscreen_link | 77 passed, 0 failed |
| station_timer | 87 passed, 0 failed |
| regen_buttons | 110 passed, 0 failed |
| intervention_look (new) | 79 passed, 0 failed |
| check_guide3 | 935 lessons, 21352 slides, 0 failures |
| escape_scan | 4229 pages, 0 failed |
| publish --check | OK (0.878 of 1.000 GB) |

intervention_look_test.js, on Geometry, Measurement and Operations and Algebra (Full chain, all grades open): the order (Before first, grades low to high, First day card, lessons, STOP), grade markers, side bars and tints, the button set on every row, then it clicks every link on the ladder (each resolves: the local file exists and answers 200; outside links are well-formed https), every paperclip (opens; every link resolves; no presentation, student sheet, print, extra practice or Tools; no em dash or "TA"), every Parts button (opens its 5 rows; every link resolves), the Checklist, a real Slides click (new tab on the lesson), Close all and the fold bar, wording and 44 px targets; and in the home app, the same ladder with the home Parts dialog and the paperclip.

## Questions for Tim

1. **Numbering:** the plan lists the grade card blocks as "1 First day, 2 lessons, 3 Last day". I used the grade level's numbers instead (1 Before the unit for the strand assessment, 2 First day, 3 Last day · STOP), so the two pathways read the same. Keep, or renumber?
2. **94 lessons with no paperclip** (table above): they are intervention-only lessons or titles that are not in the grade level Weekly Pacing. Should they get their own outside links (someone would have to pick them), or stay empty?
3. **White Rose sign in ("WRM LOGIN")** sits in the pacing's Tools row. I kept it in the paperclip as White Rose material; the White Rose digital tools themselves (counters, ten frame and so on) went to TOOLS.csv with the other tools. Right call?
4. **Parts on the strand pages:** the home app's Parts dialog needs the home app, so the strand pages open a simpler Parts pop-up (Slides and Print links, no one-click PDF building). Good enough, or should the strand page link back to the home app for Parts?
5. **HW** shows "HW · coming" for every lesson without a homework paper yet (for example most of Geometry), exactly as on the grade level rows.
