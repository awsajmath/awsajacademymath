# L6 scope: Make it, See it, Write it in Grade 4 and Grade 5

Scoping only, 11 Dec 2026. Nothing on the site was changed. Read from origin/main 4a33837c06, PR 31 branch claude/project-thread-j52j5e 464bf1c18a (Steps look), duet-reports cpa-audit/REPORT.md (K-3 only) and L6/SCOPE.md. Counts come from a classifier script over every problem on the slides (/tmp/g45work/cls.py, not in the repo): estimates, about plus or minus 10%, and they need a hand pass like K-3.

## Rule used (the owner, 11 Dec)
- **Make it + See it + Write it** only where objects really help: base ten blocks or place value counters for place value and multi-digit work up to 9,999 with at most about 30 pieces; area models with blocks up to about 40 pieces (14 x 21 = 15 pieces); arrays and counters to 36; fraction strips (halves to twelfths, wholes up to 6) and counters for fraction of an amount up to 30; hundred squares and decimal place value counters up to hundredths; tiles and cubes for area, perimeter and volume up to about 40 squares or cubes; protractor, paper corners, straws, geostrips, folding and nets for measuring, drawing, classifying and symmetry.
- **See it + Write it**: big numbers, thousandths, number line position, rounding, negatives, angle and length calculations from given values, unit conversions, time, money word problems, coordinates, statistics, algebra, ratio and proportion beyond 30 objects.
- **Neither (Write it only)**: pure fact recall (single facts such as 7 x 8 or 20 / 5), all in Warm-up and Check boxes (decision 3).

## Counts (all problems on the slides; today 3,029 of 3,585 G4 and 2,747 of 3,212 G5 have a Steps button, the rest get Steps in L5)
| Domain (lessons G4 / G5) | G4 Make+See+Write | G4 See+Write | G4 neither | G5 Make+See+Write | G5 See+Write | G5 neither |
|---|---|---|---|---|---|---|
| Place value, rounding, negatives (20 / 8) | 100 | 378 | 24 | 59 | 140 | 5 |
| Addition and subtraction (8 / 6) | 65 | 117 | 10 | 77 | 60 | 9 |
| Multiplication and division, factors, primes (26 / 17) | 333 | 243 | 42 | 211 | 175 | 19 |
| Fractions (25 / 17) | 345 | 217 | 34 | 211 | 174 | 20 |
| Decimals and percentages (25 / 19) | 336 | 217 | 27 | 196 | 227 | 17 |
| Shape and angles (13 / 13) | 209 | 89 | 12 | 145 | 152 | 14 |
| Position and direction (5 / 6) | 5 | 109 | 6 | 3 | 132 | 7 |
| Measurement: area, perimeter, volume, units, time (20 / 18) | 184 | 263 | 29 | 161 | 241 | 27 |
| Statistics (5 / 7) | 10 | 104 | 5 | 8 | 144 | 9 |
| Algebra, patterns, ratio, mixed problems (3 / 24) | 25 | 44 | 3 | 125 | 417 | 27 |
| **Total (150 / 135 lessons)** | **1,612 (45%)** | **1,781 (50%)** | **192 (5%)** | **1,196 (37%)** | **1,862 (58%)** | **154 (5%)** |

- Warm-up and Check items are counted by their own content (a fraction warm-up in a geometry lesson counts as fractions). The 1,612 and 1,196 Make it problems run full Make it only on I Do and the first We Do (276 G4, 184 G5); later problems show the one-line "Make it if you need to"; the exit ticket pill applies on 128 G4 and 100 G5 exit items.
- Lessons with no Make it at all: 11 in G4 (coordinates, statistics, conversions), 17 in G5.
- By pathway unit, G4 Fractions A (G4.NF.1) and Decimals (G4.NF.3) are mostly Make it; G4.G.2, G4.MD.2, G5.G.2, G5.MD.3, G5.OA.2 almost all See it. Off-pathway lessons (730 G4 and 877 G5 problems) are counted by domain.

## Manipulatives per domain (from the card's concrete lines on the Make it problems)
| Domain | Make it materials (printable first, per D0 "assume a teacher has nothing") |
|---|---|
| Place value, add and subtract | place value counters (1 to 1,000) on a Th H T O chart; base ten rods and flats up to 999 |
| Multiplication and division | counters in arrays and equal groups; base ten flats, rods and cubes in an area model on squared paper; cube towers for times as many |
| Factors, multiples, primes, squares, cubes | counters in rectangles (to 36); interlocking cubes (2 x 2 x 2, 3 x 3 x 3) |
| Fractions | fraction strips (2, 3, 4, 5, 6, 8, 10, 12), paper folding, counters on plates for fraction of an amount |
| Decimals and percentages | hundred squares (decimal grids), place value counters 1, 0.1, 0.01, paper strips folded in tenths, play money |
| Shape and angles | protractor, paper right angle corner, geostrips or straws with fasteners, paper shapes to fold, nets to cut and fold, geoboard |
| Area, perimeter, volume | square tiles, cm grid paper, string, centimeter cubes |

## Support text to lift (exists for every G4 and G5 problem)
- Every one of the 3,585 G4 and 3,212 G5 problems has the "Concrete/visual access" card (`details.gsupport` in `window.LESSON.guideSlides`, built by `lessons/_kit/lessons.py` `_gd(support=...)`), with "Concrete (hands-on)", "Visual" and "Teacher words" parts. In G3 to G5 it sits under More help (`nav.js` `supportItems`), not with each problem.
- Make it lines come from "Concrete (hands-on)", See it lines from "Visual", Write it stays the existing "How to do it" list (Steps) word for word, as in K-3. Example used in the mockup: G4 area model, slide 9: "Mark a rectangle 14 squares across and 21 down ... count each part with base 10 flats, rods and cubes."
- Needs the same edit pass as K-3 (D0 step 3) before the lift: 270 G4 and 180 G5 concrete lines use numbers above 9,999 (for example "6 groups of 1,207" in counters); about 100 per grade ask for a floor number line; the first concrete tool is a picture tool (number line, bar model, table) in 829 G4 and 356 G5 problems; 20 G4 and 37 G5 lessons (471 and 877 problems) have no tool button. On See+Write problems the concrete line is dropped, not lifted.

## Effort (estimates, unsure; after the K-3 shared build and the D0 card edit pass)
| Part | Work | Effort |
|---|---|---|
| Flow list per problem | run and hand-check the classifier, the owner scans the See+Write and Write-only lists per grade | 1 day |
| G4 | 3,585 problems: trim 1,612 Make it lines, write See it lines for 1,781 (most cards have one), fix big-number and floor-line concrete lines, tool buttons for 20 lessons | 3 days |
| G5 | 3,212 problems: fewer Make it lines (1,196), more See+Write (algebra, ratio, statistics); tool buttons for 37 lessons | 3 days |
| Checks | Steps guard (no answer before Write it), 12-problem random check per grade before and after | 0.5 day |
| Total | | about 7.5 days, then the owner checks each grade |

## Mockups (approved look from q/steps-make-see-write.webp, Steps on PR 31)
- `g45/G4-make-see-write.webp`: G4 area model 14 x 21, slide 9, I Do 3: Make it (2 flats, 9 rods, 4 cubes, to scale), See it (grid), Write it (294).
- `g45/G5-see-write.webp`: G5 1,207 x 36, slide 7, I Do 1: no Make it; See it (area model, 30 and 6 to scale), Write it (column method, 43,452).

## Decisions for the owner
1. **Size limit for blocks and counters.** A: base ten blocks only, up to 999 (57 G4 and 40 G5 Make it problems move to See it). B: up to 9,999 and about 30 pieces with place value counters (used for the counts). C: any size with place value counters. Suggested: B.
2. **What a See+Write problem shows in place of Make it.** A: nothing, the list starts at See it (as in the G5 mockup). B: a grey line "No Make it: numbers too big for blocks". C: "Make a smaller one" (for example build 12 x 3 first). Suggested: A, same as K-3 visual-only problems.
3. **Fact recall in Warm-up and Check (192 G4, 154 G5).** A: Write it only, with the array or multiplication chart still on the tool button. B: keep a See it picture (array) so every demonstration has a visual, as in K-3. C: See it only on Check, Write it only on Warm-up. Suggested: A (fluency practice; a picture step slows it down).
4. **Geometry objects.** A: Make it for measuring, drawing, classifying, folding and nets; See it for angle and length calculations from given values (used for the counts: 209 G4 and 145 G5 Make it). B: all geometry See it (paper and protractor stay on the tool button). C: A plus Make it for measuring with rulers and jugs in units lessons. Suggested: A.
