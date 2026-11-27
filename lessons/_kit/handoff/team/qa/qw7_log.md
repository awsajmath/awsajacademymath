# QA wave 3 (qw7: PK, K, G4, G5) — combined log, 27 Nov (QA3 review + 26 Nov additions)

Scope: qw7_scope.txt, 238 lessons: 9 full review (never reviewed), 131 additions-only (reviewed before 26 Nov in qa1/qa2), 98 r7-additions-only (in r7_fail_ids.txt: 26 Nov additions only, no layout changes).
Logged: 238 of 238. Not logged: none. Lessons missing a support card or warm4_guides after the run: none.
TOTAL reviewed=238 found=599 fixed=587

Notes for the lead: G4_Multiples lives in lessons.py (G4 dict); only its data was edited (b20). Batch logs list check_layout FAILs left on r7 lessons (same as before edit) and Needs shared fix items (player tool kinds, nav.js step-string split, _tgaps exit_swap, _yb13 slash fractions, exit_plan, _pk_b8 SETS).

Per-batch COUNTS:
- b00_log.md: COUNTS reviewed=11 found=52 fixed=51 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=6, teacher-notes=1, omission=1, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=3, support=11, practice-level=24, tools=6
- b01_log.md: COUNTS reviewed=11 found=37 fixed=36 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=5, other=1 (not fixed: percent lesson, off the calendar), support=11, practice-level=8, tools=10
- b02_log.md: COUNTS reviewed=12 found=45 fixed=44 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=3, teacher-notes=1, omission=0, fraction-slash=1, money=0, layout-overflow=0, layout-fill=0, layout-pages=1 (not fixed), work-area=0, ccss-test-type=0, spelling-style=0, repeat=11, other=0, support=12, practice-level=11, tools=5
- b03_log.md: COUNTS reviewed=11 found=55 fixed=53 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=9, teacher-notes=0, omission=0, fraction-slash=2, money=0, layout-overflow=2 (not fixed, r7), layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=12, other=2, support=11, practice-level=7, tools=10
- b04_log.md: COUNTS reviewed=12 found=47 fixed=41 by type: math=1, wording-sped-ell=5, practice-level=17, tools=6, support=12, other=6 (not fixed: off-calendar G5/G6 content, decimals owner), picture-mismatch=0, count-mismatch=0, unanswerable=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0
- b05_log.md: COUNTS reviewed=12 found=29 fixed=29 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=1, omission=0, fraction-slash=1, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=3, other=0, support=12, practice-level=10, tools=2
- b06_log.md: COUNTS reviewed=12 found=60 fixed=60 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=5, teacher-notes=1, omission=1, fraction-slash=3, money=0, layout-overflow=1, layout-fill=0, layout-pages=0, work-area=1, ccss-test-type=0, spelling-style=1, repeat=6, other=0, support=12, practice-level=18, tools=11
- b07_log.md: COUNTS reviewed=13 found=45 fixed=45 by type: math=1, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=2, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=3, other=0, support=13, practice-level=14, tools=10
- b08_log.md: COUNTS reviewed=11 found=19 fixed=19 by type: support=11, tools=6, practice-level=1, teacher-notes=1, math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0
- b09_log.md: COUNTS reviewed=11 found=25 fixed=24 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=2 (1 not fixed: r7 warm strands), support=11, practice-level=5, tools=7
- b10_log.md: COUNTS reviewed=11 found=34 fixed=34 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=1, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=1, support=11, practice-level=0, tools=21
- b11_log.md: COUNTS reviewed=12 found=7 fixed=7 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=1, support=12, practice-level=1, tools=3
- b12_log.md: COUNTS reviewed=12 found=24 fixed=24 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=1, tools=11
- b13_log.md: COUNTS reviewed=12 found=21 fixed=21 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=0, tools=9
- b14_log.md: COUNTS reviewed=12 found=21 fixed=21 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=1, other=0, support=12, practice-level=0, tools=6
- b15_log.md: COUNTS reviewed=13 found=22 fixed=22 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=13, practice-level=0, tools=9
- b16_log.md: COUNTS reviewed=12 found=10 fixed=10 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=1, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=0, tools=7
- b17_log.md: COUNTS reviewed=12 found=21 fixed=21 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=0, tools=9
- b18_log.md: COUNTS reviewed=12 found=10 fixed=10 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=2, support=12, practice-level=0, tools=7
- b19_log.md: COUNTS reviewed=13 found=10 fixed=10 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=3, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=1, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=1, support=13, practice-level=1, tools=3
- b20_log.md: COUNTS reviewed=1 found=5 fixed=5 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=1, practice-level=4, tools=0

Per-batch logs (concatenated below).

---
# b00_log.md
# qw7 b00 log

## G4_3D_shapes
- r7 baseline check_layout: 1 FAIL (p4 We Do 3 picture 42% of cell height; round 7 owns layout, unchanged)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (shapes3d with faces/edges/vertices shown, nets, faces2d; multchart, angle, fractionlines/fractionbar, column)
- [practice-level] warm-up box 1: 7 × 12 -> 7 × 8 (times tables to 10 × 10)
- [practice-level] warm-up box 3: 7/10 + 20/100 (G4 skill) -> compare 1/3 and 1/5 (G3 unit fractions); strands/warm notes updated
- [practice-level] warm-up box 4: 4,560 + 2,380 -> 456 + 238 (3-digit)
- audit 0 missing, check_layout 1 FAIL (same as before the edit: r7 layout)

## G4_Add_decimals_with_the_same_number_of_decimal_places
- r7 baseline check_layout: 0 FAIL
- [other] You Do ★★ 5: 3.102 + 5.876 (thousandths, not G4 CCSS; DECIMALS.md) -> 3.14 + 5.78 = 8.92; note, tools and guide "skip" line updated
- [practice-level] warm-up box 2: 0.8 + 0.5 (today's skill, decimals) -> 632 − 258 = 374 (G3 3-digit subtraction)
- [practice-level] warm-up box 3: round 6.7 to the nearest whole (5.NBT.A.4) -> round 367 to the nearest 10 (G3); strands and warm notes updated
- [tools] You Do ★★ 4 and ★★★ 7 had a generic grid tool -> column method pre-loaded (6.37 + 6.26; 9.3 + 9.3, 18.6 + 9.0)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (pvchart O t h digits, column a/b, decimalgrid shaded/shaded2, coins, numberline)
- [other] lesson-level note for the lead / dc1: decimal addition is 5.NBT.B.7 (not G4 CCSS); this lesson stays G4 by WRM, now tenths and hundredths only
- audit 0 missing, check_layout 0 FAIL

## G4_Add_fractions_within_1
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 4: 1,425 × 4 (G4, and a second "Multiply" strand) -> 524 − 187 = 337 (G3 subtraction, own strand); warm_guide and guide strands updated
- [support] support cards on 20 problems + 4 warm4_guides (helper notes are plain _gd strings, so the card is appended in the def); tools preloaded (fractionlines with the problem's dens and marks, fractionbar den/shaded, array, column, counters)
- [omission] no Extra Practice pages -> not fixed: r7 lesson (round 7 owns moving problems to Extra Practice)
- audit 0 missing, check_layout 0 FAIL

## G4_Add_tenths_and_hundredths
- [practice-level] warm-up box 3: 1,236 × 4 (G4; a second "Multiply" strand) -> 476 + 358 = 834 (G3 addition)
- [practice-level] warm-up box 4: 2/5 of 30 (non-unit fraction of an amount, G4) -> 1/5 of 30 = 6 (G3 unit fraction); picture changed from 5 ringed groups of 6 (would give the answer away) to 30 counters; warm_guide and guide Warm-up strands updated
- [tools] every problem's tool was a generic {"k": "decimalgrid"} -> pre-loaded with the problem's tenths (shaded = 10 × tenths) and hundredths (shaded2), show hidden; plus a fraction bar of 100
- [support] support cards on 20 problems (base 10 pieces on a hundred flat; hundred grid shading, own numbers) + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Add_to_a_mixed_number
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 4: 4,005 − 1,238 (4-digit, G4) -> 605 − 238 = 367 (G3, exchange across a 0); warm_guide and guide strands updated
- [support] support cards on 20 problems (fraction strips: wholes with wholes, parts with parts, own numbers; bars; crossing a whole) + 4 warm4_guides; tools preloaded (mixedfrac with the total, fractionbar den/shaded/bars, fractionlines, multchart, ruletable, column)
- audit 0 missing, check_layout 0 FAIL

## G4_Add_two_mixed_numbers
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 4: 36 × 24 (2-digit × 2-digit, G4; a second "Multiply" strand) -> 547 + 286 = 833 (G3 addition); warm_guide and guide strands updated
- [support] support cards on 20 problems (fraction strips: wholes, then parts, swap a full set of parts for a new whole; bars) + 4 warm4_guides; tools preloaded (mixedfrac/improper with the problem's numbers, fractionbar den/shaded/bars, array, barmodel, ruler, column)
- audit 0 missing, check_layout 0 FAIL

## G4_Angles_are_additive
- [practice-level] warm-up box 2: 5/6 − 2/6 (G4 4.NF.B.3) -> 1/2 = ?/4 (G3 equivalent fractions)
- [practice-level] warm-up box 3: 3,456 + 2,789 (4-digit) -> 456 + 278 = 734
- [practice-level] warm-up box 4: 0.45 = ?/100 (decimals, G4 content as practice) -> minutes from 3:35 to 4:10 = 35 (G3 time); guide Warm-up and warm_guide strands updated
- [tools] every angle tool was {"k": "angle", "deg": whole} only -> deg + split with the problem's parts; bar model with whole/parts/answer in °; prereq 45 + 30 got a number line with its jumps
- [support] support cards on 20 problems (paper angle pieces at one vertex, square corner card; part-whole bar model, own numbers) + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Area_of_compound_shapes
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 1: 8 × 12 -> 8 × 7 (times tables to 10 × 10)
- [practice-level] warm-up box 3: 5/10 + 27/100 (G4) -> compare 2/8 and 5/8 (G3); warm notes and guide strands updated
- [other] ccss was empty -> "4.MD.A.3"
- [support] support cards on 20 problems (cut grid-paper shapes along the split, tiles minus the cut-out; colored rectangles, own lengths) + 4 warm4_guides; tools preloaded (array per rectangle, grid sized to the shape, barmodel for missing lengths, multchart, shapes2d, fractionlines, ruler)
- all answers recomputed from the shape coordinates: correct
- audit 0 missing, check_layout 0 FAIL

## G4_Calculate_a_fraction_of_a_quantity
- full review: pages and slides looked at; every answer recomputed (all correct); no CCSS test types listed for this id in gaps_by_lesson.md
- [practice-level] warm-up box 2: 2/9 × 4 (4.NF.B.4: today's own cluster) -> round 482 to the nearest 100 (G3)
- [practice-level] warm-up box 3: 3/8 + 4/8 (G4) -> perimeter of a 5 cm by 3 cm rectangle (G3)
- [practice-level] warm-up box 4: 4,236 + 1,857 -> 426 + 357 = 783; warm notes updated
- [wording-sped-ell] stem/rule/tells "Divide by the bottom, multiply by the top" and other "bottom"/"top" alone (fixed math words: avoid after G3) -> "denominator" / "numerator" (stem, guide, learn, 8 notes)
- [wording-sped-ell] Noor ★★★: "She spends... she" (guessed pronoun) -> "Noor spends ... Noor"; teacher frame and point too
- [wording-sped-ell] You Do ★ 3 prompt "Find the unit fraction." (misleading) -> "Find 1/5 of 35."
- [wording-sped-ell] exit 2 "Explain." with no place to explain -> "Circle. Then find 3/5 of 15."
- [teacher-notes] 11 points were only calculations -> say WHY (the denominator cuts the amount into equal parts, the numerator counts parts taken)
- [tools] barmodel share tools had no each/answer -> each "?" + answer; prereq 6 × 4 tool was a grid -> array 6 by 4 + multchart
- [support] support cards on 20 problems (counters shared into cups, lift n cups; bar in d parts, own numbers) + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Common_multiples
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 2: 4,800 ÷ 10 (G4) -> round 638 to the nearest 10 (G3)
- [practice-level] warm-up box 3: 1,347 + 2,586 (4-digit) -> 347 + 586 = 933
- [tools] no problem had a tools row -> every problem now has tools pre-loaded (hundred square with multiples and window, number line with jumps of the other number, multchart columns, clock 8:00 to 8:30, March calendar)
- [support] support cards on 20 problems (cube towers of each number in 2 colors, end to end; hundred square shade/ring, own numbers) + 4 warm4_guides; notes are plain _gd strings, so the tools row and card are added around them in the def
- all answers recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G4_Convert_between_metric_and_imperial_units
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 3: 5/10 + 5/10 + 5/10 (G4) -> compare 1/4 and 1/6 (G3)
- [practice-level] warm-up box 4: 25 × 4 (a second "Multiplication" strand) -> 700 − 365 = 335 (G3 subtraction); warm notes and guide strands updated
- [wording-sped-ell] I Do 3 "Find his height", You Do ★★★ 8 "Find his height" (guessed pronouns) -> "Omar's height", "Ali's height"
- [tools] prereq A number line used keys min/max (not in TOOLS_SPEC) -> from/to, step 0.5, jumps of 2.5
- [support] support cards on 20 problems (ruler with inch and cm edges, fact cards, foot rulers end to end; double number line, bar model, own numbers) + 4 warm4_guides; tools preloaded (convert pair/factor/rows, ruler start/end, numberline in 2.2s / 1.6s / 2.5s, barmodel)
- decimals: tenths only (2.5, 2.2, 1.6), allowed in G4 measurement (4.MD.A.2)
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- none from these lessons. Note for the lead: defs/g4_multiplicative_comparison_times_as_many.py (not in b00) was skipped on import at times during this run (NameError gd / COL), probably mid-edit by another reviewer.

COUNTS reviewed=11 found=52 fixed=51 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=6, teacher-notes=1, omission=1, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=3, support=11, practice-level=24, tools=6

---
# b01_log.md
# qw7 b01 log

## G4_Convert_mixed_numbers_to_improper_fractions
- mode r7-additions-only; check_layout before edit: 1 FAIL (p1 grid Check B, round 7 owns layout); no layout changes made
- [practice-level] warm4 box 3: "25 students, 4 at each table, how many tables" (remainder interpretation, G4 4.OA.A.3) -> "24 students, 4 at each table" (6 tables, G3 division); answer and slide in step
- [wording-sped-ell] wedo[2] watch "Multiply the wholes by the bottom number" -> "by the denominator"; check C ELL frame "The top is bigger" -> "The numerator is greater" (fixed math words: no top/bottom after G3)
- [tools] wedo[3] mixedfrac 10 5/6 and youdo[7] mixedfrac 88/5 (the tool shows up to 6 wholes) -> equal bar 10 × 6 sixths and group bar 85 ÷ 5
- [teacher-notes] guide Warm-up Rotate line order (multiply, divide, patterns, place value) -> warm4 order (multiply, patterns, divide, place value)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (mixedfrac with each mixed number, fraction bars with the den and total parts, arrays 5 × 6 / 9 × 8, group bar 85 ÷ 5 and 24 ÷ 4, number line 7, 11, 15 jumps +4, pvchart 345,020)
- answers recomputed while writing cards (6; 30; 7/2; 6/2; 7/3; 25/6; 29/8; 13/4; 14/5; 65/6; 11/4; 19/8; 17/5; 10/3; 17/7 18/7; 23; No 43/8; 8/5 23/5 17; 9/4; 31/6): correct
- audit 0 missing, check_layout 1 FAIL (same as before: p1 grid Check B)

## G4_Convert_units_of_length
- mode r7-additions-only; check_layout before edit: 0 FAIL; no layout changes made
- [practice-level] warm4 box 4: 3,708 + 2,594 (4-digit addition, G4) -> 508 + 294 = 802 (3-digit with 2 exchanges, G3); calc label and guide Rotate line in step
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (cm rulers at each length, convert tables m-cm / cm-mm / m-mm / km-m with the problem's rows, equal / group / part-whole bars with the lengths, pvchart 3.5 / 16.5 / 52,000, decimal grid 6 tenths and 63 hundredths, column 508 + 294)
- answers recomputed while writing cards (70; 600; 1,000; 74 mm; 600 cm; 4 m; 80 mm, 3 m 50 cm; 500 cm, 9 m; b; False 4.5; 90; 700; 60; 350; T F T; 150 cm, 1,800 mm, 2 m; 155 cm; 1,000; 1,650; 52): correct. Decimals only tenths (4.MD.A.2 measures): OK
- audit 0 missing, check_layout 0 FAIL

## G4_Customary_capacity
- mode additions-only
- [tools] every convert tool was the bare {"k": "convert"} and the jug tool bare (opened on defaults, not the problem) -> convert gal-qt / qt-pt / pt-c rows with each problem's numbers, quart-cups (factor 4) and gallon-pints (factor 8) tables, rule table × 4 with outputs, equal bars (3 × 2 pints, 5 × 4 quarts ...), jug at 2 / 4 cups, plain jugs for "holds more"
- [practice-level] warm4 box 3: 6,405 − 2,738 (4-digit subtraction, G4) -> 605 − 238 = 367 (3-digit with exchange across 0, G3); when tag "earlier grade"
- [support] support cards on 20 problems + 4 warm4_guides (finish() notes rebuilt as NOTES dict, then tools + support added before finish); tools preloaded
- answers recomputed while writing cards (20; 60; gallon; 4; 12, 16; 6; 2; 6, 10; 8; No 6; 2; 8; 4, 8; 20; 4; 10 pints; 8; 4; 12; 8, 12): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Customary_length_and_weight
- mode r7-additions-only; check_layout before edit: 3 FAIL (p4 You Do 2 yard bars center/overflow, round 7 owns layout); no layout changes made
- [repeat] exit 1 "best estimate for the mass of a laptop" repeated exit 2 (tgaps exit_swap added the same laptop item in 4-choice format) -> exit 1 "Circle the best estimate for the height of a classroom door" (a) 7 inches b) 7 feet c) 7 yards d) 7 miles; b), same 4-choice format and size); its note rebuilt; guide Exit line updated
- [practice-level] warm4 box 4: 3/5 + 4/5 (adding fractions, G4 4.NF.B.3) -> compare 3/5 ○ 4/5 (same denominator, G3 3.NF.A.3d); answer "<"
- [tools] generic {"k": "ruler"} and {"k": "scale"} (opened on defaults) -> ruler 0 to 12 in; dial scales at 5 oz / 3 lb / 4 lb; added convert tables ft-in / yd-ft / lb-oz with each problem's rows to every problem
- [support] support cards on 20 problems + 4 warm4_guides (finish() notes rebuilt as NOTES, support added before finish; exit 2 tgaps item and new exit 1 cards appended); tools preloaded
- answers recomputed while writing cards (36; 32; 12; 36 48; 32; 6 15; 5 ounces; 48; 6 12 18; >; 24; 6; 64; 60 72 84; 96 112; <; 80; 54; 96 120; 7 feet; 4 pounds): correct
- audit 0 missing, check_layout 3 FAIL (same as before: p4 You Do 2 yard bars)

## G4_Divide_and_interpret_the_remainder
- mode r7-additions-only; check_layout before edit: 1 FAIL (p2 space I Do 1, round 7 owns layout); no layout changes made
- [tools] no problem had a tools row -> every problem now opens tools pre-loaded: equal groups with total, group size and remainder (26 ÷ 4 r 2, 32 ÷ 6 r 2 ...), group bars, short division 130 ÷ 40 / 92 ÷ 6 / 51 ÷ 6, equal bars for step 1 of the 2-step items (3 × 15, 4 × 23, 5 × 10, 3 × 25, 4 × 12), mixed-number circles 2 1/2 and 3 1/2 for the share-it items
- [support] support cards on 20 problems + 4 warm4_guides (act it out with counters in cups, draw the rings, read the question again, pick the card); tools preloaded
- [practice-level] warm-up checked: 56 ÷ 7, factor of 42, 3,405, 47 + 38 = 50 + ? (G3 level operations): no change
- answers recomputed while writing cards (3 r 2; 4 r 5; 1/4; 7; 5; 2; 2 1/2; 4; 7; 16; 3; 6; 1; 3 1/2; 8; 6; No 8; 3 and 15; 9; 9): correct
- audit 0 missing, check_layout 1 FAIL (same as before: p2 space I Do 1)

## G4_Divide_by_10_100_and_1000
- mode r7-additions-only; check_layout before edit: 0 FAIL; no layout changes made
- [repeat] warm4 box 2: 24 × 100 (multiply by 100: the inverse of today's skill, same cluster 4.NBT.A.1) -> "Round 46 to the nearest 10." (50, rounding, earlier grade); warm_guide and guide Rotate strands updated
- [tools] youdo[6]/[7] convert tools used a non-spec field ("from g to kg, value 8000") -> convert kg-g rows [1, 8] and m-cm rows [1, 9] + pvchart 8,000 / 900
- [support] support cards on 20 problems + 4 warm4_guides (counters slide right 1, 2 or 3 columns; arrows on a drawn chart; never "take off a zero"); tools preloaded (pvchart with the number and the answer, bundles, kg-g / m-cm tables, group bars 8,000 ÷ 1,000 and 900 ÷ 100, money QR 5, 5, 1, 1)
- answers recomputed while writing cards (6; 10; 50; 24; 38; 15; 70; No 50; 230; 26; 500 50 5; 36; 32 32 32; False 40; 600 ÷ 10, 6,000 ÷ 100, 60,000 ÷ 1,000; 8 kg; 9 m; 47; 450): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Equivalent_fractions_and_decimals_tenths
- mode r7-additions-only; check_layout before edit: 0 FAIL; no layout changes made (same box sizes)
- [repeat] exit 2 "1 4/10 as a decimal" repeated I Do 3 (1 4/10 = 1.4, taught on the slides) -> 2 7/10 = 2.7; exit note (point, watch, tools) and guide Exit line updated
- [practice-level] warm4 box 2: 4 × 1/5 (fraction × whole, G4 4.NF.B.4) -> "Circle the greater fraction: 1/3 or 1/5" (unit fractions, G3); box 3: 216 × 3 (3-digit × 1-digit, G4) -> 46 × 3 = 138; box 4: 2,418 + 1,365 (4-digit, G4) -> 418 + 365 = 783; guide Rotate line updated
- [tools] exit 1 and exit 2 had no tools -> fraction bar 3 tenths / 27 tenths on 3 bars + pvchart O.t 0.3 / 2.7
- [support] support cards on 16 problems (2 I Do, 2 We Do, 7 You Do after the def's own pops) + 4 warm4_guides; fractions written in words (the def's finish() turns notes into words); tools preloaded (fraction bars, tenths number lines with the marks, ten frame 3, decimal grids 70 / 7, pvchart O.t)
- answers recomputed while writing cards (1; 4/10; 6; 7/10 0.7; 1 4/10 1.4; 3/10 0.3; 6/10; 5/10 0.5; 0.3 0.9; 2.3 2 3/10, 2.8 2 8/10; 7/10 and 7 tenths; T T F; 7/10 m 0.7 m; No; 0.3; 2.7): correct. Decimals tenths only: OK
- audit 0 missing, check_layout 0 FAIL

## G4_Equivalent_fractions_decimals_and_percentages
- mode r7-additions-only; check_layout before edit: 0 FAIL; no layout changes made
- [other] the whole lesson is percentages (6.RP.A.3c, G6): per qa/DECIMALS_CHANGES.md it is off the G4 calendar (file kept, not linked). Percent content inside the lesson kept (removing it would delete the lesson); flagged for the lead. -> not fixed: lesson-level decision already made by dc1
- [practice-level] warm4 box 2: 40% as a decimal (percent in the warm-up, G6) -> perimeter of a square with sides of 5 cm (20 cm, G3); box 4: 4,352 − 1,728 (4-digit, G4) -> 452 − 178 = 274 (G3); guide Rotate line updated
- [repeat] exit 1 second part 3/5 = 0.6 = 60% repeated I Do 2 (3/5 = 60/100 = 0.6 = 60%) -> 9/10 = 0.9 = 90%; exit note and guide Exit line updated
- [tools] exit 1 and exit 2 had no tools -> fraction bar quarters + decimal grid 90; decimal grids 30 and 25
- [support] support cards on 17 problems + 4 warm4_guides (color a paper hundred square down the columns, 100% strips in fifths / quarters / tenths); tools preloaded
- answers recomputed while writing cards (0.3; 20/100; 30%; 16/100 0.16 16%; 60/100 0.6 60%; 75/100 0.75 75%; 25%; 45/100 0.45 45%; 50% 70% 9/100; matches; c) 0.8; 0.75 75% 75/100; F T T; 10%; No 0.25; 0.25 25% 0.9 90%; 3/10): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Equivalent_to_a_non_unit_fraction
- mode r7-additions-only; check_layout before edit: 0 FAIL; no layout changes made
- [practice-level] warm4 box 2: "27 children, 4 in a car, cars needed" (remainder interpretation, G4 4.OA.A.3) -> 28 children (28 ÷ 4 = 7, G3); warm guide Rotate line in step
- [tools] no problem had a tools row -> every problem opens pre-loaded: fraction lines with the two denominators and the mark (dens up to 12; a fraction bar in the bigger den when it is over 12), number lines in sixths / fifteenths with the "?" mark, multiplication chart columns for the multiplier
- [support] support cards on 20 problems + 4 warm4_guides (fold a strip, fold each part again, count the colored small parts; fraction wall rows); tools preloaded
- answers recomputed while writing cards (3/5 5/6; 2; 9 5; 4/8; 4/6; 9/15; 4/10; 9/12; 6/7; 6/14 30/48; 6/9; 8/10; 6/15; × 3 12/21; 12/15 21/27; 8/14 12/21 16/28; 12/18 2/3; No 10/35; 6/8 20/45; No): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Estimate_capacity
- mode r7-additions-only; check_layout before edit: 0 FAIL; no layout changes made
- [repeat] exit 2 "A jug is half full with 200 mL inside. Estimate its capacity." repeated I Do 1 (half full, 200 mL -> 400 mL) and You Do 8 (Tiny: jug half full with 200 mL) -> "A bottle is a quarter full with 150 mL inside" (600 mL); exit note and guide Exit line updated
- [tools] exit 1 and exit 2 had no tools -> jug 500 of 1,000 mL; jug 150 of 600 mL + share bar 600 ÷ 4; check A convert l-ml given rows
- [support] support cards on 18 problems + 4 warm4_guides (pour water: fill to half / a quarter, pour the same amount again until full; split the drawn container into equal parts); tools preloaded (jugs at each volume and capacity, share bars, part-whole bar 1,000 − 600, convert l-ml, gal-qt, km-m)
- [practice-level] warm-up checked: 9 × 6, 3 gallons, 2 km, area 6 × 4 (no operation above G3): no change
- answers recomputed while writing cards (1,000; 500; 1,000; 400; 1,000 = 1 L; 400; True; 5 mL; 600; 600 1,000; 10 L; 1 L; F T T; spoon cup bucket; 600 400; 200 400; 1,000; 600): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Find_missing_numbers
- mode r7-additions-only; check_layout before edit: 1 FAIL (p1 overflow Check A, round 7 owns layout); no layout changes made
- [practice-level] warm4 box 4: 96 ÷ 4 (2-digit ÷ 1-digit beyond the tables, G4 4.NBT.B.6) -> 36 ÷ 4 = 9 (G3 table fact)
- [tools] no problem had a tools row -> every problem opens pre-loaded: part-whole bars with the whole, the known part and the answer (same total), open number lines with both numbers and their same-way jumps (same difference), compare bars, column 1,000 − 473
- [support] support cards on 20 problems + 4 warm4_guides (cube towers: move cubes from one tower to the other for a total; slide a paper gap along a number line for a difference); tools preloaded
- answers recomputed while writing cards (40; 20; 527; 3,156 2,431 2,431; 75; 53; 79; 70; 564; No 75; 46; 31; 40; 788; 876; 5,020; False; 46; 271; 512): correct
- audit 0 missing, check_layout 1 FAIL (same as before: p1 overflow Check A)

## Needs shared fix
- none for the renderer. Note for the lead: G4_Equivalent_fractions_decimals_and_percentages is a whole percentage lesson (6.RP.A.3c); dc1 already took it off the G4 calendar (file kept, not linked); its % content was left as is.
- Tool limits met while preloading (worked around in the defs, no shared change needed unless wanted): fractionlines takes dens up to 12 (fraction bar used for 14ths to 35ths); mixedfrac shows up to 6 wholes (bar models used for 10 5/6 and 88/5).

COUNTS reviewed=11 found=37 fixed=36 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=5, other=1 (not fixed: percent lesson, off the calendar), support=11, practice-level=8, tools=10

---
# b02_log.md
# qw7 b02 log

## G4_Find_the_whole
- mode r7-additions-only; check_layout before edit: 0 FAIL (2 WARN)
- [repeat] exit[0] "1/3 of a number is 8" repeated We Do 1 -> "1/5 of a number is 9" (45); exit note and guide Exit line updated
- [repeat] warm4 box 2: "2/3 of 18" (fraction of an amount = what today builds on, same as Check C) -> "From 3:15 to 3:45 is ___ minutes." (30, time); guide Rotate line and warm tier2 updated
- [practice-level] warm4 box 3: 3,047 + 2,865 (G4) -> 347 + 286 = 633 (G3)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (bar models "equal" with each problem's parts and 1 part, fraction bars with the denominator and shaded parts, arrays, share bars, clock 3:15 to 3:45, column 347 + 286); problems that had no Tools row (You Do 7, exit) now get the card's tools
- answers all recomputed (30; 10; 5; 20; 3, 15; 24; 10, 40; No 70; 4,500; 30; 15, 45; 56; 54; T F T; 400; A; 1,500 and 900; 45; 4, 28): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Fraction_of_an_amount
- mode r7-additions-only; check_layout before edit: 0 FAIL
- [repeat] warm4 box 2: "3 × 2/5" (fraction × whole number, today's CCSS cluster 4.NF.B) -> "A square has sides of 5 cm. Find the perimeter." (20 cm, measurement); guide Rotate line and warm tier2 updated
- [practice-level] warm4 box 3: 4,526 − 1,318 (G4) -> 526 − 318 = 208 (G3)
- [tools] You Do 5 (True/False rows) generic multchart col 4 -> 3 share bars loaded with 33 ÷ 3, 25 ÷ 5, 76 ÷ 4
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (share bars with each amount and denominator, fraction bars with the shaded parts, arrays, grid/ruler for the perimeter, column 526 − 318, hundred square multiples of 6, QR notes for QR 240)
- answers all recomputed (7; 21; 4; 7; 21; 9, 18; 12, 36; No 8; 20; 7; 12; 15; 40; T F T; 55; 2 thirds of 30; QR 150; 8, 32; True): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Inverse_operations_add_sub
- mode r7-additions-only; check_layout before edit: 0 FAIL (8 WARN)
- [fraction-slash] warm4 box 2 "1/3 = ___/12" (the "___/12" printed with a slash) -> box replaced (see next line)
- [practice-level] warm4 box 1: 12 × 6 (past 10 × 10) -> 7 × 6 = 42; box 2: equivalent fractions to twelfths (G4) -> perimeter of a 6 cm by 4 cm rectangle (20 cm, G3); box 3: round 58,617 to the nearest 1,000 (G4, and rounding is today's Check A/B) -> "What time is 25 minutes after 2:40?" (3:05, time); guide Rotate line and warm tier2 updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (bar models and part-whole models with each problem's whole and parts, place value charts with the whole, column method with the problem's numbers, number lines 6,200 to 6,300 / in 1,000s, clock 2:40 to 3:05, arrays for 7 × 6 and factors of 18)
- answers all recomputed (6,200; 10,000; 300; 9,251 2,417 6,834; 1,641 + 5,484; 5,273 2,085; 5,485; 1,039 − 719 and 1,039 − 320; 1,350 4,253; 2,420; 1,740 + 2,356; 3,000 1,800; 3,500; 4,835; 7,658 + 1,053 = 8,711; 6,050; 2,910; 3,150; 3,864 − 2,518 = 1,346; 10,735): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Kilograms_and_kilometres
- mode r7-additions-only; check_layout before edit: no FAIL line (baseline run printed no FAIL)
- [repeat] warm4 box 3: "Order 0.4, 0.35, 0.5" (decimals, the same strand as box 2) -> "How many right angles does a rectangle have?" (4, shapes); guide Rotate line and warm tier2 updated
- [practice-level] warm4 box 4: 5,204 − 1,867 (G4) -> 504 − 167 = 337 (G3, exchange across a 0)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (convert kg-g / km-m with each problem's rows, place value charts with the gram or meter amount, bar models 2 kg 300 g / 4,750 g / 2,000 − 750 / half of 1,000 g, scale dial at 5 kg, number lines 2,500 to 3,000 g and 0 to 1 kg, decimal grid 45 hundredths, rectangle angles, column 504 − 167)
- answers all recomputed (6,000; 4; 100; 4,000 g; 7 km; 2,300 g; 3,000 8,000 5; 9,000 12; 3 kg; False; 6,000; 4; 15,000; F T T; 5 kg; 4 kg 750 g; 2,000 1,250; 500 g; 5,000 g; 3 km): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Line_plots_with_fractions
- mode additions-only
- [practice-level] warm4 box 3: 4,302 − 1,856 (G4) -> 402 − 156 = 246 (G3); box 4: 2/5 of 35 (non-unit fraction of an amount, G4) -> 1/5 of 35 = 7 (unit fraction); warm Rotate lines updated
- [tools] 9 generic {"k": "lineplot"} tools (Check B, I Do 1, We Do 1, You Do 1, 2, 4, 7, 8, exit 1) -> line plots loaded with each problem's scale (from/to/den), data and title
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (line plots with each data set, number lines in halves/quarters/eighths marking the shortest and longest, jumps of 3/8 and 2/8 for the totals, fraction bars, multchart 72 ÷ 8, decimal grid 3 tenths, column 402 − 156, share bar 35 ÷ 5); problems with no Tools row (We Do 3, 4) now get the card's tools
- answers all recomputed (5/8; 3; 4/8; plot; 5/8; 9/8 = 1 1/8; plot; 1 2/4; 4; No 4/8; 3; plot; 4/8; plot; 8/8 = 1; 1 2/4; 24/8 = 3; 14/8 = 1 6/8; 7/8 and 3/8; plot; 4/8): correct. Teacher notes' a/b fractions render stacked (checked in index.html).
- audit 0 missing, check_layout 0 FAIL

## G4_Measure_angles_up_to_180
- mode r7-additions-only; check_layout before edit (pre-qw7 def, commit ab2b6b4b): 1 FAIL (p5 space You Do 7 picture 43% of cell height); after: the same 1 FAIL, not worse (round 7 owns layout)
- [repeat] warm4 box 2: "Is the angle acute or obtuse?" (today's CCSS cluster 4.MD.C and Check A) -> "What time is 30 minutes after 4:45?" (5:15, time); guide Rotate line and warm tier2 updated
- [practice-level] warm4 box 4: 4,000 − 1,250 (G4) -> 400 − 125 = 275 (G3)
- [tools] Check C numberline used keys min/max (not in TOOLS_SPEC: opened with defaults) -> from 100 to 150 step 10 with marks 110, 120, 130
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (protractor and angle maker at each problem's degrees, number line 100 to 150, clock 4:45 to 5:15, decimal grids 0.45 / 0.5, column 400 − 125)
- answers all recomputed (B; 90; 140; 70; 125; No 150; 45; 110; 140; 135; 60; 30; obtuse; 135; 85; a 35; 75; A and C; 55; 120): correct
- audit 0 missing, check_layout 1 FAIL (pre-existing, see above)

## G4_Measurement_word_problems
- mode additions-only
- [repeat] You Do: the CCSS test gap item "6 books ... 12 pounds ... ounces" was in the def twice (You Do 7 and a second copy inserted as You Do 8 by the tgaps branch) -> second copy removed; You Do back to 8 items
- [practice-level] warm4 box 2: 2/8 + 5/8 (adding fractions, G4) -> "Round 467 to the nearest 10." (470, rounding, G3); box 3: 1,000 − 365 (4-digit) -> 500 − 365 = 135 (G3); guide Rotate line and warm strands updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (bar models part-whole / equal / group with each problem's amounts and units, clocks and time lines with the problem's times, Qatari money with the prices, measuring jug at 1,000 / 2,000 mL, scale dials, convert kg-g / h-min / lb-oz, fraction bar and number line for 3/4 + 3/4, column 500 − 365, number line 460 to 470, array 7 by 4)
- answers all recomputed (1,000; 60; 825; 1,300 m; 5:45 p.m.; QR 6.75; 1,250 g; 8; QR 6.25; 180; 50 km; 600 g; 600 mL; 35; QR 7.50; 6/4; 2 and 32; QR 13 and QR 7; 400 mL; 6:55 a.m.): correct. Pages looked at.
- audit 0 missing, check_layout 0 FAIL

## G4_Mental_strategies
- mode r7-additions-only; check_layout before edit: 0 FAIL (6 WARN)
- [practice-level] warm-up checked: 9 × 8, place value of 7 in 47,215, 1 km = 1,000 m, area 6 by 3 (no G4 operations): no change
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (number lines with the big jump and the adjusting jump for each round-and-adjust item, place value charts with each number, part-whole models, ten frames 9 and 7 / 8 and 4, column method 3,425 + 2,316 / 6,254 − 2,138 / 2,456 + 1,378, QR bar for 5,300 − 1,999, arrays, convert km-m); You Do order after the def's reorder kept
- answers all recomputed (16; 999; 8,000; 120 1,200 12,000; 800 7 807; 4,468 4,467; 400 40,000; 6,000 10 6,010; 2,241 2,242; mental 14,080 / column 3,834; 900 9,000; 4,250 4,050; 5,741; a 2,459; T F T; 4,116; No 4,242; QR 6,301; 100,000; 2,724 2,725): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Multiplicative_comparison_times_as_many
- mode r7-additions-only; check_layout before edit: 0 FAIL (6 WARN)
- [repeat] warm4 box 2: "Circle all the multiples of 5" (multiples = the same strand as box 1's times fact, and today's 4.OA domain) -> "What time is 40 minutes after 2:30?" (3:10, time); Rotate line (finish_warm) and warm tier2 updated
- [practice-level] warm4 box 3: 2,458 + 1,375 (G4) -> 458 + 375 = 833 (G3)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (compare bar models small / big with each problem's numbers, equal-groups bars n × small, arrays 3 × 5 / 6 × 4 / 7 × 8, clock 2:30 to 3:10, column 458 + 375, place value chart and part-whole 6,305); exit items (no Tools row before) now get the card's tools
- answers all recomputed (3 × 5 = 15; 24; 16; 12 = 4 × 3; both sentences for 35; 24 = 6 × 4; 10 = 5 × 2; 18 two ways; QR 20; A 12 = 3 × 4; 28 = 4 × 7; 4; b; 42 two ways; QR 32; 21; False; 7 and 8; 30 two ways; 36 pounds): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Multiplicative_comparison_word_problems
- mode r7-additions-only; check_layout before edit: 0 FAIL (2 WARN)
- [repeat] warm4 box 2: "Circle all the factors of 18" (factors = the same strand as box 1's division fact, and today's 4.OA domain) -> "Round 362 to the nearest 10." (360, rounding); Rotate line (finish_warm) and warm tier2 updated
- [practice-level] warm4 box 3: 6,003 − 2,457 (G4) -> 603 − 257 = 346 (G3)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (group bars big ÷ small, share bars for the unknown small amount, compare bars with each problem's names and amounts, compare-with-difference for "how many more", number line in 6s to 24, array 6 × 5, clock 8:45 to 9:00, column 603 − 257, number line 360 to 370); exit items now get the card's tools
- answers all recomputed (4; 6; 3; 3; 8 and 3; QR 9; 7; 18 and 4; 48; QR 8; 5; 3; 10; b 7; QR 10; 7; False 4; 42 and 8; 5; QR 7): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Multiply_2digit_by_2digit
- mode r7-additions-only; check_layout before edit: 0 FAIL (1 WARN)
- [repeat] warm4 box 2: 1,213 × 3 (multiply again, the same strand as box 1, and 1-digit multiplication is today's Check B) -> "Find how long it is from 3:40 to 4:15." (35 minutes, time); Rotate line and warm tier2 updated
- [practice-level] the same change: 4-digit × 1-digit (G4) out of the warm-up; other boxes (7 × 9, round 6,749 to the nearest 10, coins QR 1.60) kept
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded (column method × with each problem's numbers, grid paper for the area model, place value charts 210 / 47 / 560, number line in 30s, array 4 by 36, multchart 8 × 7, clock 3:40 to 4:15, number line 6,740 to 6,750, coins 0.50 0.50 0.50 0.10); no problem had a Tools row before, each now gets the card's tools
- answers all recomputed (210; 141; 644; 672; No 1,148; 805; 1 2 3 (312, 520, 832); 56 560 69 690; 372; 288; 1,440; 1,608; 864; 1,456; 16,732; 322; 2,961): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Multiply_a_mixed_number_by_an_integer
- mode full; pages, Extra Practice and slides looked at; check_layout before edit: 0 FAIL (3 WARN, level 2)
- [repeat] warm4 box 2: "2/7 × 3" (fraction × integer = Check A and what today builds on) and box 3: "2 1/3 as an improper fraction" (today's domain, 2 fraction boxes in one warm-up) -> box 2 "702 − 348 =" (354, subtract, G3), box 3 "From 9:35 to 10:10 is ___ minutes." (35, time); Rotate line (finish_warm) and warm tier2 updated
- [practice-level] the same change: warm-up now 9 × 6, 702 − 348, elapsed time, rounding (no G4 operations)
- [wording-sped-ell] warm4 box 4 "34,567 to the nearest 1,000:" had no command verb -> "Round 34,567 to the nearest 1,000."; You Do 4 "How many meters of ribbon does she need?" (guessed pronoun, question) -> "Find how many meters of ribbon Fatima needs."; You Do 7 "Is the answer finished? Explain." -> "... Circle Yes or No. Explain."
- [teacher-notes] I Do 1 and 2 points were steps only -> say why: 3 lots of 2 1/5 is 3 lots of 2 and 3 lots of 1/5 (so both parts are multiplied); 5 fifths make 1 whole (so 16/5 = 3 1/5)
- [tools] Check B tool was grid paper 8 by 4 for 4 × 3 -> array 4 by 3; You Do 8 (missing whole number) grid paper -> multchart 3 × 3 and mixed numbers 3 3/4
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (part-whole with each mixed number, mixed numbers tool with each fraction part total, fraction bars with all the parts, fraction number line 3 lots of 2/5, array 4 × 3, column 702 − 348, clock 9:35 to 10:10, number line 34,000 to 35,000)
- [layout-pages] Exit 2 (3 × 2 2/5) is printed on Extra Practice, not on the exit ticket: the renderer's exit_plan keeps only exit 1 when 2 box-over-box mixed-number exits do not fit half a page (tried making the exits not wide: no change, reverted) -> not fixed: renderer rule (Tim Q6), see Needs shared fix
- answers all recomputed (6/5; 12; 1 1/5; 6 3/5; 16/5 and 7 1/5; 3 3/4; 3 6/7; 5 2/4; T F; b 4 1/8; 4 4/6; 6 3/9; 4 1/2; 9 3/5 m; 5 1/4; c 6 2/3; No 7 4/5; 3; 3 3/7; 7 1/5): correct. CCSS test types: no entry in gaps_by_lesson.md. Fractions stacked on sheet and slides; no em dashes, no $.
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- render_sheet_weasy.py exit_plan: G4_Multiply_a_mixed_number_by_an_integer (and any lesson whose 2 exit problems use box-over-box mixed-number answers) prints only exit 1 on the sheet; exit 2 goes to Extra Practice. Proposed: try the 2 exits side by side (2 columns) before dropping exit 2, or allow the exit block up to ~55% of the page.
- Warm-up cells whose text says "From ... to ..." (time) get an automatic empty line (div.nline) under the text (seen in G4_Find_the_whole box 2 and G4_Multiply_a_mixed_number_by_an_integer box 3). Harmless, but it looks like a stray rule; if it is meant as a time line, give it ticks/labels, else drop it for warm boxes.

COUNTS reviewed=12 found=45 fixed=44 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=3, teacher-notes=1, omission=0, fraction-slash=1, money=0, layout-overflow=0, layout-fill=0, layout-pages=1 (not fixed), work-area=0, ccss-test-type=0, spelling-style=0, repeat=11, other=0, support=12, practice-level=11, tools=5

---
# b03_log.md
# qw7 b03 log

## G4_Multiply_a_non_unit_fraction_by_an_integer
- [repeat] warm4 box 2 (5/8 − 2/8) and box 3 (11/4 as a mixed number) were the lesson's own fractions domain (box 3 = Check C's skill) -> "Round 4,628 to the nearest hundred." (4,600, rounding, last term) and "Find the time from 9:40 to 10:15." (35 minutes, time, earlier grade); warm tier2 and guide Rotate line updated
- [repeat] You Do ★★★ 7 Tiny "3/5 × 2 = 6/10" repeated We Do 3 row 1 -> Tiny says "3/7 × 3 = 9/21" (No; 9/7 = 1 2/7); note, tools and guide show line updated
- [repeat] We Do 3 row 2 "2/9 × 4 = 8/9" repeated exit 1 -> "2/11 × 5 = 10/11" (True); note updated
- [repeat] exit 2 "3/8 × 5 = 15/8 = 1 7/8" repeated You Do 4 (3 × 5/8 = 15/8 = 1 7/8) -> "4/5 × 3 = 12/5 = 2 2/5"; note and guide exit line updated
- [wording-sped-ell] You Do 7 "Is Tiny right? Explain." -> "Circle Yes or No. Explain."
- [tools] Check B grid paper -> equal groups 3 × 2; You Do 8 grid paper -> multiplication charts at 4 × 3 and 2 × 5; exit 1 and 2 had no tools -> fraction bar 8 ninths, mixed numbers 12/5
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (fraction bars with each den and shaded parts, mixed numbers tool, fraction number lines, equal groups, array 8 × 7, number line 4,600 to 4,700, clock 9:40 to 10:15, counters 29)
- [practice-level] warm-up 8 × 7, rounding 4,628, elapsed time, prime 29 (G3/G4): ok
- answers all recomputed (3/5; 3; 1 1/7; 6/9; 8/7 = 1 1/7; 30/6 = 5; 6/8; 7/2 = 3 1/2; False True; b; 6/7; 2, 8/11; 9/10; 15/8 = 1 7/8; 9/5 = 1 4/5; 3 3/4 cups; No 1 2/7; 4, 5; 8/9; 2 2/5): correct. No CCSS gaps listed. PNGs looked at (sheet, extra, slides): ok.
- audit 0 missing, check_layout 0 FAIL

## G4_Multiply_a_unit_fraction_by_an_integer
- check_layout before edit: 0 FAIL (3 WARN)
- [repeat] warm4 box 2 (2/9 + 5/9) and box 4 (11/4 as a mixed number = Check B's skill) were the lesson's own fractions domain -> "Find the time from 3:25 to 4:10." (45 minutes, time) and "Round 3,684 to the nearest hundred." (3,700, place value); box 1 8 × 7 (same as the neighbouring lesson) -> 6 × 9 = 54; warm guide strands/tier2 and guide strands updated
- [repeat] exit 2 "3 × 5/8 = 15/8 = 1 7/8" repeated We Do 3 -> "3 × 3/4 = 9/4 = 2 1/4"; note and guide exit line updated
- [wording-sped-ell] We Do 4 "Is Tiny right? Explain why." -> "Circle Yes or No. Explain."
- [tools] Check C and both exit items had no tools -> equal groups 4 × 3, mixed numbers 5/3 and 9/4
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (fraction bars with each den/shaded/bars, mixed numbers tool, quarter number line 0 to 2, equal groups, part-whole bar 9 pieces, array 6 × 9, clock 3:25 to 4:10, grid 6 by 4, number line 3,600 to 3,700, pvchart 3,684)
- [practice-level] warm-up 6 × 9, elapsed time, perimeter, rounding (G3): ok
- answers recomputed while writing cards (3/5; 1 3/4; 4; 3/8; 3 1/2; 4/10; 6/7; 1 7/8; No 5/10; 2/5; 4/7; 4; 1 2/4; a; 4 1/2; 1 1/5; 1 m; 1 2/3; 2 1/4): correct. No layout changes.
- audit 0 missing, check_layout 0 FAIL

## G4_Multiply_divide_multiples_of_10_basic_facts
- [practice-level] warm4 box 3: 60,000 − 23,450 (5-digit subtraction, G4) -> 604 − 278 = 326 (G3, exchange across a 0)
- [wording-sped-ell] We Do 4 "Is Tiny right? Circle Yes or No." (2 questions) -> "Circle Yes or No."
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (equal groups of tens, arrays/area models of 100 squares, pvcharts with each product, number lines in 30s / 800s / 900s, multiplication charts at the fact, column 604 − 278, compare 45,099 and 45,909, fraction bar 7 eighths)
- answers recomputed while writing cards (42; 450; 9; 120; 4,500; 10; 240; 5,600; 400; No 2,000; 60; 240; 20; 1,200; 500; 3,000; 60; 1,200 pens; 4,200; 60): correct. Warm-up fractions box 3/8 + 4/8 is stacked on the page (ok).
- audit 0 missing, check_layout 0 FAIL

## G4_Numbers_to_100000
- check_layout before edit: 0 FAIL (6 WARN)
- [other] warm4 box 2 money QR 2.50 + QR 1.25 (decimals in G4 week 1, before the 4.NF.C decimal lessons; DECIMALS.md) -> "A bag costs QR 25. A ball costs QR 12. Find the total." (QR 37)
- [repeat] exit 1 "Write 65,048 in words. What is the value of the 6?" repeated We Do 1 (65,048) and asked 2 questions -> "Write 58,036 in words. Write the value of the 5." (fifty-eight thousand, thirty-six; 50,000)
- [repeat] exit 2 partition 40,020 repeated We Do 4 (40,020) -> partition 70,300 = 70,000 + 300; exit notes and guide exit lines updated
- [repeat] You Do 2 "value of the 3 in 36,847" reused the I Do / Learn number and answer -> "value of the 3 in 83,145" (c) 3,000)
- [tools] both exit items had no tools -> pvchart 58,036, part-whole 70,300
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (pvcharts with each number, part-whole models, number lines 60,000 to 65,000 / 40,000 to 50,000 with the arrow mark, 36,800 to 37,200 and 28,900 to 29,300 for the exchanges, array 8 × 6, QR notes 25 + 12, dial scale 150 g, fraction lines thirds and fifths)
- [practice-level] warm-up 8 × 6, QR 25 + QR 12, units of mass, unit fractions (G3): ok
- answers recomputed while writing cards: correct. Pictures checked (counters match 2,571, 36,847, 24,153; arrows at 62,000 and 47,000).
- [layout-overflow] I Do 2 the two answer boxes run past the right edge of the cell on the sheet -> not fixed: r7-additions-only (round 7 owns layout; check_layout reports no FAIL for it)
- audit 0 missing, check_layout 0 FAIL

## G4_Perimeter_of_rectilinear_shapes
- check_layout before edit: 0 FAIL (1 WARN)
- [practice-level] warm4 box 4: 3/5 + 4/5 = 7/5 = 1 2/5 (adding fractions to a mixed number, G4) -> "Circle the greater fraction: 3/8 or 5/8" (5/8, G3 3.NF.A.3d); guide Rotate line updated
- [tools] Check C, You Do 6 and both exit items had no tools -> number line with the paired jumps 7, 7, 14; grid paper sized to each shape; bar model 10 split into 3 and a
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (grid paper sized to each shape, part-whole bar models with each long side and short side, 3-part bar 10 = 3 + a + 3, array 9 × 3, array 8 × 7, coordinate grid with A (2, 3) and A' (5, 3), angle maker 130° and 90°, fraction bars 3 and 5 eighths)
- answers recomputed from each shape's coordinates (20; 8; 28; 22; 3, 6, 36; 4, 3, 30; 22; 5; False 26; c 24; 18; 24 m; 4; 3, 4, 34; 4, 42 m; b; 27 and 24; True 20 and 20; 30; 7): correct; labels on the pictures match.
- check_layout after: 0 FAIL (2 WARN: new warm box 4 49% empty; layout left to round 7)
- audit 0 missing, check_layout 0 FAIL

## G4_Place_value_10_times_and_one_tenth
- [practice-level] warm4 box 3: 35,406 + 12,385 (5-digit addition, G4) -> 456 + 378 = 834 (G3, 2 exchanges)
- [wording-sped-ell] We Do 4 "Is Tiny right?" and You Do ★★★ "Is Yusuf right?" (no command verb) -> "Circle Yes or No."
- [tools] We Do 4 had no tools -> pvcharts 3,000 and 300
- [support] support cards on 22 problems (incl. the 2 test-gap items built with their own _gd) + 4 warm4_guides; tools preloaded (pvcharts with each number and its 10 times / one tenth, number lines 0 to 700 / 4,000 / 800 in the divisor's jumps, equal groups 10 × 70, bundles 4 tens 4 ones and 10 tens, multchart 7 × 10 and 7 × 9, number line 46,000 to 47,000, column 456 + 378, grid 9 by 4)
- answers recomputed while writing cards (400; 10 tens; 70; 10; 700; 10; 40, 10; 6,000; 200; No 10; 800; 90; 6,000 and 600; a 2,618; 6,412; 10; 300, 3,000; 10; No 10; b 19,542; 3,507; 10): correct. The exit "1/10" is stacked on the page.
- audit 0 missing, check_layout 0 FAIL

## G4_Points_lines_line_segments_and_rays
- check_layout before edit: 0 FAIL (9 WARN)
- [practice-level] warm4 box 3: 5,002 − 1,348 (4-digit, G4) -> 702 − 358 = 344 (G3, exchange across a 0); box 4: 3/4 of 20 (non-unit fraction of an amount, G4) -> 1/4 of 20 = 5 (unit fraction, same 4 groups of 5 picture)
- [wording-sped-ell] We Do 4 "Is Tiny right?" -> "Circle Yes or No."
- [tools] generic {"k": "grid"} / {"k": "dots"} on 10 problems (not pre-loaded) -> coordinate grid with that problem's labeled points (A, B / C, D / E, F / J, K / M, N, P / R, S ...), shapes2d rectangle / square + triangle for the counting items; problems with no tools now have ruler / angle / coordinate grid tools
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (coordinate grids with the points, shapes2d hexagon / pentagon, ruler, angle maker for the rays, array 9 × 6, decimal grid 30 hundredths, column 702 − 358, equal groups and share bar 20 ÷ 4)
- answers rechecked against the pictures (6; 5; B; line segment; PQ; drawn; B; drawn; 5; No ray; B; line; drawn; GH; drawn; 6; 3; drawn; C; drawn): correct
- [layout-overflow] You Do 4 "line segment [box]" answer box runs past the right edge of its cell -> not fixed: r7-additions-only (round 7 owns layout)
- audit 0 missing, check_layout 0 FAIL

## G4_Problem_solving_with_coordinates
- check_layout before edit: 1 FAIL (p5 Exit 1 picture off center 1.9 mm, round 7 owns it), 9 WARN
- [fraction-slash] warm4 box 3 "7/10 − 3/10" printed with slashes (eqs does not stack) and is G4 fraction subtraction -> "Find the perimeter of a square with sides of 5 cm." (20 cm, G3)
- [repeat] warm4 box 2 "4 across, 7 up: write the coordinates" (reading coordinates = what today builds on, Check A/B) -> "Round 4,862 to the nearest hundred." (4,900)
- [practice-level] warm4 box 4: 23,456 + 4,000 (5-digit, G4) -> 567 + 285 = 852 (G3, 2 exchanges); warm guide strands/tier2 and guide Rotate line updated
- [wording-sped-ell] We Do 4 "Who is right?" -> "Write who is right."
- [tools] generic grid / gridmap tools -> coordinate grids with each problem's known vertices and the missing vertices as hidden points to plot (plot=True); Check A and C had no tools -> coordinate grid (6, 8), number line 4 to 12
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (coordinate grids with the vertices, number lines for side lengths 3 to 10, 5 to 8, 6 to 18, array 2 × 9, x + y = 6 table, array 9 × 6, number line 4,800 to 4,900, grid 7 by 7, column 567 + 285)
- answers recomputed from the vertices (8; x; 8; (6, 5); (12, 6) (4, 10); 7 and 3; (12, 10) (4, 2); (2, 1); (2, 1); Omar; (2, 4) (2, 2) (9, 2); (6, 7) (2, 3); (12, 3) (5, 5); (2, 14) (12, 2) (7, 5); (6, 4); (12, 3) (12, 1); e.g. (7, 1) (7, 5) (1, 5); (8, 8); (1, 5); (6, 6)): correct
- check_layout after: the same 1 FAIL (not worse), 11 WARN (new warm boxes)
- audit 0 missing, check_layout 1 FAIL (pre-existing r7 centering, unchanged)

## G4_Read_and_write_numbers_to_1000000
- check_layout before edit: 0 FAIL (6 WARN)
- [other] warm4 box 2 money QR 5 − QR 3.50 (decimals in G4 week 1, before the 4.NF.C decimal lessons; DECIMALS.md) -> "A notebook costs QR 7. Pay QR 20. Find the change." (QR 13)
- [wording-sped-ell] We Do 3 Tiny's error "570" for seventeen thousand did not fit the words -> "Tiny writes seventeen thousand as 70,000" (teen / -ty error; note updated); You Do 4 "Which is ...? Circle." -> "Circle seven hundred thousand, eleven."; You Do 7 "True or False? ..." -> "... Circle True or False."
- [tools] Check A, You Do 8 and both exit items had no tools -> pvcharts 384, 207,045, 306,015; part-whole 213,000 and 640
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (grouped pvcharts with each number, part-whole models split at the comma and in expanded form, 17,000 vs 70,000, 904,006 vs 904,600, array 9 × 8, QR notes 20 with price 7, number line 7 to 20, convert m-cm, fraction bar 4 quarters)
- answers recomputed (three hundred eighty-four; 200,000; 4,010; words; 6,000; expanded 134,923; 82,163; 17,000; 317,413; words; 253,471; expanded 362,519; b; 3 cards; six hundred eight thousand, thirty; False 904,006; 213; expanded + words 207,045; 306,015): correct
- audit 0 missing, check_layout 0 FAIL

## G4_Regular_and_irregular_polygons
- check_layout before edit: 1 FAIL (p3 We Do 1 picture uses 46% of the cell height, round 7 owns it), 4 WARN
- [fraction-slash] warm4 box 3 "45/100 + 3/10 =" (calc cell, slashes, and a G4 decimal-fraction skill) -> "Circle the fraction equal to 1/2: 2/4, 2/3, 3/4" (stacked choices, G3 3.NF.A.3)
- [repeat] warm4 box 2 "faces of a cube" (geometry = today's domain) -> "How many minutes are in 1 hour?" (60, time)
- [practice-level] warm4 box 1: 9 × 12 (beyond 10 × 10) -> 8 × 9 = 72; warm tier2 and guide strands updated
- [wording-sped-ell] "Is it regular?" / "Is this hexagon regular or irregular?" / "True or false? ..." / "How many sides?" / "What 2 things must be true ...?" (questions with no command verb) -> "Circle regular or irregular. Explain." (I Do 2, I Do 3, We Do 4, You Do 1, 2, 5), "Circle True or False. Explain." (We Do 3), "Write the number of sides." (You Do 6), "Complete the 2 rules for a regular polygon." (exit 1)
- [tools] We Do 2, You Do 3, You Do 5 and both exit items had no tools -> shapes2d with that problem's shapes (irregular pentagon / hexagon as {regular: false})
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (shapes2d with sides and angles shown for each problem's shapes, protractor at 60° / 108° / 120° / 150°, pattern blocks square + triangle and rhombus, equal bar 8 × 4 cm, grid 10 by 6, array 8 × 9, clock 3:00 to 4:00, fraction lines halves / quarters / thirds, number line 4,600 to 4,700)
- answers rechecked against the pictures (no; 6; yes; A regular B irregular; irregular; regular; acute A C D, parallel A D; regular A C, irregular B D; False; irregular; regular; irregular; b; A and C; irregular; 8 sides 32 cm; drawings; equal equal; irregular): correct
- check_layout after: the same 1 FAIL (not worse), 4 WARN
- audit 0 missing, check_layout 1 FAIL (pre-existing r7 picture size, unchanged)

## G4_Round_to_check_answers
- check_layout before edit: 0 FAIL (7 WARN)
- [repeat] You Do 3 "best estimate for 6,789 + 2,870" repeated exit 1 (same sum) -> "Circle the best estimate for 6,489 + 3,320." (b) 9,000); note updated
- [practice-level] warm4 box 3: 4,616 + 2,375 (4-digit, G4; also the I Do number) -> 538 + 274 = 812 (G3)
- [wording-sped-ell] "Is it reasonable?", "Is Mo / Annie correct?", "Is it true or false?", "Whose estimate is closer?", "3. Is it close?" (no command verb) -> "Circle Yes or No." / "Circle True or False." / "Circle whose estimate is closer." / "3. Check that it is close." (I Do 2, We Do 1, 2, 3, You Do 4, 5, 7, 8, exit 2)
- [tools] Check C pvchart used a wrong key {"n": 12000} (opened empty) -> digits "12,000" with TTh to O columns; both exit items had no tools -> number lines with the numbers to round
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (number lines from multiple to multiple with halfway and the number marked, estimate vs actual lines, column methods 2,937 + 1,870 / 31,207 + 6,529 / 6,821 + 1,245 / 2,348 + 3,519 / 538 + 274, bar graph of the shop estimates, part-whole 34 + 44, array 9 × 6, 100 square multiples of 3, clock 3:50 to 4:05)
- answers recomputed (4,000; 3,800; b; 12,000; yes; 12,100; 5,000 / 4,807; 37,000 no; False 1,000; C; 6,000; 5,000; b 9,000; True; 8,000 no; 5,867 / 6,000; No 78; Whitney; 10,000 yes; 9,000 no): correct
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- defs/_yb13.py eqs() / calc cells print a/b fractions with a slash (G4_Problem_solving_with_coordinates warm box 3 had "7/10 − 3/10"; G4_Regular_and_irregular_polygons calc "45/100 + 3/10"): fixed in the defs by replacing the items; a stacking pass in eqs / calc (as _yb35 fin() does with stack_fracs) would stop new ones.
- Layout left to round 7 (r7 ids, not changed by me): G4_Numbers_to_100000 I Do 2 answer boxes run past the right edge of the cell; G4_Points_lines_line_segments_and_rays You Do 4 "line segment [box]" box runs past the right edge; G4_Problem_solving_with_coordinates p5 Exit 1 picture off center (pre-existing FAIL) and many small sketches; G4_Regular_and_irregular_polygons p3 We Do 1 picture 46% of the cell (pre-existing FAIL). check_layout does not flag the 2 overflowing boxes (it may not measure frame boxes inside a cell).
- Environment: weasyprint was not installed in this container (render_site.py crashed); installed with pip install weasyprint (70.0) so renders work.

COUNTS reviewed=11 found=55 fixed=53 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=9, teacher-notes=0, omission=0, fraction-slash=2, money=0, layout-overflow=2 (not fixed, r7), layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=12, other=2, support=11, practice-level=7, tools=10

---
# b04_log.md
# qw7 b04 log

## G4_Round_within_100000
- r7-additions-only: check_layout before edit 0 FAIL (3 WARN); no layout changes made
- content: all answers recomputed (rounding table 72,315 / 15,555, range 85,000 to 94,999, exit 38,500 / 38,000): no errors found
- [practice-level] warm-up checked (6 × 8, 1,000 more than 23,450, QR 1 = 100 dh, 456 + 378): all within G3 level or last week's place value; no change
- [support] support cards on 17 problems + 4 warm4_guides; tools preloaded
- [tools] You Do 5 number line now marks the 4 choices (was a bare 30,000 to 50,000 line); support tools mark halfway and the numbers
- audit 0 missing, check_layout 0 FAIL

## G4_Solve_problems_mult_and_div
- r7-additions-only: check_layout before edit 0 FAIL (8 WARN); no layout changes made
- content: all 20 answers recomputed (15 × 32, 615 ÷ 4, 735 ÷ 6, 150 ÷ 8, 18 × 24, 13 × 5 ÷ 8, 243 ÷ 5, 40 ÷ 6 → QR 28, 259 ÷ 8 → 33 tables / 5 seats, 6 × 24 ÷ 3): no errors found
- [practice-level] warm-up box 4: 23 × 14 = 322 (2-digit × 2-digit, G4) -> 46 × 3 = 138 (2-digit × 1-digit); warm guide strand list updated
- [tools] no problem had a Tools row (guides built with plain _gd): added pre-loaded tools to all 20 problems (bar model with the problem's total / groups, column method with its numbers, equal groups, multiplication chart)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Subtract_decimals_with_different_numbers_of_decimal_places
- r7-additions-only: check_layout before edit gave no output (run crashed under load); after edit 0 FAIL (7 WARN), so not worse; no layout changes made
- content: all 20 answers recomputed (6.73 − 1.30, 3.18 − 1.60, 7.20 − 2.27, 7.60 − 2.38, QR 10.00 − 5.55, 8.00 − 3.65, circle-all 2.5 set, 2.60 − 0.52, 54.3 − 7.2 − 14.54 = 32.56, 4.90 − 3.84 = 1.06, exits 6.25 / 5.68): no math errors
- [wording-sped-ell] We Do 4: "He buys a book. His change is" (guessed pronoun for Ali) -> "Ali buys a book. The change is"
- [practice-level] warm-up box 2: 5.86 − 2.43 (decimal subtraction, G5 5.NBT.B.7) -> "How many minutes are in 2 hours?" = 120 (time, G3; a 3-digit subtraction would practise what today builds on)
- [practice-level] warm-up box 3: Round 3.67 to 1 decimal place (G5 5.NBT.A.4) -> Round 367 to the nearest 10 = 370; warm tier2 line and guide strand list updated
- [other] lesson is off the G4 calendar (DECIMALS_CHANGES.md: taught in G5 W36); its own skill (hundredths subtraction, We Do 3 with 7.289) is G5 content and left as is for the decimals owner
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Subtract_from_a_mixed_number
- r7-additions-only: check_layout before edit gave no output (run crashed under load); after edit 0 FAIL (26 WARN, box-fill warnings), so not worse; no layout changes made
- content: all 20 answers recomputed (2 1/3 − 1/12 = 2 3/12, 1 3/4 − 5/8 = 1 1/8, 3 1/2 − 3/10 = 3 2/10, 2 5/14 − 4/14 = 2 1/14, 3 7/10 − 2/5 = 3 3/10, 5 3/4 − 1/8 = 5 5/8, ribbon 3 2/8 m, 8 − 7 5/8 = 3/8, exits 1 4/5 / 2 3/6): no math errors; sheet PNGs checked, fractions stacked
- [wording-sped-ell] You Do 7: "She uses 1 m. Then she uses 3/8 m." (guessed pronoun for Sara) -> "Sara uses ... Then Sara uses ..."
- [practice-level] warm-up box 3: 3/7 + 5/7 = 1 1/7 (G4 fraction addition, the lesson's own domain) -> perimeter of a 5 cm square = 20 cm (G3)
- [practice-level] warm-up box 4: 4,023 − 1,658 (4-digit, G4) -> 723 − 458 = 265 (3-digit); warm guide and guide strands updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (mixed numbers tool, fraction bar and fraction number line set to each problem's numbers and common denominator)
- audit 0 missing, check_layout 0 FAIL

## G4_Subtract_from_a_mixed_number_breaking_the_whole
- r7-additions-only: check_layout before edit 0 FAIL (6 WARN); after edit 0 FAIL (5 WARN); no layout changes made
- content: all 20 answers recomputed (2 1/4 − 5/12 = 1 10/12, 2 1/5 − 7/10 = 1 5/10, 3 1/6 − 5/6 = 2 2/6, 2 1/6 − 2/3 = 1 3/6, A breaks, 4 1/3 − 5/6 = 3 3/6, Dora 2 2/5, 5 1/10 − 8/10 = 4 3/10, 2 3/10 − 4/5 = 1 5/10, 6 1/3 − 5/9 = 5 7/9, flour 3 kg, 5 1/8 − 3/8 = 4 6/8, Aisha 2 3/8): no math errors
- [wording-sped-ell] You Do 7 "She uses ... Then she uses" (Noor) and exit 2 "She uses" (Aisha): guessed pronouns -> the name
- [practice-level] warm-up box 3: 1 1/4 + 2 2/4 (G4 mixed-number addition, today's domain) -> "How many minutes from 3:40 to 4:15?" = 35 (G3 elapsed time); warm guide and guide strands updated (first wording made the box too small, check_layout FAIL box-size, shortened -> 0 FAIL)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Subtract_two_mixed_numbers
- r7-additions-only: check_layout before edit 0 FAIL (7 WARN); after edit 0 FAIL (5 WARN); no layout changes made
- content: all 20 answers recomputed (4 2/3 − 1 4/9 = 3 2/9, 5 9/14 − 3 2/7 = 2 5/14, 3 1/4 − 1 5/8 = 1 5/8, Kim 1 9/14, 6 3/4 − 2 1/8 = 4 5/8, dog food 2 2/3, ribbon 2 m, exits 2 1/15 / 2/4)
- [math] You Do 8 answer text: "1/4 = 1/4 &lt; 2/4" (wrong equivalence for C) -> "1/2 = 2/4 and 1/4 &lt; 2/4"
- [wording-sped-ell] You Do 7 "Then he cuts off" (guessed pronoun for Sam) -> "Then Sam cuts off"
- [practice-level] warm-up box 3: 2 1/6 − 4/6 (last lesson's skill, today's domain) -> area of a 7 cm by 3 cm rectangle = 21 square cm (G3)
- [practice-level] warm-up box 4: 358 × 4 (3-digit × 1-digit, G4) -> 58 × 4 = 232 (2-digit × 1-digit); warm guide and guide strands updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Thousandths_as_decimals
- r7-additions-only: check_layout before edit 0 FAIL (9 WARN); after edit 0 FAIL (9 WARN); no layout changes made
- content: all 19 answers recomputed (0.434, 0.773, 0.137 partitions, 0.739, 3.501, 0.216, 0.568 / 0.304, 2.071 / 0.207, 7.462 expanded and in words, T/F rows, 0.504 both, exits 0.625 / 2.402): no errors
- [other] lesson is off the G4 calendar (DECIMALS_CHANGES.md: thousandths are G5, 5.NBT.A.3); its own skill left as is for the decimals owner
- [practice-level] warm-up box 3: 3/4 of 20 (non-unit fraction of an amount) -> 1/4 of 20 = 5 (unit fraction, G3 level)
- [practice-level] warm-up box 4: 3,624 + 2,758 (4-digit, G4) -> 624 + 758 = 1,382 (3-digit); guide Warm-up line updated
- [tools] You Do 8 and both exit problems had no Tools row: added (place value chart / part-whole with the problem's numbers)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Thousandths_as_fractions
- r7-additions-only: check_layout before edit 0 FAIL (7 WARN); after edit 0 FAIL (7 WARN); no layout changes made
- content: all 20 answers recomputed (6, 149, 22, 35, 310, 352, 685 thousandths; 206 and 245 / 136 non-standard partitions 15 / 16 thousandths; 1/100 = 10/1000 comparisons; 3/10 = 300/1000): no errors
- [other] lesson is off the G4 calendar (DECIMALS_CHANGES.md: thousandths are G5); its own skill left as is for the decimals owner
- [practice-level] warm-up box 3: 2 3/5 − 1 1/5 (G4 mixed-number subtraction) -> "Which is greater? 1/3 or 1/5" (G3 compare unit fractions); guide Rotate line and warm guide updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (place value chart to thousandths with the problem's number, decimal grid for the hundredths checks)
- audit 0 missing, check_layout 0 FAIL

## G4_Thousandths_on_a_place_value_chart
- r7-additions-only: check_layout before edit 0 FAIL (13 WARN); after edit 0 FAIL (13 WARN); no layout changes made
- content: all 19 answers recomputed (1.246, 3.102, 10 thousandths = 0.01, 0.016, 0.045, 0.508, 0.253, 0.507, 1.057, 0.235 two ways, circle-all 4 thousandths, values of 6, cards 7.420 / 0.247, 0.4 = 0.400, exits 0.603 / 0.348 two ways): no errors
- [other] lesson is off the G4 calendar (DECIMALS_CHANGES.md: thousandths are G5); its own skill left as is for the decimals owner
- [practice-level] warm-up box 3: 2/5 of 30 (non-unit fraction of an amount) -> 1/5 of 30 = 6
- [practice-level] warm-up box 4: 4,000 − 1,365 (4-digit, G4) -> 400 − 136 = 264 (3-digit across zeros); guide Warm-up line updated
- [tools] You Do 7, You Do 8 and both exit problems had no Tools row: added (place value chart / part-whole with the problem's numbers)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Translation
- r7-additions-only: check_layout before edit 0 FAIL (PASS); after edit 0 FAIL (PASS); no layout changes made
- content: every translation checked on the grid coordinates (We Do 3: 3 left 1 up; You Do 5: 2 left 3 down; You Do 6: B and D, C is flipped; You Do 7 net 2 right 2 down and stays on the grid; exit 2: 3 right 4 down): no errors
- [practice-level] warm-up box 4: 3,456 + 2,378 (4-digit, G4) -> 456 + 378 = 834 (3-digit)
- [tools] Check 2 tool was a bare "turns" -> turns starting left with the answer hidden; You Do 6 bare "shapes2d" (cannot draw the L shape) -> a 16 by 6 grid; both exit problems had no tools -> grid map with the move
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Understand_percentages
- r7-additions-only: check_layout before edit 0 FAIL (4 WARN); after edit 0 FAIL (4 WARN); no layout changes made
- content: all 19 answers recomputed (49%, 6 tenths = 60%, 74% = 7 columns + 4, 65% / 35%, 50% bars top and bottom, 28%, 90%, 30%, 45%, T/T/F, 25% pictures top and middle, 85 seats, Huan 70%, exits 24% / 30%): no errors
- [other] percent is G6 (6.RP.A.3c): lesson is off the G4 calendar per DECIMALS_CHANGES.md (file kept, not linked); its own skill left as is for the decimals owner
- [practice-level] warm-up box 4: 2,465 + 1,378 (4-digit, G4) -> 465 + 378 = 843 (3-digit)
- [tools] both exit problems had no Tools row: added (decimal grid 24; tenths bar 3 and decimal grid 30)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## G4_Use_known_facts_to_add_and_subtract_decimals_within_1
- r7-additions-only: check_layout before edit 0 FAIL (8 WARN); after edit 0 FAIL (8 WARN); no layout changes made
- content: all 20 answers recomputed (0.7, 0.49, 0.44, 0.08, 0.5, 0.55, 0.50, 0.8, 0.64, 0.05, 0.42, 0.75, circle-all 0.6, juice 0.4 L, Ron 0.53, exits 0.68 / 0.62): no errors
- [other] lesson is off the G4 calendar (DECIMALS_CHANGES.md: taught in G5 W35); its own skill (hundredths + and −) left as is for the decimals owner
- [practice-level] warm-up box 2: Round 3.46 to 1 decimal place (G5 5.NBT.A.4) -> Round 346 to the nearest 10 = 350
- [practice-level] warm-up box 4: 3,456 + 2,378 (4-digit, G4) -> 456 + 378 = 834; warm tier2 line and guide strands updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (problems without a Tools row get the support tools)
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- none (all changes def-only). Note for the decimals owner (dc1): 6 lessons in this batch are G5/G6 content kept as G4 files but off the G4 calendar (G4_Subtract_decimals_with_different_numbers_of_decimal_places, G4_Thousandths_as_decimals, G4_Thousandths_as_fractions, G4_Thousandths_on_a_place_value_chart, G4_Understand_percentages, G4_Use_known_facts_to_add_and_subtract_decimals_within_1); their own skill was not changed, only warm-ups were brought down to G3 level.

COUNTS reviewed=12 found=47 fixed=41 by type: math=1, wording-sped-ell=5, practice-level=17, tools=6, support=12, other=6 (not fixed: off-calendar G5/G6 content, decimals owner), picture-mismatch=0, count-mismatch=0, unanswerable=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0

---
# b05_log.md
# qw7 b05 log

## G5_Add_and_subtract_any_two_fractions
- mode r7-additions-only; check_layout before edit: 0 FAIL
- [practice-level] warm4 box 3: "Round 4.67 to the nearest tenth" (5.NBT.A.4, G5) -> "Round 4,672 to the nearest hundred." (4,700, G4); strand, guide strands line and warm tier2 updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (fraction lines with both denominators and the common one, fraction bars in the common denominator, multiplication chart 4 and 6, array 8 × 7, number line 4,600 to 4,700, share bar 1,248 ÷ 4)
- answers recomputed (12; 4/12; 7/8; 7/12; 1 1/12; 7/20; 13/15; 7/12; No 7/12; 1 1/12 Yes; 5/6; 5/12; 7/10; 1 1/12; 5/24; 19/20; 2 1/20; 11/12; 19/20; 1 5/12): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Add_and_subtract_decimals
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 2: 0.7 + 0.2 (decimal addition = today's skill, 5.NBT.B.7) -> 2/5 + 1/5 = 3/5 (G4 fractions, stacked); strand, guide Rotate line and warm tier2 updated
- [support] support cards on 17 problems + 4 warm4_guides; tools preloaded (place value charts with each problem's first number and columns that fit, column method with both numbers, decimal grids 10/50/45, bar models 1.5 − 0.65 and the 3 planks, array 8 × 7, fraction bar fifths, array 9 × 7)
- answers recomputed (31; tenth; 0.5; 5.66; 1.58; 5.43; 24.607; 0.85 L; 16.47; 14.31; 8.83; 6.85; 22.36; No 6.54; 0.975 m and 2.655 m; 15.34; 9.16): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Add_and_subtract_simple_fractions
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 4: 7.5 − 2.36 (decimal subtraction, 5.NBT.B.7, G5) -> 7,500 − 2,368 = 5,132 (G4 column subtraction with exchanges); strand, guide strands, warm tier2 updated
- [tools] wedo[2] fraction lines with den 24, wedo[3] den 15, youdo[6] den 16 (fractionlines takes dens up to 12) -> fraction bar 24 (13 shaded), fraction bar 15 (10 shaded) + fifths line, fraction lines 2/4/8
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (fraction lines with the two denominators, fraction bars in the common denominator, part-whole bar 9/10, jumps of 4 to 12, array 9 × 8, equal bar (5 + 3) × 2, coordinate grid C (2, 4), column + open number line 7,500 − 2,368)
- answers recomputed (3/9; 3/12; Yes; 1/2; 1/3; 5/6; 1/2; 3/8; 4; No 2/3; 3/4; 5/8; 5/9; 1/2; 1/2; 3/8; 1/16; 1/2; 11/12; 1/8): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Add_mixed_numbers
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 2: 1/3 + 1/4 (unlike denominators = today's 5.NF.A.1 skill, G5) -> 3/8 + 4/8 = 7/8 (G4, like denominators)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (Mixed numbers tool at each total, fraction bars in the common denominator when it is over 12, fraction lines with both denominators, number line in tenths 1 to 5 with the jumps for the missing number, array 4 × 9, fraction bar eighths, decimal grid 0.60/0.06, column 36 × 24)
- answers recomputed (1 4/15; 8/12; 11/12; 3 5/6; 5 3/20; 6 1/12; 3 7/10; 3 7/12; No 4 5/12; 6 1/10; 3 7/12; 4 5/6; 3 3/4; 4 5/12; 8 2/15; 4 1/12; 7 5/12 cm; 3 1/10; 3 5/6; 9 7/24): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Angles_in_a_triangle
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 4: 1/2 + 1/3 (unlike denominators, 5.NF.A.1, G5) -> 5/9 + 2/9 = 7/9 (G4)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (180° bar split into each item's known angles and "?", angle maker at 180° split into the known sum and the answer, open number lines 92 + 47 and 139 to 180, share bar 120 ÷ 3, arrays 6 × 7 and 7 × 4, angle 35°, fraction bar ninths)
- answers recomputed (139; 41; 55°; 180°; 41°; 58°; 70°; 62°; False; b; 70°; 40°; 45°; 70°; a c d; False 75°; 45°; 40° 80°; 85°; 53°): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Area_of_a_triangle_counting_squares
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 3: 0.3 + 0.45 (decimal addition, 5.NBT.B.7, G5) -> "Round 3,650 to the nearest thousand." (4,000, G4); strand, guide strands line, warm tier2 updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (grid paper sized to each picture, half-square fraction bars with each item's half count, arrays for the rectangle checks 4 × 4 / 6 × 5 / 3 × 4, share bar 16 ÷ 2, array 9 × 8 and 6 × 3, number line 3,000 to 4,000, share bar 1,248 ÷ 4)
- answers recomputed (12; 1; 8; 8; 9; 16 and 8; 18; 2; about 10; Yes about 15; 8; 4; 5; 18; 16; A and C; drawing of area 8; about 15; 8; 9): correct (counts checked against half of the bounding rectangle)
- audit 0 missing, check_layout 0 FAIL

## G5_Area_rectangle_fractional_sides
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 3: 0.6 × 4 (decimal × whole, 5.NBT.B.7, G5) -> 4,206 − 1,358 = 2,848 (G4 column subtraction); strand, guide strands and warm guide Rotate updated
- [tools] wedo[3] (1 1/4 × 1/2) tool was an array 5 × 1 labeled "5 of 5 parts shaded" (wrong: the parts are eighths of 1 unit square) -> fraction bar 8 with 5 shaded + grid 8 by 2
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (arrays d1 × d2 with the shaded count, fraction bars in the area's denominator, grid 4 by 3, array 8 × 6 split, fraction bar sixths, column + open number line 4,206 − 1,358, equal bar (5 + 3) × 2)
- answers recomputed (12 cm²; 1/6; 6/20; 1/6; 6/12; 1; 2/6; 3/10; 3/8 m²; 5/8; 1/8; 2/9; 3/8; 2/10 m²; 9/16 ft²; 8/15; 3/4 m²; the same; 6/12; 3/10 m²): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Calculate_angles
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 4: 2/3 of 24 (non-unit fraction × whole number, 5.NF.B.4, G5) -> 3/4 of 28 = 21 (G4, 4.NF.B.4)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (part-whole bar of 90/180/360/155/70 with each item's known angles and "?", angle maker at the fact split at the known sum, open number lines 98 to 180 and 275 to 360, bar 180 in 4 parts for the ratio item, array 9 × 8, share bars 18 ÷ 3 and 28 ÷ 4, bar graph 4/6/8 for the mean, grid 8 by 5)
- answers recomputed (82; 85; b 180°; 67°; 82°; 85°; 360°; 75°; 145°; 80°; 28°; 133°; 180° (a = 120°); 110°; 80°; 40°; False; b 45° a 135°; 122°; 95°): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Calculate_with_metric_measures
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 2: "2.5 km = ___ m" (decimal conversion = today's CCSS 5.MD.A.1, G5) -> 3,265 + 1,948 = 5,213 (G4 column addition); strand, guide strands, warm tier2 updated
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (bar models with each problem's measures in one unit and the answer, conversion tables km-m / kg-g / l-ml / m-cm at the problem's values, measuring jug 500 / 250 mL, column 426 × 4, 350 × 12, 47.2 − 34.5, array 9 × 7, column 3,265 + 1,948, share bars 1,000 ÷ 4 and 1,704 ÷ 4)
- answers recomputed (1,500; 2.4; 500; 1,200 m 1.2 km; 1,704 g 1.704 kg; 300 mL; 250 mL; 228 cm 2.28 m; T T F; 2,500 g; 4,500 mL; 200 m; 4,200 g 4.2 kg; 470 mL; a 2 kg; 12.7 kg; 360 g 0.36 kg; 1.32 kg; 121 cm): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Classify_two_dimensional_figures_in_a_hierarchy
- mode additions-only; check_layout before edit: 0 FAIL
- [repeat] exit held 2 "Draw 3 different quadrilaterals" problems (the old dot-grid exit and the test-format one added by exit_swap; one printed on Extra Practice) -> the old dot-grid one is dropped; exit = draw 3 quadrilaterals (test format) + "All squares are rhombuses" (Extra Practice)
- [teacher-notes] youdo[6] "Circle every name for this parallelogram" (moved from the exit by exit_swap) carried the square-and-rhombus steps "Does every square have 4 equal sides? ... Circle True." -> note rebuilt for the parallelogram (intro, point, steps, tell, ell, tier2, watch, tools)
- [fraction-slash] warm4 box 4 "⅖ of 30" (slanted glyph, also on the slide) -> 2/5, rendered stacked
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (2D shapes with each problem's shapes and the sides/angles marks, angle 90°, dots, array 6 × 9, volume 2 × 2 × 2 and 2 × 2 × 1 cubes, 180° bar 60 + 70, share bar 30 ÷ 5 + fraction bar fifths)
- answers checked (4; B; 4; all 5; rectangle and rhombus; quadrilateral parallelogram rectangle; True; False; 2 pairs of parallel sides; quadrilateral parallelogram rhombus; True; 4; False; A C E; 4 equal sides; quadrilateral parallelogram; explain 4 right angles; rhombus; any 3 named quadrilaterals; True; warm 54, 12 cubes, 50°, 12): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Compare_digit_values
- mode r7-additions-only; check_layout before edit: 2 FAIL (Extra We Do 4 and Extra You Do 10 overflow 0.9 mm, round 7 owns); after: the same 2 FAIL, not worse (no layout changes made)
- [repeat] youdo[7] (old exit moved to You Do by exit_swap) "Which number has an 8 worth 1/10 of the 8 in 157.82? 3.48 / 8.34" asked the same question as the new test-format exit (157.82: 82.4 / 3.08 / 618.5 / 0.8) -> "Which number has a 6 worth 1/10 of the 6 in 236.45? 41.67 / 6.14" (41.67); its note rebuilt (intro, point, steps, tell, ell, tier2, watch, tools)
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded (place value charts with each problem's number and columns that fit, decimal grids 0.6 / 70 hundredths / 50 hundredths, share bar 600 ÷ 10, bundles 55, array 6 × 9, share bar 84 ÷ 4 + bundles, fraction lines halves/quarters, angle 90° split at 35°)
- [practice-level] warm-up 6 × 9, 84 ÷ 4, equal to 1/2, angle in a right angle (G4): no change
- answers recomputed (400; 300; 50; 30 and 10; 10 and 0.4; 10; 10 and 10; 1/10 of 6; 0.7; 7,000 700 10; 50 5; 400; 10 times 80; b 851.36; 0.3 0.03 10; 60; 0.05; 41.67; 4,613.82; wrong 10; b 3.08; 10): correct
- audit 0 missing, check_layout 2 FAIL (same as before the edit, round 7)

## G5_Convert_customary_units_of_length
- mode additions-only; check_layout before edit: 0 FAIL
- [repeat] You Do held the same problem twice: the test-gap "Ali jumps 6 feet. Omar jumps 5 feet. Find how many inches they jump in all." and the old "... Find the total length in inches." -> the old one removed (You Do back to 9; sheet 5 pages, Extra Practice 1 page)
- [practice-level] warm4 box 3: 4.6 × 10 (decimal × power of 10, 5.NBT.A.2, G5) -> 3,508 − 1,276 = 2,232 (G4 column subtraction); strand, guide strands, warm guide Rotate and tier2 updated
- [support] support cards on 21 problems + 4 warm4_guides; tools preloaded (equal bar models n × 12 / n × 3 / 2 × 5,280 with each item's numbers, grouping bars 48 ÷ 12, 9 ÷ 3, 72 ÷ 12, 15 ÷ 3, 24 ÷ 3, 1,760 ÷ 440, conversion tables ft-in / yd-ft / yd-in / mi-ft at the item's rows, number lines with jumps of 12 / 3 / 440, ruler 12 in, array 8 × 12, share bar 20 ÷ 4, column + open number line 3,508 − 1,276, angle 90° split at 60°)
- answers recomputed (12; 3; 48; 36; 18; 4; 60; 12; 10,560; 3; 24; 9; 36; 6; 5; <; 11 feet 132 inches; 16 feet; 4 laps; 96; 8): correct
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- defs/_tgaps.py exit_swap(L, p, tell, steps): the `steps` argument is appended to the OLD exit problem that moves to You Do, but callers write steps for a different problem (G5_Classify_two_dimensional_figures: square-and-rhombus steps landed on the parallelogram problem; fixed in the def). It also can leave the old exit and the new test item as near-duplicates (G5_Classify: two "draw 3 quadrilaterals"; G5_Compare_digit_values: two "8 worth 1/10 of the 8 in 157.82"; both fixed in the defs). Proposed: drop the `steps`/`tell` additions in exit_swap (callers add their own) and have exit_swap refuse (assert) when the moved problem's prompt shares its first 40 characters with the new one. Other lessons using exit_swap may have the same issue.
- defs/_tgaps.py test-gap inserts (e.g. G5_Convert_customary_units_of_length You Do insert) can duplicate an existing problem; same check proposed.

COUNTS reviewed=12 found=29 fixed=29 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=1, omission=0, fraction-slash=1, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=3, other=0, support=12, practice-level=10, tools=2

---
# b06_log.md
# qw7 b06 log

## G5_Divide_decimals_by_integers
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 2: 6.3 − 2.48 (decimal subtraction, 5.NBT.B.7, G5) -> ⅖ + ⅕ = ⅗ (G4 like denominators, stacked)
- [repeat] warm4 box 3: 3,648 ÷ 4 (whole-number short division = what today's lesson builds on, and a second Multiply/Divide strand) -> minutes from 3:45 to 4:20 = 35 (G3 time); strands, guide Rotate line and warm tier2 updated
- [tools] no problem had a Tools row -> every problem now has one pre-loaded (place value chart with the problem's decimal and columns, share bar total/groups/answer, column ÷ for whole-number checks, coins QR 9.75)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (pvchart digits, barmodel share, multchart, decimalgrid 10, coins, column, clock 3:45 to 4:20, fraction bar fifths, grid + equal bar 4 × 7)
- answers recomputed (12; 10; 32; 1.2 0.12; 1.32 m; 1.32; 1.02; 2.15; 1.05; 0.6 0.06; 1.3; T F T; 2.1; 2.2; 3.2; 3.08; No 2.06; QR 1.95 QR 1.15; 2.44; 20.6): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Divide_whole_by_unit_fraction
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 2: 2.5 + 1.75 (decimal addition, 5.NBT.B.7, G5) -> round 6,482 to the nearest hundred = 6,500 (G4 place value)
- [practice-level] warm4 box 3: (12 − 4) ÷ 2 (parentheses, 5.OA.A.1, G5) -> minutes from 1:50 to 2:35 = 45 (G3/G4 time)
- [repeat] warm4 box 4: 1,872 ÷ 8 (a second Multiply/Divide strand beside 7 × 6) -> perimeter of a 9 cm by 4 cm rectangle = 26 cm (measurement); strands, guide Rotate line and warm tier2 updated
- [tools] exit problems had no Tools row -> grouping bar (3 ÷ 1/5, 4 ÷ 1/3 m) + fraction bars; wedo 4, youdo 5 to 8 and 10 got fraction bars with the wholes beside their bar models
- [support] support cards on 22 problems + 4 warm4_guides; tools preloaded (fraction bars den/shaded/bars, number lines in the unit fraction with every hop, grouping bars total/each/answer, fraction lines 2 and 3, multchart, clock 1:50 to 2:35, number line 6,400 to 6,500, grid + part-whole bar 9 + 4 + 9 + 4)
- answers recomputed (4; 3; 15; 6; 12; 10; 8; 9; 8; 10; 5; 8; 6; 12; 12; 15; 24; 5 ÷ 1/3; 16; 18; 15; 12): correct; fractions render stacked
- audit 0 missing, check_layout 0 FAIL

## G5_Factors
- mode full; check_layout before edit: 0 FAIL
- [omission] old design: no warm4, no student_intro, no Introduce line on any note -> yb25 upgrade in the def (up(): 4 warm-up boxes from the old rows, all G4 or lower: 4,306 / 7,766 / 3 − 1⅛ = 1⅞ / 1 L − 350 mL = 650 mL; student line; an Introduce line on all 20 notes; landscape boxes)
- [wording-sped-ell] check C "Does 5 go into 20 with none left over?" ("goes into" is an avoided word) -> "Share 20 into 5 equal groups. Is any left over? Circle." (answer No: 20 ÷ 5 = 4; Check guide line updated); ido 1 "What are the factors of 6?" -> "Find the factors of 6."; wedo 3 "Is 4 a factor of 12? Use the stem." -> "Circle Yes or No: 4 is a factor of 12. Complete the sentence."; wedo 4 / youdo 5 "Do you agree?" / "Is Amir correct?" -> "Circle Yes or No. Explain."; youdo 6 (two questions) -> "List the factors of 64 and of 48. Circle the number with more factors."; youdo 8 "What is Eva's number?" -> "Find Eva's number."; exit 2 + "Circle Yes or No."
- [teacher-notes] "goes into / go into" in 6 notes (wedo 3 watch, youdo 3 point/steps/watch, youdo 7 point/steps/tell/ell) -> "divides exactly" wording; "times table square" (7 places) -> "multiplication chart", read down the columns (two tier2 lines said rows)
- [work-area] youdo 6 (list two factor sets, count, compare) -> multistep=True (grid paper beside it)
- [layout-overflow] youdo 4 "Factors of 40: □ x 8" ran past the page edge after the upgrade -> boxes in two rows of 4
- [tools] no problem had a Tools row -> factor pairs tool (n), arrays rows × cols, multiplication chart column, hundred square windows for 30 and 21 to 24, equal groups 20 ÷ 5
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (factorpairs n, array, multchart, hundred, equalgroups/share bar; warm-up pvchart 4,306, column 5,316 + 2,450, fraction bar eighths + number line 3 − 1⅛, jug 650 mL + number line 350 to 1,000)
- answers recomputed (24; 3 × 4 etc; No 20 ÷ 5 = 4; 1 2 3 6; 1 2 3 6 9 18; 2 × 12 3 × 8 4 × 6; 2 × 10 4 × 5; 1 5 25; Yes 4 × 3; No; 2 and 8; 1 2 3 4 6 12; 5 15 3 30 2; 1 2 4 5 8 10 20 40; No 1 and 11; 7 and 10, 48; multiples; 23; 1 2 4 8 16 32; No): correct. No CCSS gaps listed. PNGs looked at (sheet, Extra Practice, slides).
- audit 0 missing, check_layout 0 FAIL

## G5_Find_pairs_of_values
- mode r7-additions-only; check_layout before edit: 1 FAIL (p5 You Do 7 picture off center; round 7 owns layout, no layout changes made)
- [practice-level] warm4 box 2: −3 + 8 (negative numbers, not before G6 CCSS) -> round 7,350 to the nearest thousand = 7,000 (G4 place value)
- [practice-level] warm4 box 3: simplify 4 : 8 (ratio, G6) -> 2 kg = 2,000 g (G4 measurement)
- [practice-level] warm4 box 4: the mean of 3, 5 and 7 (G6 statistics) -> missing angle in a right angle, 90 − 35 = 55° (G4 geometry); strands, guide Rotate line and warm tier2 updated
- [tools] rule-table tools could not show the problems: rules "5 −", "4 −", "10 −", "12 − 3 ×", "7 − 2 ×", "× b + b", "× 2 + b" do not parse (opened as no rule or the wrong rule, e.g. a − 3) and exits had none -> a 2-row data table (row a fixed, row b tap-to-show with the answers) per problem, plus part-whole / bar models, factor pairs, number lines, coins QR 7
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (datatable pairs, partwhole cups, factorpairs n, arrays, number lines, coins; warm-up multchart 12 × 12, number line 7,000 to 8,000, convert kg-g, angle 90° split 35°)
- answers recomputed (6; 7; 3 × 4; 5 4 3 2 1 0; 15 5 3 1; 0 1 2 3 4; 18 9 6; b); 4 3 2 1 0; 12 6 4; 7 3; a b d; T F T; 12 9 6 3 0; 5 3 1; False 18; 8 ... 0; 1 × 24 etc): correct
- audit 0 missing, check_layout 1 FAIL (same as before the edit, round 7)

## G5_Form_equations
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [repeat] exit 1 "bar model a, a, a = 21: 3a = 21" was the same item as I Do 2; exit 2 "multiply by 2, add 5, answer 19" was I Do 3 with m for n -> exit 1 bar b × 5 = 35 (5b = 35), exit 2 "multiply by 4, add 3, answer 23" (4m + 3 = 23); notes and guide exit lines updated
- [practice-level] warm4 box 2: 3n + 2 when n = 5 (substitution: today's algebra cluster) -> round 4,862 to the nearest hundred = 4,900 (G4)
- [practice-level] warm4 box 3: "for every 2 red there are 3 blue" (ratio, G6) -> 3 m = 300 cm (G4 measurement); strands, guide Rotate line, warm tier2 updated
- [fraction-slash] warm4 box 4: "Find 1/5 of 35" (slash in the box and slide) -> "Find ⅕ of 35" (stacked)
- [tools] generic {"k": "balance"} (a weighing balance with objects, no values) on 7 problems and no tools on 5 -> part-whole bar models with the problem's parts and whole, rule tables × 2 + 5 / × 3 − 4 / × 4 + 3 / × 2 + 3, coins QR 18
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (part-whole bars, rule tables, equal bar 3 × 7, coins; warm-up multchart 12 × 6, number line 4,800 to 4,900, convert m-cm, share bar 35 ÷ 5)
- answers recomputed (2x + 3; 3; 23; 2x + 3 = 11; 3a = 21; 2n + 5 = 19; 3x = 18; 2y + 4 = 20; False 3x; b); 4c = 12; x + 5 = 9; 4p = 32; a c; 3n − 4 = 11; 5p + 3 = 18; 2x + 6 = 30, 30 − 6 = 2x; True 3; 5b = 35; 4m + 3 = 23): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Form_expressions
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 2: coordinates of P (5.G.A.1, G5) -> round 4,678 to the nearest 100 = 4,700 (G4)
- [practice-level] warm4 box 3: 3.6 × 5 (decimal × whole, 5.NBT.B.7) -> ¾ of 20 = 15 (G4 fraction of an amount; calc grid off so the cell is not mostly empty grid)
- [practice-level] warm4 box 4: 936 ÷ 12 (2-digit divisor, 5.NBT.B.6) -> missing angle on a straight line, 180 − 110 = 70° (G4); guide Rotate line and warm tier2 updated
- [wording-sped-ell] check A "What comes out?" -> "Find the output."; check B "What is 3 more than 10?" -> "Find 3 more than 10."; wedo 3 "Are they the same?" -> "Then compare them."; youdo 6 "Is Tiny correct?" -> "Circle Yes or No."
- [spelling-style] youdo 3 "sweets" (UK) -> "stickers" (prompt, bar label, notes, intro line)
- [tools] {"k": "cube"} with no setup on 9 problems -> picture counters pre-loaded with the problem's green cubes and red ones (objects kind cube); prereq C, exit and youdo 4 got equal / part-whole bars, rectangle with sides shown + bar a, b, a, b
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (function machines, objects cubes/ones, part-whole bars, ruler, number line 8 to 15, bundles 13, equal groups 3 × 4; warm-up multchart 6 × 12, number line 4,600 to 4,700, share bar 20 ÷ 4, angle 180° split 110°)
- answers recomputed (17; 13; 4; h + 3; 2x + 3; f + 2; 3x + 3; 2x and x + 2; 5y + 4; 3x + 5; x + 3; s + 5; n + 4, 2n, 3n; 6b + 1; No; 3x + 2; 2a + 2b; y + 5, 2y; 5a + 2): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Form_ordered_pairs
- mode r7-additions-only; check_layout before edit: 1 FAIL (p1 Warm-up 3 calc cell 40% not grid paper; round 7 owns layout, no layout changes made)
- [practice-level] warm4 box 2: coordinates of A (5.G.A.1, G5, and what today's lesson builds on) -> round 3,452 to the nearest 100 = 3,500 (G4 place value); guide warm-up line and warm ell updated
- [wording-sped-ell] wedo 2 / youdo "Is Tiny correct?" (x2) -> "Circle Yes or No."; youdo "What are the two rules?" -> "Write the two rules."; youdo (7, 21) "... Explain." -> "Circle Yes or No." (the sentence frames below are the explanation)
- [tools] 15 problems had no Tools row -> coordinate grids with the problem's points to plot, 2-row data tables (x row given, y row tap-to-show), number lines in the rule's steps, rule table × 3, coins QR 20 (Ana)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (coordgrid points, datatable pairs, gridmap route 2 right 6 up, number lines, ruletable × 3, coins; warm-up multchart 7 × 8, number line 3,400 to 3,500, share bar 24 ÷ 4, convert l-ml + bar 1,000 + 1,000 + 400)
- answers recomputed ((2, 6); 9; 8; (0, 0) (1, 2) (2, 4) (3, 6) (4, 8); line, y = 2x; (0, 0) (2, 1) (4, 2) (6, 3) (8, 4); No (1, 2); (3, 6) ... (12, 24); (1, 3) (2, 6) (3, 9); line; x 2, y 4, 8; No (6, 12); (2, 3) ... add 2 add 3; (1, 5) ... 5 times; Yes 3 × 7 = 21; (10, 20); (2, 6) (4, 12) (6, 18); 3 times): correct
- audit 0 missing, check_layout 1 FAIL (same item as before the edit, round 7: Warm-up 3 calc cell, now 37%)

## G5_Fraction_line_plots
- mode additions-only; check_layout before edit: 0 FAIL
- [practice-level] warm4 box 3: 3 ÷ 1/4 (divide by a unit fraction, 5.NF.B.7, G5; slash fraction) -> ⅔ of 12 = 8 (G4, stacked)
- [repeat] warm4 box 4: 1,248 ÷ 4 (a second Multiply/Divide strand beside 7 × 8) -> round 6,750 to the nearest thousand = 7,000 (G4 place value); guide Rotate line and warm tier2 updated
- [fraction-slash] check C answer "4 (4/8)" and Check guide "½ = 4/8" -> "4 eighths"; teacher steps/watch "3/2", "3/12", "4/4", "4/2", "4/8" (I Do 3, check B, We Do 1 and 4, You Do 5) -> words (3 halves, 3 twelfths, 4 quarters, 4 halves, 4 eighths)
- [tools] every problem's tools now start with the Line plot tool loaded with that problem's from/to/den and data (empty for the make-a-plot problems), kept the number lines / fraction bars
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (lineplot data, numberline den/marks, fractionbar, equal groups 4 ÷ 8; warm-up multchart 7 × 8, volume 4 × 2 × 2 layers, share bar 12 ÷ 3, number line 6,000 to 7,000)
- answers recomputed (¾; ¾; 4; 3; ¼ 1 ½ 2 ¾ 3 1 1; 1½; 3; ½ 1 1 2 1½ 3 2 1; 1; 1; 3; 7; ½ 2 1 1 1½ 3; 1; 2; 2; 3; ½ (total 4); 3; 1½): correct
- audit 0 missing, check_layout 0 FAIL

## G5_Fraction_of_an_amount
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [practice-level] warm4 box 2: 4.2 × 10 (decimal × power of 10, 5.NBT.A.2, G5) -> 3 kg = 3,000 g (G4 measurement)
- [practice-level] warm4 box 4: round 3.468 to 1 decimal place (thousandths, G5) -> minutes from 2:45 to 3:30 = 45 (G3/G4 time); guide Rotate line, warm strands and tier2 updated
- [support] support cards on 20 problems + 4 warm4_guides; the problems' own tools kept (share bars total/groups/each, fraction bars, column ÷ / ×); warm-up tools: multchart 56 ÷ 8 + share bar, convert kg-g, mixed numbers 11 quarters + fraction bar, clock 2:45 to 3:30
- answers recomputed (300; 4; 6; 5; 25; QR 66; 24; 240; 343 g; QR 45; 7; 21; 18; 60; a) 27; 7; 150; True False; 120; 200 m): correct; fractions render stacked
- audit 0 missing, check_layout 0 FAIL

## G5_Generate_two_sequences
- mode r7-additions-only; check_layout before edit: 1 FAIL (p1 Warm-up 3 calc cell 43% not grid paper; round 7 owns layout, no layout changes made)
- [practice-level] warm4 box 2: coordinates of B (5.G.A.1, G5) -> round 5,349 to the nearest hundred = 5,300 (G4 place value); guide warm-up line and warm ell updated
- [wording-sped-ell] check B "What is the rule?" -> "Write the rule."; ido 3 "What do you notice?" -> "Complete the sentence."; wedo 4 had no command -> "... Fill in the table."; youdo "Is Tiny correct?" -> "Circle Yes or No."; youdo "What is the corresponding term ...?" -> "Find the corresponding term ..."
- [tools] no problem had a Tools row -> sequence tables (data table, rows A and B, the terms to find tap-to-show), number lines with the rule's jumps, rule tables × n (rule hidden) for the column link, equal groups wheels, coins QR 8, bar 2 × 35
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (datatable sequences, numberline jumps, hundred square multiples, ruletable × n, multchart; warm-up multchart 6 × 9, number line 5,300 to 5,400, share bar 35 ÷ 5, column 4,750 + 3,080)
- answers recomputed (16; add 5; 3; 9 12; 3 6 9 12 / 6 12 18 24; × 2; × 2; × 5; 2 times, half; × 3; 15 20; × 3; × 2; add 6 add 12 × 2; No × 3; 3 4 / 8 12 16, 4; 70; add 8; 0 4 8 12 / 0 8 16 24; 2): correct
- audit 0 missing, check_layout 1 FAIL (same item as before the edit, round 7: Warm-up 3 calc cell, now 39%)

## G5_Introduction_to_the_ratio_symbol
- mode r7-additions-only; check_layout before edit: 1 FAIL (p2 I Do 1 picture 42% of the free height; round 7 owns layout, no layout changes made)
- [practice-level] warm4 box 2: "For every 1 red, there are 3 blue" (ratio = today's skill, G6) -> ⅗ + ⅕ = ⅘ (G4 fractions)
- [practice-level] warm4 box 3: area of a triangle (G6) -> 5 km = 5,000 m (G4 measurement); strands, guide Rotate line and warm tier2 updated
- [repeat] exit 2 "True or False: 2 : 3 is the same as 3 : 2. Explain." repeated We Do 3 -> "4 : 1 is the same as 1 : 4" (guide exit line updated)
- [wording-sped-ell] check A "For every 1 yellow, how many red?" -> "... find the number of red."; youdo 8 "1. How many groups of 3? 2. How many blue pens?" -> "1. Find the number of groups of 3. 2. Find the number of blue pens."
- [tools] barmodel mode "parts" (not a tool mode) on 6 problems and generic counters n (one color, the ratio cannot show) on 10 -> picture counters with the problem's two colors and counts, part-whole bars with each part, double-number-line data tables with the blanks tap-to-show, rule tables × 4 / × 5 / × 2, grouping bar 15 ÷ 3 + equal bar 5 × 5, factor pairs 6 and 9
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (objects two colors, partwhole bars, datatable, ruletable, factorpairs; warm-up multchart 9 × 8, fraction bar fifths, convert km-m, column 4,826 + 3,597)
- answers recomputed (2; 2; 3; 3 : 2 2 : 3; 3 : 5 : 2; 4 : 5; 10 15; False; b) 2 : 6; 5 : 3; 2 : 7; 1 : 4; 2 : 4 : 1; boats 9 12 cars 8 16; a c; T F T; 5 groups 25; 4 : 5 5 : 4; False): correct
- audit 0 missing, check_layout 1 FAIL (same as before the edit, round 7)

## G5_Mental_calculations_and_estimation
- mode r7-additions-only; check_layout before edit: 0 FAIL (no layout changes made)
- [repeat] warm4 box 3: round 46,280 to the nearest 1,000 (4.NBT.A.3 is in today's CCSS line: estimating by rounding) -> 3 hours = 180 minutes (time); guide Rotate line and warm tier2 updated
- [fraction-slash] warm4 box 4: "3/8 + 4/8 =" and answer "7/8" (slash in the box, slide and answer) -> ⅕ + ⅗ = ⅘ (stacked, G4)
- [tools] check B (double 18) had a place value chart of 18 only and youdo 1 a chart of the answer 73 -> bundles + equal bar 2 × 18; bundles 25 and 48 + number line 25 → 65 → 73; check A number line now marks 39; wedo 4 array 7 × 30; prices: number line in thousands to 93,000
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (number lines with each strategy's jumps, bundles, arrays, coins QR 128, place value chart 93,000; warm-up multchart 9 × 7, factor pairs 51 + array 3 × 17, convert h-min, fraction bar fifths)
- answers recomputed (40; 36; 53; 52; 5; 180; 59; 2; 300; 210; 60 13 73; QR 130 QR 128; T F T; QR 4.01; b) 400; QR 93,000; 460; less; 92; 600): correct
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- Scratchpad dir is shared by all qw7 reviewers of this session (same session id): another reviewer's scratch head.py overwrote mine mid-run and was appended into g5_form_ordered_pairs.py (caught by the import check and repaired). Proposed: give each reviewer its own scratch subfolder in BRIEF.md (e.g. $SCRATCH/bNN/).
- player tools: barmodel has no "parts" mode (defs/_yb63.py-style BAR helpers in G5_Introduction_to_the_ratio_symbol used it; fixed in the def); ruletable rules like "5 −", "12 − 3 ×", "× b + b" do not parse (G5_Find_pairs_of_values; fixed in the def). Other defs may use these: grep defs for '"mode": "parts"' and ruletable rules that start with a number.

COUNTS reviewed=12 found=60 fixed=60 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=5, teacher-notes=1, omission=1, fraction-slash=3, money=0, layout-overflow=1, layout-fill=0, layout-pages=0, work-area=1, ccss-test-type=0, spelling-style=1, repeat=6, other=0, support=12, practice-level=18, tools=11

---
# b07_log.md
# qw7 b07 log

## G5_Metric_measures
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 4: 324 × 26 (3-digit × 2-digit, 5.NBT.B.5) -> 34 × 26 = 884 (G4 2-digit × 2-digit)
- [tools] door estimate (We Do 2) and Tiny's desk (We Do 3) had a 15 cm ruler -> convert m-cm / km-m with rows [1, 2]; "circle all units of length" and "write the best unit" had a ruler / km-m table -> unit chart table (Length / Mass / Capacity); pencil ruler now ends at 15 cm; spoon / door / car true-false -> jug 5 mL, m-cm 2, t-kg; Eva and Huan -> km-m rows [1, 100] + number line 0 to 1,000, t-kg + kg-g rows; every convert tool now has rows
- [support] support cards on 19 problems + 4 warm4_guides (real objects: 1 kg bag, meter stick, 1 L bottle, glass and jug, paper clip; unit chart, number line, scale dial, own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Miles_and_kilometres
- r7 baseline check_layout: 1 FAIL (p3 I Do 3 answer box on a different line; round 7 owns layout, unchanged)
- [practice-level] warm-up box 3: 4.6 × 10 (5.NBT.A.2) -> compare 0.46 ___ 0.6 (G4 4.NF.C.7)
- [tools] prereq 5 × 4 and 8 × 4 had generic grid paper -> multchart hit + array; I Do 1, You Do 1 and 3 had no tools -> mile / km compare bars and miles-km table rows [5]
- [support] support cards on 20 problems + 4 warm4_guides (5-mile and 8-km paper strips laid end to end, scaled by the problem's factor; double number line / ratio table, own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 1 FAIL (same as before the edit: r7 layout)

## G5_Mixed_questions_with_fractions
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 2: 3/4 ÷ 3 (fraction ÷ whole, 5.NF.B.7; also a You Do item) -> 5/8 − 2/8 = 3/8 (G4)
- [practice-level] warm-up box 4: 2.5 × 4 (5.NBT.B.7) -> compare 0.7 ___ 0.65 (G4); guide Warm-up rotate line updated
- [math] I Do 1 step 3 "Double it: 7 18/10 = 7 4/5 m" (3 9/10 × 2 is 6 18/10) -> "6 18/10 = 7 8/10 = 7 4/5 m"
- [tools] I Do 2, You Do ★★★ 8 and both exits had no tools -> fraction bars / mixed numbers with their values; You Do ★★★ 7 share bar got its answer and a second step bar (16 in 4)
- [support] support cards on 19 problems + 4 warm4_guides (fraction strips, folded paper, area models, counters for 2/3 of 24; own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Multiplication_as_scaling
- r7 baseline check_layout: 0 FAIL
- [repeat] You Do ★★ 6 "A: 3/8 × 1/2, B: 3/8 × 1/3" was the same problem as the inserted ★★★ test item -> ★★ now "A: 4/5 × 1/4, B: 4/5 × 1/2" (answer B; note, frame and tools updated)
- [practice-level] warm-up box 3: 4 + 3 × 5 (order of operations, 5.OA.A.1) -> 5,204 − 1,368 = 3,836 (G4); guide strands and warm_guide updated
- [support] support cards on 21 problems + 4 warm4_guides (cube trains scaled: copies for × 2 / × 3, folded parts for × 1/2, 3/4; start bar and scaled bar, own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Multiply_decimals_by_decimals
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 2: 4.7 + 2.85 (decimal addition, 5.NBT.B.7) -> compare 0.8 ___ 0.75 (G4)
- [teacher-notes] We Do 2, You Do ★★ 4 and ★★★ 6 notes counted decimal places ("1 + 1 = 2 decimal places", "3 places in all") -> tenths × tenths = hundredths reasoning (12 tenths × 25 tenths = 300 hundredths, etc.)
- [tools] no problem had tools -> every problem preloaded (decimal grid shaded / shaded2 for the two factors, column 12 × 25, 24 × 15, place value chart of the product, QR notes and coins)
- [support] support cards on 15 problems + 4 warm4_guides (hundred grid with colored strips for columns and rows, area model on grid paper, QR money; own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Multiply_decimals_by_integers
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 2: 0.45 × 10 (5.NBT.A.2) -> round 3,762 to the nearest 100 = 3,800 (G4); strands updated
- [teacher-notes] You Do ★★ 6 note "5.2 has 1 decimal place: 20.8" -> "52 tenths × 4 = 208 tenths = 20.8"
- [tools] no problem had tools -> every problem preloaded (place value chart O t h with the decimal, column method a × b, equal-groups bar, number line jumps of 0.6 / 0.7)
- [support] support cards on 20 problems + 4 warm4_guides (place value counters in equal rows with exchanges, area model, estimate on a number line; own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Multiply_fractions_by_fractions
- r7 baseline check_layout: 0 FAIL
- [repeat] exit 1 "1/4 × 1/3" repeated We Do 1 -> 1/5 × 1/2 = 1/10; exit 2 "3/8 × 2/5" repeated You Do ★★ 5 -> 3/4 × 2/9 = 6/36 = 1/6; exit notes and guide exit lines updated
- [practice-level] warm-up box 3: 4.6 − 1.25 (decimal subtraction, 5.NBT.B.7) -> 4,600 − 1,250 = 3,350 (G4); strands and warm_guide tier2 updated
- [wording-sped-ell] prereq 3 response "Top AND bottom" -> "Numerator AND denominator"
- [tools] prereq 3, You Do ★★ 5 and 6, both exits had no tools -> grids sized to the denominators, multchart; garden ★★★ got both grids (4 by 2, 3 by 8)
- [support] support cards on 19 problems + 4 warm4_guides (fold a paper square into columns and rows, count the parts shaded twice; area model; own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Order_of_operations
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up checked: 9 × 7, factors of 12, 3,000 − 1,275, 2 km 80 m (all G4): no change
- [tools] You Do ★★ 4 (brackets) and both exits had no tools -> part-whole bar 35 − 27, arrays, column 13 × 9 and 117 + 25
- [support] support cards on 20 problems + 4 warm4_guides (counters in rows: build the × or the brackets part first; number line for same-level left to right; QR notes for Dora; own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Read_and_interpret_pie_charts
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 4: mean of 3, 5 and 7 (mean is G6) -> perimeter of a square with sides of 6 cm = 24 (G4); strands and warm tier2 updated
- [tools] We Do 3 table showed the answers 24 and 36 -> "?" cells with answers + share bars 64 ÷ 8, 96 ÷ 8; You Do ★★★ 7 generic grid -> share bars 40 ÷ 4 and 80 ÷ 4; You Do ★★★ 8 grid -> share bar 30 ÷ 2
- [wording-sped-ell] You Do ★★ 6 tell "divide top and bottom" -> "divide the numerator and the denominator"
- [support] support cards on 19 problems + 4 warm4_guides (paper circles cut into the chart's equal parts, counters shared into the parts; bar of the total in parts; own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Read_write_decimals_thousandths
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up checked: 7 × 8, shaded 3/8, 4,325 + 1,248, area 6 by 4 (all G4): no change
- [tools] You Do ★★ 8 (4.09 in words) and exit 2 had no tools -> place value chart + decimal grid; exit 2 place value chart 2.375
- [support] support cards on 22 problems + 4 warm4_guides (base 10 with the big cube as 1 whole: flat = tenth, rod = hundredth, small cube = thousandth; place value chart O t h th, hundred grid; own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Solve_multi_step_problems
- [practice-level] warm-up box 3: 0.3 × 4 (5.NBT.B.7) -> 0.3 = ___ hundredths (30, G4 4.NF.C.5); guide Warm-up rotate line updated
- [support] support cards on 19 problems + 4 warm4_guides (counters / cubes for each step, bar models for each step with the problem's numbers, QR notes, clock for 15 minutes to 1 hour); tools preloaded (existing problem tools were already preloaded)
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL (1 WARN: warm-up box 3 35% empty)

## G5_Subtract_mixed_numbers
- r7 baseline check_layout: 0 FAIL
- [practice-level] warm-up box 2: 2 2/3 + 1 1/6 (unlike denominators: today's cluster 5.NF.A.1) -> 2 2/6 + 1 3/6 = 3 5/6 (G4 like denominators)
- [practice-level] warm-up box 3: 5.4 + 2.75 (decimal addition, G5) -> 4,375 + 2,846 = 7,221 (G4); strands and warm_guide updated
- [support] support cards on 20 problems + 4 warm4_guides (whole and fraction strips in the common denominator, break 1 whole when the parts are not enough; number line counting up; each card worked from the problem's own numbers); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## G5_Volume_of_composite_solids
- [practice-level] warm-up box 3: 2.5 × 4 (5.NBT.B.7) -> compare 0.9 ___ 0.85 (G4)
- [practice-level] warm-up box 4: 2 + 3 × (8 − 4) (order of operations, 5.OA.A.1) -> 6,003 − 2,478 = 3,525 (G4); guide rotate line, warm_guide strands and tier2 updated
- [tools] prereq 3 (5 × 2 × 6) generic multchart -> multchart hit 10 × 6 + volume explorer 5 by 2 by 6
- [support] support cards on 19 problems + 4 warm4_guides (build prism A and prism B with linking cubes in 2 colors, count each, join; sketch with A and B colored, part-whole bar A + B; own dimensions); tools preloaded
- answers all recomputed: correct
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- none

COUNTS reviewed=13 found=45 fixed=45 by type: math=1, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=2, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=3, other=0, support=13, practice-level=14, tools=10

---
# b08_log.md
# qw7 b08 log

## K_20_30_40_and_50
- r7 baseline check_layout: 0 FAIL
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (tenframe counts/frames, bundles tens/ones, numberline 0 to 50 in 10s with the problem's marks, numbertrack with the gaps hidden, compare 20 and 19)
- [tools] both exit notes had no tools -> tenframe 40 + bundles 4; bundles 5 + numberline marks 40, 50
- practice level: warm-up has no operations (dice 5, ribbons, count back from 10, number line to 20); unchanged
- audit 0 missing, check_layout 0 FAIL (same as before the edit)

## K_Add_subtract_within_5_column
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded
- [tools] every problem's tools were counters/tenframe with only the total (e.g. counters 4 for 3 + 1) -> column method with the problem's op/a/b, two-color dot cards with the 2 parts, ten frame with the start number; missing number 2 + ? = 5 gets tenframe 2 + numbertrack 0 to 5 with 3, 4, 5 hidden; the sign check (prereq 3) had no tools -> tenframe 4
- practice level: warm-up has no operations (triangle, 4 or 7, 8 dots, 47 to 50); unchanged
- audit 0 missing, check_layout 0 FAIL

## K_Addition_add_more
- r7 baseline check_layout: 2 FAIL (5/4 pages, renderer could not keep the cap; round 7 owns layout, unchanged)
- [teacher-notes] exit 1 steps said "Write 2 and 8." but the frame is 6 + 2 = [box] (one box) -> "Write 8."
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (two-part dot cards on a ten frame, numberline 0 to 10 with the start and its jumps, rekenrek 5, 1 dh coins, coins 5/10/1 dh, bundles 2 tens 7, pvchart T O 27)
- practice level: all sums within 10; warm-up has no operations; unchanged
- audit 0 missing, check_layout 2 FAIL (same as before the edit: r7 layout)

## K_Addition_add_together
- r7 baseline check_layout: 2 FAIL (5/4 pages, renderer could not keep the cap; round 7 owns layout, unchanged)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (two-part dot cards, partwhole with the problem's whole/parts and "?", tenframe, numbertrack 15 to 18, compare 12 and 18, bundles 4 tens 2, pvchart 42)
- practice level: all sums within 10; warm-up has no operations; unchanged
- audit 0 missing, check_layout 2 FAIL (same as before the edit: r7 layout)

## K_Addition_problems
- r7 baseline check_layout: 1 FAIL (Extra Practice 3 pages, cap 2; round 7 owns layout, unchanged)
- [practice-level] warm-up box 4: 1 less than 70 = 69 (crosses a ten, above K practice level) -> 1 less than 9 = 8 (slide and answer updated; strand "1 less" kept)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (two-part dot cards, barmodel partwhole with the parts and unit, numberline 0 to 10 with the start and jumps, partwhole 5 = 3 + ?, 10 = 9 + ?, hundred 51 to 70 with 63 hidden, numbertrack 5 to 10 at 9)
- audit 0 missing, check_layout 1 FAIL (same as before the edit: r7 layout)

## K_Build_and_draw_shapes
- [support] support cards on 19 problems + 4 warm4_guides (straws and play dough, geoboard, dot paper; own shapes and stick counts); tools preloaded (shapes2d with the problem's shape and sides/vertices, a turned triangle, grid sized for each drawing, dots)
- practice level: warm-up box 1 4 + 1 = 5 (within 5); unchanged
- audit 0 missing, check_layout 0 FAIL

## K_Compare_numbers
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (compare with each pair, ten frames 8 and 6, 7 and 7, 6 and 0, numbertrack 0 to 10 with the problem's marker, numcards)
- [tools] prereq 3 (the less-than sign) and both exit notes had no tools -> compare 3 and 7; compare 3/8 and 7/7; numbertrack marker 8
- practice level: warm-up box 3 4 + 1 = 5 (within 5); unchanged
- audit 0 missing, check_layout 0 FAIL

## K_Compare_numbers_to_20
- r7 baseline check_layout: 1 FAIL (Extra You Do 8 picture 44% of its cell; round 7 owns layout, unchanged)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (2 ten frames for each number, numberline 0 to 20 with both numbers marked, compare, bundles 1 ten 3, patternmaker AB, numberline 10 to 20 with 16 as "?")
- [tools] both exit notes had no tools -> compare 15 and 13 + numberline; numberline 12, 15 + ten frames
- practice level: warm-up box 3 9 − 1 = 8 (within 10); unchanged
- audit 0 missing, check_layout 1 FAIL (same as before the edit: r7 layout)

## K_Compose_shapes
- [support] support cards on 19 problems + 4 warm4_guides (paper shapes to join, fold and cut; trace and color the pieces); tools preloaded (tangram with square/triangle outline, pattern blocks with the problem's pieces and outline, grid sized to the shape, shapes2d)
- practice level: warm-up box 1 5 − 1 = 4 (within 5); unchanged
- audit 0 missing, check_layout 0 FAIL

## K_Count_from_50_to_100
- [support] support cards on 20 problems + 4 warm4_guides (tens rods and cubes: add or take 1 cube, swap 10 cubes for a rod at each new ten; tracks and hundred square, own numbers); tools preloaded (bundles with the start number, numbertrack with the problem's gaps hidden, hundred window, numcards 78 to 83 shuffled)
- practice level: warm-up has no operations (count 7, square, 14 or 19, count in 10s); unchanged
- audit 0 missing, check_layout 0 FAIL

## K_Count_objects
- r7 baseline check_layout: 0 FAIL
- [tools] objects tools used kinds the tool does not have ("bear", "crayon", "frog") -> bear is "teddy"; crayons and frogs open counters with the problem's number (label names them)
- [tools] both exit notes had no tools -> objects 7 (counters for crayons); tenframe 9
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded (objects/counters with the problem's count, tenframe, dot cards 5, numbertrack 6 to 9 and 17 to 20, shapes2d triangle vertices, bundles 2 tens 3, pvchart 23)
- practice level: warm-up has no operations; unchanged
- audit 0 missing, check_layout 0 FAIL (same as before the edit)

## Needs shared fix
- none (all support cards added in the defs; the r7 page-cap FAILs in K_Addition_add_more, K_Addition_add_together, K_Addition_problems and K_Compare_numbers_to_20 are round 7 layout, unchanged)

COUNTS reviewed=11 found=19 fixed=19 by type: support=11, tools=6, practice-level=1, teacher-notes=1, math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0

---
# b09_log.md
# qw7 b09 log

## K_Describe_position_forwards_and_backwards
- r7 baseline check_layout: 0 FAIL (2 WARN)
- [tools] prereq 1 (circle left of square) and prereq 3 (car faces →) had a generic position tool -> grid map track pre-loaded with the circle and square / the car facing right; exit 1 and 2 had no tools -> grid map track with the car / bus, start, facing and goal
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (gridmap 1-row track with start, facing, goal per problem; numbertrack; turns; dotcards 7, unitmeasure ribbons, tenframe 10 and 3, fingers 7)
- practice level checked: warm-up within K (count 7, compare length, 13, 7 − 3): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Doubles
- [practice-level] warm-up box 3: circle the smaller of 16 and 11 (G1 compare) -> 9 and 6 (K.CC.C.7, within 10); slide auto from the item
- [support] support cards on 17 problems + 4 warm4_guides; tools preloaded (dotcards domino parts per problem, tenframe count, counters in 2 equal rows, fingers, numbertrack 7 to 14; warm: cubes 6, shapes2d, compare 9/6, hundred square window 71 to 90 + bundles 7 tens 9 ones)
- audit 0 missing, check_layout 0 FAIL

## K_Fact_families_the_eight_facts
- r7 baseline check_layout: 0 FAIL (3 WARN)
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (partwhole / factfamily / bar model with each problem's whole and parts, counters, tenframe, numbertrack; warm: counters 6, shapes2d, tenframe 6 + numbertrack, hundred square window 71 to 90 + bundles 7 tens 9 ones)
- practice level checked: warm-up count 6, square, 6 + 3, after 79 (K level): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Find_a_half_of_an_object_or_a_shape
- [practice-level] warm-up box 4: circle the bigger of 23 and 32 (G1 place value) -> 6 and 9 (K.CC.C.7); slide updated
- [tools] We Do 4 and You Do ★★ 6 (draw the other half on squared paper) had a generic grid tool -> grid 8 × 7 like the picture
- [support] support cards on 19 problems (fold paper copies, lay one part on the other; draw and color one half) + 4 warm4_guides; tools preloaded (shapes2d with the shape and its fold lines, fraction bar of 2 halves, grid 8 × 7; warm: tenframe 10 + partwhole 6 and 4, unitmeasure 2 lines, numbertrack 20 to 15 + rekenrek, compare 6/9)
- audit 0 missing, check_layout 0 FAIL

## K_Groups_of_tens_and_ones
- [practice-level] warm-up box 3: circle the bigger of 18 and 13 (G1) -> 7 and 4 (K.CC.C.7); slide auto from the item
- [support] support cards on 17 problems (bundles of 10 straws counted in 10s then on; rods and squares drawn) + 4 warm4_guides; tools preloaded (bundles tens/ones and pvchart T O with each number, tenframe 10 + 4, hundred square windows; warm: balls 6, shapes2d, compare 7/4, partwhole 5 = 3 + 2)
- audit 0 missing, check_layout 0 FAIL

## K_Measure_length_using_objects
- [other] warm-up box 4 "Circle the shorter pencil" practised today's domain (length, K.MD) and repeated Check B (longer ribbon) -> "Add. 4 + 2 = ___" with a ten frame of 4 red and 2 yellow (strand Add); warm_domains, guide "Rotate:" line and warm_guide tier2 updated
- [tools] problem tools were a generic {"k": "cube", "n": ...} or missing (I Do 2, We Do 2 to 4, You Do 4 to 8, prereq 2) -> Measure with units tool pre-loaded with each problem's object, its length in cubes or paper clips, ends not lined up for the "start level" problems
- [support] support cards on 19 problems (lay real cubes / clips end to end from a level start; draw the object and its units) + 4 warm4_guides; tools preloaded
- audit 0 missing, check_layout 0 FAIL

## K_Missing_number_problems
- [support] support cards on 16 problems (counters on a part-whole mat: count the whole, move the known part, count the rest; hops on a floor number line; draw and cross out dots) + 4 warm4_guides; tools preloaded (partwhole with the "?" part and its answer, numberline 0 to 10 with the problem's jumps, tenframe, counters; warm: tenframe 8, unitmeasure 2 lines, hundred multiples of 10 + bundles, numberline 0 to 100 with a "?" at 90)
- practice level checked: warm-up count 8, length, count in 10s, number line to 100 (K counting): no change
- audit 0 missing, check_layout 0 FAIL

## K_Partition_into_tens_and_ones
- r7 baseline check_layout: 0 FAIL (PASS)
- [tools] exit 1 and 2 had no tools -> bundles + part-whole pre-loaded (35 = 30 + 5; 34 = 4 + 30); We Do 4 (50) got the part-whole 50 and 0 next to the bundles
- [support] support cards on 19 problems (rods and cubes slid from the whole into a tens part and a ones part; draw rods and squares, write what the rods are worth) + 4 warm4_guides; tools preloaded (partwhole, bundles, pvchart T O with each number; warm: apples 6, numbertrack 17 to 20 + bundles 1 ten 9 ones, turns quarter, fingers / partwhole 7 = 4 + 3)
- [other] warm-up boxes 1 and 2 are both "Counting" (count 6 apples; after 19) -> not fixed: r7 lesson, a new strand item could change the page 1 layout; for round 7
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Patterns_with_2D_and_3D_shapes
- r7 baseline check_layout: 0 FAIL (10 WARN)
- [practice-level] warm-up box 3: 9 + 2 = 11 (past 10) -> 7 + 2 = 9 (count on within 10); slide and warm tier2 hint updated
- [tools] exit 1 and 2 had no tools -> pattern maker AAB / AB + the 2D shapes; 3D shape tools named "pyramid" (not a tool shape) -> "square pyramid"
- [support] support cards on 19 problems (real shapes in a row, a hoop round each repeating unit, say what comes next; draw and ring the unit) + 4 warm4_guides; tools preloaded (patternmaker with the problem's unit and blanks, shapes2d / shapes3d with the problem's shapes; warm: balls 7, unitmeasure pencils A and B, numbertrack from 7 + tenframe, shapes3d cube / sphere / cone)
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Recognise_a_half_of_an_object_or_a_shape
- [tools] Check C (whole cookie) had a generic counters tool -> 2D circle + fraction bar of 2 parts both shaded (the whole); You Do ★★★ 7 (4 strips, 2 shaded) had a generic grid -> fraction bar 4 parts, 2 shaded + rectangle
- [support] support cards on 19 problems (cut paper copies on the line, lay one part on the other; color the 2 parts, ring the equal ones) + 4 warm4_guides; tools preloaded (shapes2d with the shape and its fold lines, fraction bar 2 halves / 2 parts not shaded, 4 strips; warm: fingers / partwhole 8 = 5 + 3, tenframe 9, shapes2d, hundred multiples of 10 + bundles)
- practice level checked: warm-up 5 + 3, count 9, triangle, count in 10s to 40 (K): no change
- audit 0 missing, check_layout 0 FAIL

## K_Recognise_and_name_2D_shapes
- r7 baseline check_layout: 2 FAIL (p1 Check A picture off center + crosses its cell edge by 21.5 mm; round 7 owns layout)
- [practice-level] warm-up box 3: circle the bigger of 12 and 17 (G1) -> 6 and 8 (K.CC.C.7); slide and warm tier2 hint updated
- [tools] I Do 1, You Do 6 and 7 shapes2d tools had a top-level "rotate" (not a tool field) -> shape objects {name, rotate} (and regular: false for the long thin triangle); the color-by-key test problem had a generic {"k": "shapes2d"} -> the 4 key shapes plus a turned square and a standing rectangle
- [support] support cards on 20 problems (sticks laid on each side and counted, turn the card back, play-dough prints of 3D faces; draw, number the sides, ring) + 4 warm4_guides; tools preloaded (shapes2d with the problem's shapes and turns, shapes3d with faces2d; warm: fingers / partwhole 5 = 3 + 2, tenframe 8, compare 6/8, hundred multiples of 10 + bundles)
- audit 0 missing, check_layout 2 FAIL (same as before the edit: r7 layout, p1 Check A)

## Needs shared fix
- none from this batch. (Seen in passing, not mine: `python3 -c "import lessons"` printed "skipped defs/g5_form_ordered_pairs.py: NameError: name '_sup' is not defined" during my last run; another reviewer's file, probably mid-edit.)

COUNTS reviewed=11 found=25 fixed=24 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=2 (1 not fixed: r7 warm strands), support=11, practice-level=5, tools=7

---
# b10_log.md
# qw7 b10 log

## K_Represent_objects
- r7 baseline check_layout: 0 FAIL (2 WARN)
- [tools] You Do ★★★ 7 (domino 5 and 6): dotcards n 11 (tool max 10) -> two ten frames 5 and 6; You Do ★★★ 8: objects kind "cookie" (not a tool kind) -> counters 10 + ten frame 10; exit 1 and 2 had no tools -> cars 7 + ten frame 7; ten frame 5
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded (objects with the problem's kind and count, tenframe count, dotcards domino parts, numbertrack, counters, shapes2d square corners)
- practice level checked: warm-up within K (count 7, corners of a square, count on to 17, 3 and 2): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Sort_2D_shapes
- [tools] check C and exit 2 shapes2d used a top-level "rotate" (not a tool field) -> shapes [{"name": "square", "rotate": 45}]
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (shapes2d with each problem's exact shapes and turns, sides shown; hoops as colored cubes; fingers 5, unitmeasure 2 lines, numbertrack around 29 and 50 to 47, bundles 2 tens 9 ones)
- practice level checked: warm-up within K (5 − 1, shorter line, after 29, count back from 50): no change
- audit 0 missing, check_layout 0 FAIL

## K_Sort_count_find_total
- r7 baseline check_layout: 0 FAIL (2 WARN)
- [tools] You Do ★★ 7 and ★★★ 9: hundred "end": 20 (end is 100 or 120 only) -> hundred window [1, 20] with 12 shaded; check B, We Do 4 and You Do ★★★ 8 had no tools -> picture counters pre-loaded with each hoop's things
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (objects with each group's kind, count and color, cubes for kinds the tool lacks; dotcards frame with the 2 parts, tenframe 1 or 2 frames, compare, numbertrack)
- practice level checked: warm-up within K (3 + 2, 12 or 18, count back from 15, 10 and 6): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Sort_objects
- r7 baseline check_layout: 0 FAIL (4 WARN)
- [other] ccss was empty -> "K.MD.B.3" (classify objects into categories)
- [tools] We Do 4 (buttons) and You Do ★★ 5 (dogs, cats) had a bare {"k": "objects"} -> pre-loaded with the hoops' groups (colored cubes for kinds the tool lacks); You Do ★ 1 apples only -> apples 3 + 4 green (pears); You Do ★ 3 three red balls -> 3 big and 3 small balls in 3 colors; You Do ★★★ 8 counters 7 -> leaves 4 green, 3 orange; exit 1 one circle -> 3 stars in 3 colors + 3 circles
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (objects with each problem's kinds, colors and sizes; shapes2d with each problem's shapes; compare 2 and 5; numbertrack 5 to 10)
- practice level checked: warm-up within K (count 4, circle, 2 or 5, 6, 7, 8): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Subtraction_find_a_part
- r7 baseline check_layout: 0 FAIL (2 WARN)
- [tools] every partwhole tool with a missing part sent null (not a tool value) -> "?" with the answer (PW helper in the def); check B and We Do 2 had no tools -> partwhole 9 = 5 + 4; partwhole 5 = 2 + 3 and a bar model 5, 2, ?
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (partwhole whole/part/"?", dotcards frame with the 2 parts, bar model, tenframe, numbertrack; warm: shapes2d, unitmeasure pencils 5 and 8, compare 14 and 11, numbertrack 12 back to 8)
- practice level checked: warm-up within K (triangle, longer pencil, 14 or 11, count back from 12): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Subtraction_finding_the_difference
- r7 baseline check_layout: 0 FAIL (4 WARN)
- [tools] We Do 4 and You Do ★★★ 7 (Tiny has 2 / 4 more than Kay): compare bar model had the difference as the unknown -> difference given (2, 4), Kay's bar "?" with answer 4 / 8; exit 1 and 2 had no tools -> compare bar models Mo 5 / Ali 9 and 8 / 3
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded (compare bar model with both amounts, numbertrack from the smaller to the bigger number, cube towers (unitmeasure height) for the tower problems; warm: cubes 6, shapes2d, compare 17 and 12, numbertrack 56 to 61, bundles 5 tens 9 ones)
- practice level checked: warm-up within K (count 6, circle, 17 or 12, after 59): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_Subtraction_on_a_number_line
- [layout-overflow] page 1: check B and C ran 12.6 mm below the page body (5 FAIL before any edit; the renderer could not keep page 1 on its page) -> warm-up box 1 picture: 10 counters on a ten frame (width-scaled, 35 mm tall) -> 10 counters in rows of 7 and 3 (same count, flatter picture); page 1 now fits
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (numberline 0 to 10 with the start marked and the problem's jumps back, counters, numbertrack counting back; ★★★ missing start: number line with 4 marked, 5 jumps forwards, 9 as a "?" mark; warm: counters 10 in rows of 7, unitmeasure 3 lines, numbertrack 26 to 31, bundles 2 tens 9 ones, numberline 0 to 100 in tens)
- practice level checked: warm-up within K (count 10, longest line, 27 to 30, arrow on 30): no change
- audit 0 missing, check_layout 0 FAIL

## K_Subtraction_take_away_How_many_left
- [tools] You Do ★ 2 (5 cubes − 4 cubes) had a bare {"k": "cube"} -> picture counters: 5 blue cubes (with the partwhole 5, 4, ?)
- [support] support cards on 20 problems + 4 warm4_guides; tools preloaded (tenframe or counters with the whole, partwhole whole / taken away / "?" left, bar model for the 2-step stories; warm: counters 8, compare 16 and 13, numbertrack 38 to 41, bundles 3 tens 9 ones, partwhole 9 = 5 + ?)
- practice level checked: warm-up within K (count 8, 16 or 13, 38 to 41, 9 = 5 + ?): no change
- audit 0 missing, check_layout 0 FAIL

## K_Subtraction_take_away_cross_out
- [tools] I Do 1 (birds), We Do 1 (children), You Do ★ 1 (frogs): the picture-counter kind fell back to counters, so the tools row was the same counters twice -> counters + partwhole (whole, taken away, "?"); exit 1 and 2 counters only -> + partwhole 6, 4, ? and 5, 3, ?
- [support] support cards on 18 problems + 4 warm4_guides; tools preloaded (tenframe with the whole, partwhole whole / taken away / "?", cubes 5 for the 5 − 4 test item; warm: stars 7, shapes2d, numbertrack 0 to 20 + compare, bundles 7 tens, hundred square tens)
- practice level checked: warm-up within K (count 7, triangle, 13 / 20 / 8, 7 tens): no change
- audit 0 missing, check_layout 0 FAIL

## K_Tens_to_100
- r7 baseline check_layout: 0 FAIL (6 WARN)
- [tools] You Do ★ 3 (4 full ten frames) had one ten frame of 10 -> bundles 4 tens + ten frame; We Do 3 (table 60, 80, 9 tens) had only 6 tens -> bundles 6, 8 and 9 tens
- [support] support cards on 19 problems + 4 warm4_guides; tools preloaded (bundles with the problem's tens and ones, number line 0 to 50 / 100 in tens with the jumps, hundred square with the multiples or the number shaded; warm: tenframe 8, shapes2d, compare 36 and 63 + bundles, number line in tens with 30 as "?")
- practice level checked: warm-up within K (count 8, triangle, 36 or 63, count in 10s): no change
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## K_The_number_line_to_50
- r7 baseline check_layout: 0 FAIL (3 WARN)
- [support] support cards on 17 problems + 4 warm4_guides; tools preloaded (number lines with the problem's start, end and step and the missing numbers as tap-to-show "?" marks, hundred square window with the missing numbers shaded, bundles for the 10s lines, floor-line jumps for less than / greater than; warm: cars 8, shapes2d, 10s line with 40 as "?", unitmeasure towers 3 and 6)
- practice level checked: warm-up within K (count 8, triangle, 10, 20, 30, 40, taller tower): no change
- no content errors found (answers, pictures and tools checked; existing tools already pre-loaded)
- audit 0 missing, check_layout 0 FAIL (same as before: r7 lesson, no layout change)

## Needs shared fix
- none (every guide here is a plain _gd string, so the support cards are appended in each def; no helper change needed)
- note for the lead: K_Subtraction_on_a_number_line had 5 check_layout FAILs (page 1 overflow) before any edit in this round; fixed in the def by a flatter warm-up picture

COUNTS reviewed=11 found=34 fixed=34 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=1, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=1, support=11, practice-level=0, tools=21

---
# b11_log.md
# qw7 b11 log

## PK_1_less
- full review: every answer recomputed (warm 4 fingers, empty bucket, ball under, teddy; check 2, 4 buns fewer; I Do 4, 3; We Do 2, 2, 3, 0; You Do 2 left, 3, 5-4 and 3-2, 2 dots; exit 4 and 2), pictures match the counts, no slash fractions, no decimals, no money, US spelling; no CCSS test types listed for this id
- [wording-sped-ell] You Do 1 to 4 "How to do it": one string "1. Count the balloons: 3. 2. Cross out 1. ..." showed on the slides split at every "3." / "1." (numbers lost: "Count the balloons:", "2. Cross out") -> steps as lists with the numbers kept
- [teacher-notes] no problem had an Introduce line or tools -> intro sentence + pre-loaded tools on all 13 problems
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe 1 frame with 5/4/3/1, numbertrack 1 to 5 with marker and hidden answer, fingers, compare 5/4, objects 4 cubes / 4 cars, dotcards 5 and 3; warm: fingers 4, jug containers 0.8 and 0, position ball, objects teddy/ball)
- practice level checked: warm-up and Extra Practice within PK (count to 5): no change
- exit keeps 2 spoken questions (Guide D exit ticket, teacher-led, one child at a time): not changed
- audit 0 missing, check_layout 0 FAIL

## PK_1_more
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe 1 frame with 3/1/2/4, numbertrack 1 to 5 with marker and hidden next number, fingers, objects cubes / balls, dotcards 4; warm: dice 3, shapes2d circle/triangle/square, position ball, balance teddy vs bricks)
- answers rechecked while writing the cards (4, 4; 4, 2; 3, 5, tower of 3, 4; 4 dates, 3, group of 4, 5 flowers; exit 4): no errors; existing problem tools already pre-loaded
- practice level checked: warm-up count 3, triangle, in, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_3_D_shapes_in_the_environment
- r7 baseline check_layout: 2 FAIL (3/2 pages, renderer could not keep the cap) - r7 owns layout, no layout change
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes3d with each problem's solids, faces / faces2d shown; objects ball; warm: numbertrack 1 to 10 marker 7 hide 8, unitmeasure ribbons 7 and 4, balance bricks vs leaf, patternmaker AB)
- answers rechecked (cylinder, cube; tin, box; tin/drum and ball/orange; ball, hat, almost; ball+orange, drum, match, cuboid; exit): no errors
- practice level checked: warm-up next number after 7, shorter ribbon, heavier, AB pattern (PK): no change
- audit 0 missing, check_layout 2 FAIL (same as before, not worse)

## PK_Add_more
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe with first + added count, numbertrack 0 to 10 with marker at the first number, fingers 7, counters, objects apples / balls; warm: tenframe 9, unitmeasure towers 4 and 7, two ten frames 10 + 3 and numbertrack 8 to 15, numbertrack 18 to 21 hide 21)
- answers rechecked (6, 5; 7, 9; 8, 10, 4, 5; 8, 6, 9, 9; exit 7): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 9, taller tower, 13, after 20 (all taught earlier in PK4: Spring numbers beyond 10, Summer to 20 and beyond): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Bonds_to_10_2_parts
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole whole 10 with the problem's parts or a "?" part with its answer, two-color dot cards in a ten frame layout with the parts, tenframe, fingers; warm: dice 5, objects leaf / flower for first and then, shapes2d square/triangle/circle, tenframe 9 + numbertrack marker 8)
- answers rechecked (4 and 2, 10; 6 and 4, 8 and 2; 5 and 5, 7, 4, 9 and 1; 4 drawn, 2, 7-3 and 4-6, own bond; exit 2): no errors; problem tools already pre-loaded
- practice level checked: warm-up dots 5, first/then, square, 8 and 1 more (PK, within 10): no change
- exit keeps 2 spoken parts (Guide D exit, teacher-led): not changed
- audit 0 missing, check_layout 0 FAIL

## PK_Bonds_to_10_3_parts
- [practice-level] warm-up box 4: "Count 5 and 5. Find how many altogether" (a bond to 10: today's own area, never in the warm-up) -> "Circle what comes next" car, ball, car, ball (patterns, last month; answer the car); warm note and Rotate line rebuilt by w4
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole whole 10 with the 3 parts, "?" part with its answer, tenframe, numbertrack marker 7, counters 10 in rows of 5; warm: dice 4, position, balance leaf vs teddy, patternmaker AB objects)
- answers rechecked (4, 10; 4-5-1, 2-5-3; 3-3-4, 0-8-2, 2 blue, 3 dots; 10, 6-2-2, 4 blue, own; exit 6-3-1): no errors; problem tools already pre-loaded
- audit 0 missing, check_layout 0 FAIL

## PK_Build_numbers_beyond_10_10_13
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (two ten frames 10 + the extra, numbertrack 8 to 14 / 8 to 13 with marker 10, objects 9 apples; warm: patternmaker AB colors, unitmeasure towers 4 and 7, shapes3d sphere/cube/cylinder, tenframe 7 + partwhole 10 = 7 + ?)
- answers rechecked (10, 9; 13, 11; 12, staircase, 12, 11-13; 11, 12, 13/11 match, 11; exit 13): no errors; problem tools already pre-loaded
- practice level checked: warm-up AB pattern, taller, cube, 3 empty boxes (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Build_numbers_beyond_10_14_20
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (two ten frames 10 + the extra, bundles 1 ten and the ones, numbertrack 10 to 20 marker 10 / 17; warm: tenframe 9, balance leaf vs bricks, patternmaker ABB, unitmeasure ribbons 5 and 9)
- answers rechecked (12, 17; 14, 18; 16, 17, 15, 20; 15 (10 yellow + 5 blue counted on the sheet), 19, 19/14 match, 18; exit 16): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 9, heavier, ABB pattern, longer (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Combine_2_groups
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole with each problem's whole and 2 parts, two-color dot cards in a frame layout with the parts, objects 7 fish, dot cards 4 flash + dice 4; warm: fingers 5, dice doubles 2 and 2 + domino, counters 3, clock 10:00)
- answers rechecked (7, 4; 8, 5; 6, 6, 7, 8; 4, 5, 6, 8; exit 7): no errors; problem tools already pre-loaded
- practice level checked: warm-up 5 fingers, double 2 and 2, 3 stones, day (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Combine_shapes_with_4_sides
- [tools] We Do 4 (fill the big square, no gaps) had a bare {"k": "shapes2d"}; You Do ★★★ (draw lines, make 4 small squares) had a bare {"k": "grid"} -> shapes2d square, square, rectangle + grid 2 x 2; grid 6 x 6 (halfway lines on grid lines) + shapes2d square with sides
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes2d with the joined / folded shapes and sides shown, grid 2 x 2 / 6 x 6; warm: dice 5, counters 4 + number cards 3 to 5, position ball, balance leaf vs bricks)
- answers rechecked (square, rectangle; square, rectangle; rectangle, square, 4, 1 rectangle + 2 squares; square, rectangle, rectangle, 2 lines; exit tall rectangle): no errors; pictures match (2 tall rectangles -> square, horizontal fold -> wide rectangle, vertical fold -> tall rectangle)
- practice level checked: warm-up dots 5, 4 ducks, under, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_amounts
- [tools] check B (put the socks into 2 groups) had no tools -> picture counters 2 red socks + 2 yellow socks; support cards add the compare mat (a, b) with each problem's two amounts (problem tools were counters with one number only)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (picture counters with both sets in their kinds and colors: socks 6/2, balls 4 + cubes 6, cups 4 + spoons 3, apples 3/6, fish 1/4...; compare 6/2, 4/6, 3/5, 4/4, 5/2, 4/3, 3/6, 1/4, 4/2, 3/?, 5/2; warm: picture counters blue/yellow/red ball, dice 2, teddies + fish, leaves)
- answers rechecked (3, 2 groups; red, beanbags; strawberries, same, blue, add 1 spoon; 6 apples, 1 fish, mugs, 3 balls; exit 5 more / 2 fewer): no errors
- practice level checked: warm-up red ball, 2 dots, odd one out, leaves (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_capacity
- [tools] 11 problems had bare {"k": "jug"} / {"k": "objects"} tools (nothing pre-loaded); the 2 checks had no tools -> plain containers with each problem's levels (jugs [1, 0], [1, 1] + [0.5, 1], [0.3, 1], [1, 0.5, 0], [0, 1, 0.4], ...) and picture counters with the toys of the problem (teddy, small ball, car, spoon, cup; small and big cube for the bigger box)
- [other] warm-up boxes 2 and 3 were "Circle the small camel" (size) and "Circle the heavier one" (mass): the same PK area as today (comparing size, mass and capacity, Block 2) -> "Circle the one that is the same" (ball; matching) and "Circle the blue sock" (colors), both Block 1; Rotate line and warm note rebuilt by w4
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (jug containers with the levels, picture counters; warm: fingers 2, objects balls + teddy, socks blue/red/yellow, compare 4/2)
- answers rechecked (full/empty, big box; frog, car/pencil/bottle; big bottle, bucket, full/half/empty, pour; bucket, middle cup, teddy-big/ball-small, any; exit big cup): no errors
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- player/nav.js line 399 (step splitter `t.split(/(?:^|\s)\d+[.)]\s+/)`): a "How to do it" written as one string "1. Count the balloons: 3. 2. Cross out 1. 3. ..." is also split at every number that ends a sentence ("3.", "1."), so the step loses its number ("Count the balloons:", "2. Cross out"). Fixed in my defs by writing steps as lists; other PK defs still use the string form: pk_describe_position.py, pk_find_4_and_5.py, pk_represent_4_and_5.py, pk_shapes_in_the_environment.py (convert to lists, or split only on the expected next step number 1, 2, 3 in order).
- PK_3_D_shapes_in_the_environment: check_layout 2 FAIL (3/2 pages, renderer could not keep the cap): round 7 owns layout; not changed.

COUNTS reviewed=12 found=7 fixed=7 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=1, support=12, practice-level=1, tools=3

---
# b12_log.md
# qw7 b12 log

## PK_Compare_capacity_spring
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (counters with each count, unitmeasure towers 1 cube per cupful with each container's cupfuls (2, 2, 3; 1, 2, 4; 1, 4, 2; 2, 3; 2, 4, 3), jug plain containers for mug into bucket; warm: fingers 4, balance leaf vs teddy, five frame 3 + track hide 4, patternmaker AB)
- [tools] I Do 1, We Do 4, You Do 1 had no tools -> unitmeasure towers with the cupfuls / jug containers
- answers rechecked while writing the cards (4, 3; big glass, 2; 2, 3, big glass, mug-bottle-bucket; bucket, 3, bowl, tub; exit jug): no errors
- practice level checked: warm-up fingers 4, lighter, 1 more than 3, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_circles_and_triangles
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes2d with each problem's own shapes and turns, sides and vertices shown, compare for big/small, pattern blocks triangle; warm: fingers 3, patternmaker AB with mistake at 5, dot cards 2, counters 3)
- [tools] exit tool showed an equilateral "triangle" turned 90 while the picture is a right triangle -> "right triangle" rotate 90
- answers rechecked (triangle, big circle; circles/triangles, yes; yellow circle, circle, sort by shape, sort by size; circle, match, 3 triangles, own drawing; exit yes): no errors
- practice level checked: warm-up fingers 3, pattern mistake, dots 2, chicks 3 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_height
- [tools] check A tool loaded towers of 2 and 6 cubes; the picture shows towers of 1 and 3 -> 1 and 3
- [tools] every tool was a G-level bar model ("barmodel" compare with cubes) -> TOWERS now opens cube towers (unitmeasure height, 1 cube per unit) with the same numbers, PK-friendly
- [practice-level] warm-up box 4 (combine 2 groups): count 4 apples and 3 pears = 7 (combining past 5) -> 3 apples and 2 pears = 5, cards 4, 5, 6
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (cube towers with each picture's heights; warm: numbertrack marker 7 hide 8, shapes2d with sides, balance leaf vs bricks, dot cards 3 and 2)
- answers rechecked (blue tower, pink flower; giraffe, green; Ms Noor, building, green/pink, 4 cubes; tree, blue, yellow, own shorter tower; exit the girl): no errors
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_length
- [tools] every tool was a G-level bar model ("barmodel" compare) and check B / You Do had a bare "cube" -> cube-strip ribbons (unitmeasure length, units shown) with each picture's lengths; I Do 2 opens with the ends not lined up (aligned false) as in the picture
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (unitmeasure strips per problem; warm: dot cards 6, jug containers full/part/empty, apples 7 + ten frame 7, position)
- answers rechecked (blue, ends; blue, blue pencil; pink, red, same length, pink-green-blue; pink worm, purple pencil, red and green, own longer worm; exit ribbon): no errors
- practice level checked: warm-up dots 6, full cup, count 7, in (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_mass
- [tools] all 11 problem tools were a bare {"k": "scale"} (opens teddy vs ball, not the problem) -> balance pre-loaded with each problem's heavy and light sides (tool kinds stand in: apples for the bucket, leaf for feather / letter / balloon, cubes for key / book / small heavy box, car for suitcase) and a label naming the real objects; check A/B got objects (small and big teddy) and a suitcase-feather balance
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (balance per problem; warm: dice 2, picture counters to match, big/small ball, compare 4 and 2)
- answers rechecked (big teddy, suitcase heavy / feather light; bucket, bucket; letter, bottle, balloon, small box; melon, feather, key, own heavy drawing; exit book): no errors
- practice level checked: warm-up dots 2, same, big, fewer (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_mass_spring
- [tools] 11 problem tools were a bare {"k": "cube"} and 2 were plain counters (2, 3) -> balance scale pre-loaded with each problem's two sides (apple vs strawberry, bricks vs feather, button vs teddy, 5 cubes vs pencil, feather vs shell, 2 apples vs 1 apple, bucket, teddy vs brick, shell, brick vs ball; tool kinds stand in, label names the real objects); check B -> big and small ball picture counters
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (balance per problem; warm: fish 4, empty ten frame + track at 0, clock, shapes2d)
- answers rechecked (brick, big ball; apple, feather; teddy, pencil, shell, 2 apples; bucket, teddy, shell, own drawing; exit brick): no errors
- practice level checked: warm-up count 4, 0, night, triangle (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_numbers_to_10
- [tools] We Do 3 (book vote) used a G-level bar model + bare cube -> cube towers 6 and 8 (unitmeasure height); exit had only counters 8 -> compare 6 and 8, compare 5 and 5; check A got compare 5 and 2
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (compare mats, ten frames with both counts, cube towers, domino dot cards 6+3 / 2+5 / 3+4, numbertrack marker 9 / 8; warm: fingers 5, jug containers, shapes2d, towers 3/2/5)
- answers rechecked (5 apples, 9; apples 10 > 8, 9 dots; dominoes 9/10/6/9 sorted, 10, Book B 8, same 7; balls, 7, 2+5 and 3+4, 9 or 10 dots; exit cookies 8, stars same): no errors
- practice level checked: warm-up fingers 5, empty, circle, tallest (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compare_size
- [tools] 8 problem tools were a bare {"k": "objects"} and 3 a bare {"k": "unitmeasure"} (open default sets, not the problem) -> picture counters with the problem's big and small things in picture order (bears, cups, spoons, balls, apples; teddies stand in for plates' bears and the camels, label says so), towers 6 and 3, ribbons 10 and 5, towers 2/6/3; check A/B got matching / big-small balls
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (the same pre-loaded sets; warm: fingers 2, stars to match, compare 4 and 1, apples and a car)
- answers rechecked (same, big ball right; bears, big plate; small cup, big spoon right, red taller, red longer; big ball right, small camel right, bear-cup match, yellow tower; exit left apple bigger): no errors
- practice level checked: warm-up fingers 2, same, more (4 vs 1), odd one out (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Compose_shapes
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (pattern blocks with each build's own pieces and the big triangle / hexagon outline to fill: trapezoid + triangle, triangle + rhombus + triangle, 4 triangles, hexagon + 3 triangles, 2 trapezoids, 3 rhombuses, 6 triangles; shapes2d with sides for check B; warm: dice 6, five frame 4 + track hide 5, compare 7 and 9, position)
- existing problem tools (shapes2d with each build's piece names) already pre-loaded: kept
- answers rechecked (3, triangle; 2 pieces, 3 pieces; 4, bigger triangle 4 pieces, 2 trapezoids, 3 or 6; 3, 6, trapezoid + triangle, 4 small triangles; exit any build): no errors
- practice level checked: warm-up dots 6, 4 and 1 more = 5, more of 7 and 9, under (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Composition
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (part-whole model with each whole and its parts: 5 = 2 + 3, 4 = 1 + 3, 5 = 3 + 2, 4 + 1, 2 + 2 + 1, 4 + 0, 3 = 1 + 2, 4 = 2 + 2, 1 + 4, 5 = 1 + ? (4); two-color dot cards with the parts; flash dot card 3; warm: dice 5, number cards 0 to 3, shapes2d, jug full/empty)
- existing problem tools (ten frames / counters with each whole) already pre-loaded: kept
- answers rechecked (3, 5; 2 and 3, 1 and 3; 3 and 2, 4 and 1, 2-2-1, 4 and 0; 3, loops of 2, 1 red 4 yellow, 4 dates; exit any parts of 5): no errors
- practice level checked: warm-up dots 5, 0, rectangle, full (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Composition_of_1_2_and_3
- [tools] We Do 4 (3 apples, 1 to each child) had only counters 3 -> part-whole 3 = 1, 1, 1 + counters
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (part-whole with each split: 2 = 1 + 1, 3 = 2 + 1, 3 + 0, 1 + 2, 1 + 1 + 1, 0 + 3; two-color dot cards with the parts; flash dot card 2; warm: fingers 3, big/small teddy, counters 3, compare 3 and 1)
- answers rechecked (3, 2; 1 and 1, 2 and 1; 3 and 0, 1 and 2, 1 red 2 yellow, 1-1-1; any split of 3, 3, own colors, a new split; exit any split): no errors
- practice level checked: warm-up fingers 3, small, chicks 3, more of 3 and 1 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Composition_of_1_5
- [tools] check A tool was a ten frame of 5 (the picture shows 3 red and 2 yellow, asks for the red part) -> two-color dot card 3 and 2 in a five frame
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (part-whole with each hoop split: 5 = 3 + 2, 4 + 1, 4 = 2 + 2, 3 = 1 + 2, 5 + 0, 4 = 3 + 1, 4 = 1 + 3; missing part "?" for the hidden teddies (2), 5 = 2 + ? (3) and the exit 5 = 1 + ? (4); dot cards with the parts; warm: numbertrack hide 5, balls 4, shapes2d vertices, balance leaf vs bricks)
- existing problem tools (part-whole + ten frame with each split) already pre-loaded: kept
- answers rechecked (3, 4; 3 and 2, 4 and 1; 2 and 2, 1 and 2, 5 and 0, 2 hiding; 1, 3, any 2 parts of 4, 3 outside; exit 4): no errors
- practice level checked: warm-up next after 4, count 4, no corners, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- none (all fixes in the lesson defs). Note: the "objects" and "scale" tools have no kinds for several PK pictures (duck, camel, plate, feather, brick, bucket, suitcase, book in the spec); the defs use the nearest kind with a label naming the real object. A few more kinds (feather, brick, duck) in tools2.js would let the tools match the pictures exactly.

COUNTS reviewed=12 found=24 fixed=24 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=1, tools=11

---
# b13_log.md
# qw7 b13 log

## PK_Composition_of_4_and_5
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole with the whole and parts, a "?" part with its answer on the find-the-part problems, two-color dot cards in a frame layout, cube towers 2 and 2, counters 5, dot cards 4 flash; warm: numbertrack 1 to 5 hide 4 marker 3, shapes2d triangle/circle/turned triangle, position, jug full and empty)
- answers rechecked while writing the cards (5, 4; 4+1, 3+2; 0+5, 1+4, 3+1, towers of 4; 3, 2 drawn, own split of 5, 3 apples; exit 3): no errors; existing problem tools already pre-loaded
- practice level checked: warm-up next number after 3, triangles, on/in, empty cup (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Composition_of_6_7_and_8
- [tools] Check 2 (3 and 2 dots) tool was counters 5 -> dice 3 and 2 + two-color dot cards 3 and 2 (flash); You Do 3 and exit partwhole "?" part had no answer -> answer 2 added
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole with the whole and the wing parts, "?" part with its answer on the missing-part problems, two-color dot cards in a frame layout; warm: picture counters 6 stars, tenframe 7 + numbertrack marker 6 hide 7, jug containers small to big, position ball)
- answers rechecked (8, 3 and 2; 3+3, 4+2; 4+4, 5+3, 5+2, 4+3; 6, 3 drawn, 2 drawn, 8 two ways; exit 2): no errors
- practice level checked: warm-up count 6, 1 more than 6, holds the most, on (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Composition_to_10
- [tools] Check 1 and We Do 4 tool was a bare {"k": "dots"} (dot paper, no number) -> dot cards 5 (dice layout) / dice showing 4; partwhole "?" parts (We Do 4, You Do 2, exit) had no answer -> answers 3, 2, 2 added
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole with the whole and the 2 plates, "?" part with its answer, two-color dot cards in a frame / domino layout, dice 4 + fingers 7; warm: numbertrack 1 to 10 hide 9 marker 8, timer, position ball, tenframes 6 and 8 + compare 6 and 8)
- answers rechecked (5, 7; 4+3 of 4/1/3, 6+4 of 6/2/4; 4+2, 5+4, 2+6, 3 on the bottom; 3+2, 2 drawn, 7+3, 8 two parts; exit 3+5 and 2): each plate set has exactly one right pair; no errors
- practice level checked: warm-up next number after 8, finished timer, under, more (6 or 8) (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Conceptual_subitising
- [tools] Check 1 (see 5 on a dice) tool was counters 5 -> dot cards 5 (dice layout, flash) + dice 5
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (two-color dot cards with the problem's 2 parts and flash, partwhole with the whole and parts, dot cards 7 and 8 for the which-card problem; warm: counters 4, dice doubles 3 and 3 + fingers 6, tenframe + numbertrack marker 6 hide 5, shapes2d triangle/rectangle/circle with sides)
- answers rechecked (5, 5; 4+2, 3+3; 2+6, 5+3, 5+2, 4+3; 6, loops 4 and 2, 7 in 2 colors, bottom card 4+4; exit 6+1 and 7 another way): no errors
- practice level checked: warm-up count 4, double 3, 1 less than 6, rectangle (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Conceptual_subitising_to_10
- [tools] Check 1 tool was a bare {"k": "dots"} -> dot cards 4 (dice layout, flash); Check 2 and We Do 4 gained two-color dot cards with their parts (3 red and 2 blue; 5 and 3 flash)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (two-color dot cards with the problem's 2 parts and a 3-second flash, partwhole with the whole and parts, tenframe 10 for the make-10 items; warm: numbertrack 1 to 10 hide 10 marker 9, shapes2d circle/square/triangle with sides, clock, unitmeasure ribbons 9 and 5)
- answers rechecked (4, 3 red; 4+2, 4+4; 6+3, 5+2, 9+1, 5+3 on the frame; 6, 7, plates 4+4 and 5+3 (6+1 is 7), 10 in 2 groups; exit 6+2 = 8 and 10 in 2 parts): no errors
- practice level checked: warm-up next number after 9, 3 sides, night, shorter (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Conceptual_subitising_to_5
- [tools] problem tools were plain counters / dot cards with only the total -> two-color dot cards with each problem's own parts (2 and 3, 1 and 3, 3 and 2, 2 and 1, 2 and 2, 1 and 3, 1 and 4) and a flash, + partwhole where it helps; Check 2 counters -> partwhole 5 = 4 + 1 and 5 picture apples
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (as above; pancakes 3 and 2, same parts moved = dice vs scatter layout; warm: numbertrack 1 to 5 hide 5 marker 4, tenframe 0 and 2, shapes2d triangle/circle/square with sides, balance ball vs cubes)
- answers rechecked (3-dot plate, 5; 2+3, 1+3; 3+2 pancakes, same 2+3, 4+1; 3, 4, 1 red 3 blue, 2 and 2 dots; exit 1+4): no errors
- practice level checked: warm-up next number after 4, zero, square, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Continue_patterns_beyond_10_10_13
- [tools] We Do 3 (dice track game) tool was a bare {"k": "dice"} -> dice showing 2 (the roll in the answer), track 1 to 13 marker 10 kept
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (numbertrack with the start number as marker and the next number hidden, two ten frames 10 + the extra, track jumps 10 to 12, number cards 9 to 13 with the missing one face down, bundles 1 ten 3 ones; warm: shapes3d sphere/cube/cylinder, jug glasses 0.2 and full, patternmaker AB shapes, dice doubles 3 and 3 + domino 3 and 3)
- answers rechecked (10, 12; 11, 13; 13, 11/12/13, land on 12, 12 missing; 12, 13, 11, 3 counters; exit 11 and 13): no errors
- practice level checked: warm-up cube, full glass, AB pattern, double 3 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Continue_patterns_beyond_10_14_20
- [tools] We Do 3 (order 4 jumbled towers) tools were bundles 14 and 17 -> cube towers 16, 14, 17, 15 (as in the picture) + numbertrack 14 to 17
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (numbertrack with the missing number hidden, bundles 1 ten and the ones of the missing tower, cube towers of the staircase, number cards with the missing card face down, track marker on the before/after number; warm: position ball, shapes3d cylinder/cone/cube, two ten frames 10 + 3, tenframe 7 + partwhole 10 = 7 + ? (3))
- answers rechecked (15, 15; 15, 18; 15 and 17, 11 and 13, 14-15-16-17, 16; 14, 20, 19, 17 (10 yellow + 7 blue); exit 13, 19, 15): no errors
- practice level checked: warm-up on, cylinder, 13, 7 and 3 make 10 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Copy_2_D_shape_pictures
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes2d with each picture's own shapes, incl. the turned triangle for the rocket; position for above; warm: picture counters 6 stars, partwhole 5 = 4 + 1 + numbertrack marker 4 hide 5, numbertrack 18 to 22 hide 20 + number cards, balance teddy vs leaf)
- answers rechecked (circle, triangle above; dog shapes, copy; 6 triangles + circle + stem, flower copy, sail above the red shape, rocket tip turned; right house (round window), boat colors, middle rocket, circle head; exit roof + window): no errors; existing problem tools already pre-loaded (shapes2d per picture)
- practice level checked: warm-up count 6, 4 and 1 more, missing 20 in 18 to 22 (PK Summer counting beyond 20), lighter (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Copy_and_continue_patterns
- [tools] all 13 problems had a bare {"k": "cube"} (one loose cube) as the tool -> patternmaker pre-loaded with each problem's own pattern unit (AB, AB with the mistake at 5, ABB, AAB, ABC, ABBA copy, ABCD objects, AABB objects, ABB objects with 3 blanks, ABBA with 3 blanks; exit ABB, 3 repeats, 2 blanks)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (patternmaker as above, cube towers of the unit length; warm: dot cards 6 + dice 6, shapes2d square/circle/triangle with vertices, counters 8 + tenframe 8, shapes3d cone/cuboid with faces)
- answers rechecked (red, 5th cube; blue, blue; pink, copy ABBA, button, ball; blue, copy RYY, banana banana, red blue blue; exit copy + red, blue): no errors
- practice level checked: warm-up 6 dots, triangle, 8 ducks, cuboid (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Copy_and_continue_simple_patterns
- [tools] 6 problems had no tools (I Do 1, We Do 1, 3, 4, You Do 2, 4) and 7 had a bare {"k": "cube"} / {"k": "objects"} -> every problem pre-loaded: patternmaker AB with the problem's repeats and blanks (objects / colors / shapes), cube tower of the copy's length, picture counter apple for the check
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (as above; warm: fingers 2 + dot cards 2, picture counters ball/car/apple, jug cups 0.15 / 0.95 / 0.5, compare 2 and 5 + counters)
- answers rechecked (banana, red-blue; clap-jump, apple; date, RY tower copy, cat, shell-feather; red, car, RYRY, dot then ring; exit blue): no errors
- practice level checked: warm-up 2 fingers, same car, full cup, more (2 or 5) (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Create_own_maps_and_plans_from_story_situations
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (gridmap story path / road with each problem's own stops in order, the empty end place left off for the draw-the-end items, a follow-the-route of the whole path; warm: dot cards 5 + dice 5, picture counters 7 stars + tenframe 7, balance teddy vs leaf, patternmaker AB objects)
- answers rechecked (shop, egg; Grandma's house, trees-ducks-wolf-Grandma; wolf, park at the end, cave, toy route; trace, cave, mud, own end; exit park and shop): no errors; existing problem tools already pre-loaded
- practice level checked: warm-up 5 dots, 7 stars, heavier, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- none (all fixes made in the lesson defs). Note: lessons.py import currently prints "skipped defs/pk_explore_length.py: TypeError: _S() missing ... 'tools'" - not in this batch (another reviewer's file mid-edit).

COUNTS reviewed=12 found=21 fixed=21 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=0, tools=9

---
# b14_log.md
# qw7 b14 log

## PK_Create_own_maps_from_familiar_places
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (gridmap route / picture maps with the problem's places via the def's ROAD / MAPG, grid for the class map, numbertrack 1 to 2 marker 1; warm: dice 6 + number cards 5 to 7, shapes2d circle/triangle/square, balance leaf vs bricks, patternmaker AB)
- answers rechecked while writing the cards (6, square, brick, apple; model on the right, house; house at start, order; trees then park, carpet next to door, X next to palm, shop next to park; trace, trees, park next to trees, own map; exit shop, trees, school): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 6, square, heavier, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Create_own_pattern_rules
- [tools] 13 problems had bare {"k": "patternmaker"}, {"k": "objects"} or {"k": "cube"} -> patternmaker with each problem's rule (AAB / AB / ABC / ABB / AABB, repeats, blanks, colors / objects / shapes) + picture counters with the problem's cube colors and counts (cups and spoons for the cup, cup, spoon puppet)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (as above; warm: objects 6 stars, two-color dot cards 3 and 3 + dice doubles, position ball, balance apple vs ball)
- answers rechecked (6, ladybug 3 and 3, under, melon; red red blue card, stick; green blue red, stick stone stone; red red blue, not yet, red yellow, palm palm camel; plate, top line, own 2-color and 3-color rules; exit): no errors
- practice level checked: warm-up count 6, double, under, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Create_simple_patterns
- [tools] check B, I Do 1, We Do 3, You Do 1 had bare {"k": "cube"} / {"k": "objects"} -> picture-counter cubes with the problem's 2 colors + patternmaker AB colors; exit counters + patternmaker AB; the 7 problems with no tools get patternmaker AB (with `mistake` at the problem's wrong place for the 3 find-the-mistake items)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dice 2, objects 3 teddies + 1 ball, big / small ball, balance leaf vs bricks)
- answers rechecked (2, ball, big ball, brick; ball, red yellow red yellow; fruit kebab, 5th picture car; actions, star missing between flowers, cube train; own AB, 5th picture banana, beads, drawn AB; exit): no errors
- practice level checked: warm-up count 2, odd one out, big, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Create_sorting_rules
- [tools] 11 problem tool lists were bare {"k": "objects"} or one generic shape -> picture counters with the problem's colors and counts (sorting hoops), dot cards 2 / 4 for the holes rules, shapes2d with the set's shapes (circles, squares) and the odd one; apples + car for the fruit odd one out; stars + round for the exit; the 2 check items had no tools -> 3 red counters, 4 buttons to sort 2 ways
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: 3 cars blue/red/green, dice 2, teddies + ball + car to match, fingers 4)
- answers rechecked (blue car, 2, teddy, 4; all red, another way; all red, 2 holes; round, car, square (middle), own rule; ball, blue button, round (right), 4 holes; exit round button, all stars): no errors
- practice level checked: warm-up within PK (count 2, 4); boxes 2 and 4 are both counting but Block 1 week 2 has few earlier areas (the def notes odd one out / size are today's skill): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Decompose_shapes
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes2d with the problem's whole shape and its pieces, sides shown; grid 2 x 2 for the 4 small squares; warm: dice 3, numbertrack 15 to 19 hide 17, tenframe 7 + partwhole 10 = 7 + ?, clock 8:00 for night)
- answers rechecked (3, 17, 3 empty, night; triangle (middle), 2 pieces; 2 triangles, big triangle; 4-sided shape, 2 triangles, 2 rectangles, 4 squares; 2 triangles (left), 2 rectangles (middle), big triangle, corner-to-corner line; exit 2 triangles): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 3, 17 on a track, 3 empty boxes, night (PK, numbers to 20 taught earlier): no change. Note: 3 of the 4 warm-up boxes are Number (shared set "decompose" in defs/_pk_b8.py); not changed
- audit 0 missing, check_layout 0 FAIL

## PK_Deepen_understanding
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe with the problem's count, compare 3 vs 5 / 4 vs 8, partwhole for the legs (2 + 4, 0 + 2, 2 + 2), two-color dot cards 3 + 2 / 4 + 3, cube towers for the most marbles (3, 6, 4 / 3, 7, 5), numbertrack to the biggest; warm: numbertrack 6 to 11 marker 9 hide 10, shapes2d circle/square/triangle, clock 8:00 night, position ball)
- answers rechecked (10, triangle, night, under; 5 marbles plate, 4 boxes; 4, bigger boat 8; 6 legs, 5 ducks, Mona 6, 2 legs; 5, middle boat 7, 4 legs, 7 fish; exit 6): no errors; problem tools already pre-loaded
- practice level checked: warm-up next number after 9, triangle, night, under (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Describe_position
- full review: every answer rechecked against the pictures (warm 3 dots, triangle right, full cup right, birds 2; check teddy right, table + teddy; I Do under, between; We Do in, behind, duck on the box (right), in / behind / on; You Do cat on table (bottom), duck under the chair (bottom), ball on table, teddy behind the box (top right); exit under the chair); pictures match, no fractions / decimals / money, US spelling, no CCSS test types listed for this id
- [wording-sped-ell] You Do 1 to 4 "How to do it" were single "1. ... 2. ..." strings: the player split them and lost text (★★★ showed "Look at all" / "2. Which teddy ...") -> Python lists; ★★★ step 1 now "Look at all 3 pictures."
- [teacher-notes] no problem (check, I Do, We Do, exit) had an Introduce line, How to do it steps or tools; You Do had no Introduce or tools -> intro on all 13, steps on the 9 non-You Do problems, pre-loaded tools on all 13 (position tool with teddy / cup / ball, picture counters for the toys and the 2 cones)
- [repeat] warm-up box 4 "How many birds? Circle the number." was a second counting box (box 1 counts dots) and its long strand label "Numbers to 3" ran into the stem on the slide -> "Circle what comes next" car, ball, car, ball (Patterns, Autumn Block 2; answer the car); Rotate line and warm note rebuilt by w4
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dice 3, shapes2d square/circle/triangle, jug containers empty / full, patternmaker AB objects)
- practice level checked: warm-up within PK: no other change
- audit 0 missing, check_layout 0 FAIL

## PK_Describe_positions
- [tools] 12 problems had a bare {"k": "position"} (or bare objects) -> position tool with an object and the word tap-to-show, plus a picture map (gridmap, no character) of the problem's scene: shelves bananas / plums / apples, pears / apples / strawberries, bananas / strawberries / pears; school and children; trees behind slide and swing; bird above bus; slide, ball, swing
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (as above; warm: objects 6 apples, balance leaf vs teddy, dice 2 and 2 + domino dot card, shapes2d circle/square/triangle)
- answers rechecked (6, teddy, 2 and 2 left, square; teddy in front (2nd), slide + swing; in front of the school, plums under bananas; trees behind, apples above strawberries, bird above bus; dog under bench (right), strawberries, ball in front, sun above; exit in between slide and swing): no errors
- practice level checked: warm-up count 6, heavier, double 2 and 2, square (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Double_to_8_find_a_double
- [tools] check B (3 and 3 the same?) had no tools -> dice 3 and 3
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole with the 2 equal (or unequal) parts, domino dot cards with the parts, dice 4 and 4, tenframe 8 / 6, fingers 4; warm: fingers 3, tenframe 7 + numbertrack marker 7 hide 8, jug containers full / 0.4, shapes2d square/triangle/circle)
- answers rechecked (3, 8, full jug left, triangle; 6, yes; hands 2 and 2 double 4, 1 then 3 not double; dice 4 and 4 double 8, pots 3 and 2 not, dice 3 and 3 double 6; domino 2 and 2 (top), strawberries 2 and 2 yes, dice 4 and 4 (bottom), 6; exit 3 and 3 domino): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 3, 1 more than 7, full, triangle (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Double_to_8_make_a_double
- [tools] check A (double or not) had no tools -> dice 2 and 2
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole with the double's parts, domino dot cards, tenframe with the first row (3, 4) or the double (8), fingers 2; warm: dot cards 5, socks 3 red + 1 blue, jug containers full / empty, patternmaker AB)
- answers rechecked (5 ducks, 2 red socks (bottom), empty glass (right), ball; 2 and 2 double, 3 cubes (middle); 2, 8; 6, 4, 6 on the ten frame; 2 apples drawn, 3 more = 6, 8, 3 spots = 6; exit 4 more = 8): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 5, pair, empty, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Doubles_to_10_find_a_double
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (partwhole with the double's parts, domino dot cards with each picture's 2 sides (3 and 3 vs 3 and 4, 1 and 1 / 5 and 5 / 2 and 3), tenframe, fingers 10 / 8, number cards 1 to 5; warm: numbertrack 3 to 8 marker 6 hide 7, jug containers full / empty, unitmeasure ribbons pink 6 and blue 3, tenframe 10 + partwhole 6 and 4)
- answers rechecked (7, full cup left, pink ribbon (6 vs 3), 10; 4, 4; double 5 is 10, double 4 is 8; double 3 is 6, 2 and 2, 3 and 3 yes / 3 and 4 no, 4 card; ladybug 3 and 3 (left), 6, 1 and 1 + 5 and 5, the two 5 cards; exit 8, 2 and 2 card): no errors; problem tools already pre-loaded
- practice level checked: warm-up next after 6, full, longer, 6 and 4 (PK, within 10): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Doubles_to_10_make_a_double
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe with the double, partwhole with the parts (or "?" parts with answers for 8 and 6 shared equally), dice 4 / 1 for the rolled numbers, domino dot cards, fingers 10; warm: fingers 4, shapes2d triangle/circle/square, balance leaf vs bricks, tenframe 6 + numbertrack marker 6 hide 7)
- answers rechecked (4, triangle left, brick, 7; 3, 2 and 2 (left); 8, 2; 6, 4, 10, 4 and 4; 3 spots = 6, 2 dots = 4, 4 dots = 8, 3 and 3; exit 6): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 4, triangle, heavier, 1 more than 6 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- defs/_pk_b8.py SETS["decompose"]: 3 of the 4 warm-up boxes are Number (dice 3, missing 17, empty boxes 3); swap one for a pattern / position / mass box (e.g. pattern_next) so the 4 strands differ. Not changed (shared helper).

COUNTS reviewed=12 found=21 fixed=21 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=1, other=0, support=12, practice-level=0, tools=6

---
# b15_log.md
# qw7 b15 log

## PK_Even_and_odd_sharing
- [support] support cards on 12 problems + 4 warm4_guides; tools preloaded (equalgroups 2 groups with each total and remainder 6, 5, 8, 3, 4/7, 9, 8/7; warm: dice 6, jug 0.3/1, position ball, patternmaker AB)
- answers rechecked while writing the cards (3 and 3 yes; group of 6; 6 even, 5 odd, 8 even, 3 odd, 4 even / 7 odd; 2 and 2; even; odd; 9 odd; exit 8 even): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 6, full glass, ball on the table, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explain_shape_arrangements
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes2d with each arrangement's shapes; warm: fingers 4, picture counters 5 cars, dotcards domino 3 and 3, unitmeasure height towers 3/6/4)
- [tools] Check B (ball on the box): 2D shapes square/circle (unrelated) -> Position tool with the ball
- answers rechecked against the mat (blue square next to the red triangle / between triangle and yellow circle; purple circle below the blue square; orange square next to the purple circle, below the yellow circle; floor shapes; You Do orange square, red triangle, orange square, triangle above; exit below the triangle, next to the rectangle): no errors
- practice level checked: warm-up 4 fingers, 5 − 2 cars, double 3, taller tower (PK, within 6): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_capacity
- [support] support cards on 12 problems + 4 warm4_guides; tools preloaded (counters 3, 5, 3, 4, 6/2; jug containers; warm: dice 5, tenframe 0, scale ball vs cubes, shapes2d)
- [tools] 5 problems had no tools (Check A full glass, We Do "Is the jug full?", cup or bucket, You Do color the glass, draw stones): added jug (scale false, levels from the picture) / counters 2 or 3
- answers rechecked (full glass, 4 stones, 3, 5, 3, not full, bucket, 4 shells, about 2 more, big jug 6 vs 2, bowl): no errors
- practice level checked: warm-up count 5, 0 cookies, heavier, 4 sides (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_even_and_odd
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe and picture counters with each count 3, 2, 5, 4, 6, 7, 7, 6/3, 3/4, 5, 4/5; warm: dice 6, shapes2d triangle/square/circle, picture counters 9 stars + numcards 8 to 10, fingers 8)
- answers rechecked (8 cars, 3 and 3, 3 odd, 2 even, 5 odd, 4 even, 6 even, 7 odd, apple alone, group of 6, green alien 4 eyes, 5 odd, exit 4 even 5 odd): no errors
- practice level checked: warm-up count 6, square, count 9, double 4 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_grouping
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (equalgroups per problem, e.g. 4 groups of 2, 3 groups of 3 r 1, 2 groups of 3 r 1; warm: dice 4, pattern blocks house, numbertrack 20 to 24 hiding 22, dotcards domino 2 and 2 / 3 and 1)
- answers rechecked (3 and 3 yes, 8 sheep, 4 fields, 3/1/2/2 not equal, 2 groups of 4, 3 groups of 3 r 1, 2 plates, groups of 2 more, 3, 3 loops, 2/2/2, 2 groups of 3 r 1, exit 3 fields and 2 pots r 1): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 4, copy, 20, 21, ?, 23, 24 (taught earlier in PK4 Summer, to 20 and beyond), double 2 and 2: no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_height
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (Measure with units, height mode, each picture's towers: 9/4, 6/2, 3/7, Ali 6 / Mariam 3, 4/4, 3 + your tower, 9/4, 4/8, 5/2/5, 3 + my tower, 5/1; warm: dice 5, scale, picture counters 7 apples + numcards 6 to 8, dotcards domino 3 and 3 / 3 and 4)
- [tools] every problem's tool was a bar model "compare" (a G2+ model, not PK) and 3 problems also had a bare {"k": "cube"}: TOWERS now opens unitmeasure height with the problem's towers (Check A pencils in length mode; Check B the 5-cube tower)
- answers rechecked (red pencil, top cube, yellow flower, purple tower, yellow tower, Ali's tower, same height, 4+ cubes, big tree, blue bottle, red and yellow, taller drawn, green tall / yellow short): no errors
- practice level checked: warm-up count 5, heavier, count 7, double 3 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_length
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (Measure with units, length mode, each problem's own 2 or 3 objects: ruler/feather, clip/stick, stick/ribbon, clip/pencil, straw/spoon, key/spoon/straw, worm/snake, pencil/crayon, train/key, long/short worm, scarf/clip; warm: dotcards 7, socks, counters 7 + numcards 6 to 8, position)
- [tools] 11 problems had an empty "Long and short" unitmeasure (no items) and the 2 checks had none: all now pre-loaded with the pictured objects
- answers rechecked (2 ends, same ribbons, ruler, stick, ribbon, clip, straw long, key short, snake, crayon, train long / key short, worms, scarf / clip): no errors
- practice level checked: warm-up count 7, pair, count 7, next to (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_mapping
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (school grid map; matching places only for the "next to" / "above" problems; routes "1 up, 2 right, 1 up" and "1 up, 2 right, 3 down, 1 left"; warm: picture counters 7 flowers, scale, patternmaker AB, jug 0.5/1/0)
- [tools] the school grid map had no school square although the prompts use it (playground next to the school, school to the garden): added [1, 2, "school"] (where the bug starts at the door); generic {"k": "position"} / {"k": "objects"} removed or set (Check A: 3D cuboid with its flat faces; Check B: Position with the ball)
- answers rechecked against the map (table top, ball next to box, playground, next to the school, parking lot, above the road, garden next to the parking lot, routes, playground below the road, parking lot at the top, garden, line to the field, exit road below the parking lot): no errors
- practice level checked: warm-up count 7, heavier, AB pattern, full cup (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_own_pattern_rules
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (patternmaker with each problem's rule, repeats and blanks: AB, AAB, ABC, ABB; cups and spoons; warm: fingers 4, jug 0.2/0.95/0.5, equalgroups 3 groups of 2, clock 8:00)
- [tools] every problem had a bare {"k": "patternmaker"} (and bare objects / cube): now _PM(rule, repeats, blanks, items) per problem (e.g. jewels ABC 1 repeat + 6 blanks, shell shell stone AAB with a red, red, blue copy)
- answers rechecked (duck, flower flower leaf, stone shell, shell next, purple red green, red red blue, 6 more counters to 8, top line, shell stone, cup spoon line, purple red green, same same different, stone shell shell): no errors
- practice level checked: warm-up count 4, full, 3 groups of 2, night (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_sharing
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (equalgroups per problem; compare a/b for the unfair plates 4/2, 5/3, 3/1, 5/2; warm: fingers 5, shapes2d with the turned square, tenframe 10 + 3, jug 0.7/1/0)
- answers rechecked (5, plate with 4, not fair 4 and 2, 3 each, 4 and 4, 3 and 3, move 1: 4 and 4, 3 dates each, top plates, no (3 and 1), 2 each, 2 each on 3 plates, no (5 and 2)): no errors; problem tools already pre-loaded
- practice level checked: warm-up 5 fingers, 2 squares, 13 on a ten frame (PK4 numbers beyond 10, last month), empty cup: no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_simple_patterns
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (spots / stars as picture counters, stripes and check as an AB color pattern, clap-jump AB; warm: dice 2, socks, red buttons, jug 1/0.3)
- [tools] all 11 teaching problems had a bare {"k": "patternmaker"} and the 2 checks had none: each now opens with its own pattern (stripes AB 4 repeats, check, spots, stars, clap jump AB 3 + 1 blank, stripes 2 + 2 blanks); checks: star + circle, clap jump
- answers rechecked (star, clap jump, spotty, stripy, check, star, clap jump, any pattern, spotty shirt middle, matches, check middle, red stripes, exit any): no errors
- practice level checked: warm-up count 2, same sock, red buttons, holds more (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Explore_sorting_techniques
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (the pictured buttons as picture counters by color and size; animals can fly / cannot fly table 3 and 3; warm: apples red/green/yellow, fingers 2, match, stones)
- [tools] 9 problems had a bare {"k": "objects"} (and I Do 1 a generic counters 7): each now loads the buttons in that picture (e.g. I Do 1: 3 red, green, purple, yellow, blue); the 2 checks had none: buttons / circle and square
- answers rechecked (2 red, same color different shape, by color, by size, by holes, by shape, can fly, hat, 3 big, 3 round, 3 with 2 holes, red / not red, exit any way): no errors
- practice level checked: warm-up color, 2 fingers, match, sort stones (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Find_0_to_5
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (dotcards / tenframe / fingers / numcards with each amount 0 to 5; warm: clock 8:00, dotcards 4, shapes2d, scale feather vs teddy)
- [tools] You Do 3 and exit had a bare number track 0 to 5: now fingers 2 + dot card 0 (+ numcards 0 to 2) and dot cards 4, 0 + fingers 2 (the cards shown)
- answers rechecked (empty card, 3, 5, 4, blank and fist 0, 2 then 0, 3 partners, 2, empty plate, 2 / 0, 0 fish, exit 4 0 2): no errors
- practice level checked: warm-up night, count 4, square, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- none (all edits def-only; each def appends a local _sup26 helper because several PK helpers (_pk_b8 attach, _pk_w4) build notes without support cards)

COUNTS reviewed=13 found=22 fixed=22 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=13, practice-level=0, tools=9

---
# b16_log.md
# qw7 b16 log

## PK_Find_1_2_and_3
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (problem tools were already pre-loaded: counters / tenframe / dotcards / fingers / numcards with each problem's count; cards add picture counters with the problem's objects; warm: yellow star among 3 colored stars, big / small teddy, compare 3 vs 1, patternmaker AB colors)
- answers rechecked (yellow star, big dog, 3 strawberries more, red bead; 3 balls, 2 fingers; 3 pencils, cards 2; cards 3, cards 1, match 3/1/2; You Do 3 apples + 3 ducks, 3 fish, 2 fingers, match 1/3/2; exit 2 stars + 2 fingers): no errors; steps already lists
- practice level checked: warm-up color, size, more of 3 vs 1, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Find_2_D_shapes_within_3_D_shapes
- [tools] exit: tools listed cube, cylinder, cone but the picture shows cube, cuboid, cone -> shapes3d cube, cuboid, cone
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes3d with the problem's solids and faces2d, shapes2d with the problem's flat shapes; warm: dice 5, jug containers full / empty, 10 apples + tenframe 10, domino 4 and 4)
- answers rechecked (5, empty cup, 10 apples, 4 and 4; cube, square; square / circle faces; rectangle, circle, cube for the square print, cylinder or cone; You Do cylinder, square, cube-square / cylinder-circle / cuboid-rectangle, circle; exit square face + cone): no errors
- practice level checked: warm-up count 5 and 10, empty, double 4 and 4 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Find_2_D_shapes_within_3_D_shapes_summer
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes3d with the problem's solids and faces2d, shapes2d with the answer choices; warm: tenframe 9, 7 counters take 3, socks red / blue / green pairs + orange, ribbons 8 and 4)
- answers rechecked (9, 4 apples left, orange sock, purple ribbon; cube (middle), square; cube, cuboid; cylinder, square, circle, tin-circle / box-rectangle; You Do square, circle, pyramid, rectangle; exit circle): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 9, 7 take away 3, pairs, shorter (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Find_4_and_5
- full review: sheet, Extra Practice and all 17 slides looked at; every answer rechecked against the pictures (warm 3 dots, big ball right, circle right, 2 cars; check stones 1 to 5, 3 apples; I Do 4 chicks, 5 strawberries = 5 dots; We Do dice to 5 / pot (4 pencils) to 4, cars + frogs 4 / birds + bees 5, 5 pencils, red L = 4 cubes; You Do 5 ducks, color 4 of 5 balls, bottom box 5 stars, 4 dots; exit 5 cookies); no CCSS test types listed for this id; no fractions / decimals / money
- [fraction-slash] guide "There are 4 / 5 ___", "Where can you see 4 / 5?" and the stems line were rendered as the stacked fraction 4/5 on the title and Learn slides -> "4 or 5"
- [wording-sped-ell] You Do 1 to 4 "How to do it" were single "1. ... 2. ..." strings (the player split "Say 1, 2, 3, 4, 5. 3." and lost text) -> Python lists
- [teacher-notes] no problem had an Introduce line or tools; check, I Do, We Do and exit had no How to do it steps -> intro + pre-loaded tools on all 13, steps on the 9 non-You Do problems
- [tools] tools pre-loaded per problem (numbertrack 1 to 5, 3 apples + tenframe 3, counters / fingers 4, scatter dot card 5 + dice 5, dice 5 + numcards 4 to 5, sorting picture counters 4 and 5, tenframe 5, cube towers 4 and 5, counters 5, counters 4, dot cards 4 / 5, dice 4, tenframe 5)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dice 3, big / small ball, shapes2d triangle/square/circle, 2 cars + apple)
- practice level checked: warm-up count 3, big, circle, match (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Find_6_7_and_8
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe / fingers / dice / number cards 6 to 8 with each problem's count; warm: dice 4, two-color dot card 3 + 2 flash, clock 8:00 for night, position teddy)
- answers rechecked (4, 5, night, cat under; 5 ducks, card 5; 8, 6 = 6, 7 fingers, 8 pencils, 7 / 6 / 8, 6 buttons; You Do 6, bottom frame 8, 7 of 10 circles, dice-6 / fingers-7 / fish-8; exit 6 dots): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 4, subitize 5, night, under (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Find_9_and_10
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe / counters / rekenrek 9 / fingers / domino dot cards with each card's count, number cards 6 to 8, 9 to 10, 8 to 10; warm: dice 6, clock 12:00 for day, containers full / empty, towers 4, 5, 2)
- answers rechecked (6, day, empty bottle, red tower; 8 stars, 7; 9, full frame 10; 9 cards (not the 8 hands), 10 cards (not the 9 frame), 10 ducks, 9 beads; You Do middle frame 9, 10 cookies, hands + full frame (stars 9, domino 8), 9 of 10 circles; exit 9 strawberries + full frame): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 6, day, empty, shortest (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Find_a_balance
- [tools] all 11 problem tool lists were a bare {"k": "cube"} (one loose cube) -> balance scale pre-loaded with the problem's sides (teddy vs feather; apple vs 3 cubes; apple vs 1 cube tipped + apple vs 3 level; teddy vs 4 cubes; feather vs cubes; the player's masses make apple = 3 cubes and teddy = 4 cubes, as in the pictures) or a cube tower of the answer (strawberry 1, ball 5, pear 2, plum 3, towers 3 and 5), plus number track / number cards matching the choices
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dice 5, empty ten frame + 0 fingers, shapes2d rectangle/triangle/square, patternmaker AB objects)
- answers rechecked (5, empty plate, square, apple; teddy, 5; 3, second scale, 1, 5, shell; You Do 2, bottom scale, 4, ball; exit 3): no errors
- practice level checked: warm-up count 5, zero, square, AB (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Give_instructions_to_build
- [tools] all 13 problem tool lists were bare {"k": "position"}, {"k": "objects"} / {"k": "cube"} -> position tool with the problem's place word as its label and the word hidden (tap to show), picture-counter cubes in the tower's colors (blue, red, yellow; red, blue, yellow for the wrong tower)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: 6 apples + tenframe 6, ribbons 8 and 5 for the pencils, domino 3 and 3, equal groups 2 x 3 for the fair plates)
- answers rechecked (6, blue pencil, 3 and 3, fair 3 and 3; cat under (right), blue-red-yellow tower (right); next to, under; inside, on top of, cow next to vs under, tower blue-red-yellow; You Do top picture, hen drawn on the hay, dog in front (bottom), the hen; exit): no errors
- practice level checked: warm-up count 6, longer, double 3 and 3, fair (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Grouping
- [tools] check B and We Do 2 had a bare {"k": "cube"} (one loose cube) -> cube towers 3 and 3 / 2 and 4; towers 3, 3, 3, 3
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (equal groups with each problem's groups / each / total / left over; warm: dice 4, shapes2d circle/triangle/square, ribbons 9 and 5, balance leaf vs cubes)
- answers rechecked (4, triangle, pink ribbon, brick; 6, 3 and 3; 2 groups of 3, 3 groups of 3; 4 groups of 2, 4 towers of 3, 2 pots + 1 left, 2 teams of 4; You Do 2 on each of 3, 3 groups of 2, 2 groups of 3 + 1 left, 3 teams of 4; exit 3 biscuits, 1 empty): no errors
- practice level checked: warm-up count 4, triangle, longer, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_How_many_did_I_add
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (two-color ten-frame dot card first + added, number track 0 to 10 with the jump from first to now; warm: tenframe 6, balance leaf vs cubes, tenframe 10 + 6 / cube towers 10 and 6, number track 27 to 30 + hundred square row 21 to 30)
- answers rechecked (6, brick, 16, 30; 9, 7; 3, 2; 3, 1, 3, 2; You Do 2 (middle), 2 (left), 2 yellow, 3 ducks; exit 3): no errors; problem tools already pre-loaded
- practice level checked: warm-up count 6, heavier, 16 (10 and 6), after 29: counting beyond 10 is taught earlier in PK (Summer Block 1), no operations: no change
- audit 0 missing, check_layout 0 FAIL

## PK_How_many_did_I_take_away
- [tools] We Do 1 had a bare {"k": "cube"} (one loose cube) -> a tower of 6 cubes
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (ten frame of the first amount, counters for the ones taken away, number track 0 to 10 from now; warm: tenframe 9, ribbons 5 and 9, shapes3d cylinder/cone/cube, number track 18 to 21 + hundred square rows 11 to 30)
- answers rechecked (9, red ribbon, cylinder, 21; 4, 10; 5, 5; 2, 2, 3 got on, 3 swam away; You Do 2 (left), 2 (middle), X on 2, 6 (middle); exit 3): no errors
- practice level checked: warm-up count 9, longer, cylinder, after 20 (PK, no operations): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Identify_a_set
- [tools] 10 problem tool lists were a bare {"k": "objects"} (and We Do 3 counters with no colors); the 2 check items had no tools -> picture counters pre-loaded with each problem's things (apple + cup for the lunch set, ball + star (pencil) for the wrong box, the missing apple, a car in box 1) and colored cubes for the button sets (red, blue, yellow vs red, red, yellow / red, yellow, yellow); check A / B get lunch things / apple, drink, mug
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: green / red / blue balls for the balloons, dice 2, 2 cars + ball, 2 fish + teddy)
- answers rechecked (red balloon middle, 2, car, fish card; sandwich, drink (middle); lunch set, same sets; not a set, apple missing, red-blue-yellow, last set (no blue); You Do second box, apple drawn, pencil, right set; exit not a set, the pencil): no errors
- practice level checked: warm-up color, count 2, 2 matching boxes (PK). Note: boxes 3 and 4 are both Matching, but this is Autumn Block 1 Step 3 and matching / colors / small counting are the only earlier areas: not changed
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- The player / renderer turns a guide phrase like "4 / 5" (meaning "4 or 5") into a stacked fraction on the title and Learn slides (seen in PK_Find_4_and_5; fixed in the def by writing "4 or 5"). A PK lesson never has fractions, so the auto-stacking could skip PK4 guides (render_site.py / player fraction stacking). Low priority.
- Not mine, seen while importing: defs/pk_explore_length.py was being skipped (TypeError: _S() missing 1 required positional argument: 'tools') at one moment; it is another reviewer's file in progress.

COUNTS reviewed=12 found=10 fixed=10 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=0, fraction-slash=1, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=0, tools=7

---
# b17_log.md
# qw7 b17 log

## PK_Identify_and_name_circles_and_triangles
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (problem tools already pre-loaded: shapes2d with the problem's shapes, counters 3; cards add objects 2 stars + 1 ball, dot card 3, a turned triangle for the point-down face / upside-down triangle; warm: numcards 1 to 3 with 3 hidden, jugs 0.2 / 0.95 / 0.5, counters 2 + numcards 1 to 3, balance teddy vs leaf)
- answers rechecked (3, middle bottle, 2 ducks, dog; 2 stars, 3 dots; circle, triangle; mouse ears / face, sun middle / rays, feely bag; You Do triangles 1st and 3rd, trace, circles 1st / 3rd / 5th, draw a triangle; exit middle shape): no errors; steps already lists
- practice level checked: warm-up next number after 2, full, count 2, heavier (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Identify_and_name_shapes_with_4_sides
- [tools] check 2, We Do 1 / 2, You Do 1 / 2 / 3, exit: tools were a bare {"k": "shapes2d"} -> shapes2d loaded with each problem's own shapes (incl. the tall rectangle rotate 90 and the turned square rotate 45), show sides
- [tools] We Do 3 (turned square): shapes2d square only -> square + square turned 45; You Do 4: bare grid -> grid 10 x 7 + shapes2d square / rectangle
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dot card 4, 3 apples, small / big teddy, position ball hidden word)
- answers rechecked (4 dots, 3 apples, big teddy right, ball under = 2nd picture; 4 cubes, straight line; square 4, rectangle 4; We Do 3 four-sided shapes, hoops, turned square still a square, 4 sticks; You Do square middle, rectangle + square, tall rectangle right, draw; exit square + rectangle): no errors; steps already lists
- practice level checked: warm-up count 4 and 3, big, under (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Identify_more_complex_patterns
- [tools] every check / I Do / We Do / You Do / exit problem had a bare {"k": "cube"} (one place value cube) or generic counters 6 -> patternmaker loaded with the problem's own pattern (AB, AAB, ABB, ABC, AABB, ABBA, ABCD; repeats and blanks as shown; You Do 4 mistake at place 8); lesson tool list adds patternmaker
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dot card 6 + numcards 5 to 7, shapes3d sphere / cube, 9 apples + numcards 8 to 10 / tenframe 9, position ball hidden word)
- answers rechecked (6, cube, 9, ball under; red, apple banana; clap clap stamp, clap stamp stamp; head jump stamp, clap clap jump jump, stamp clap clap stamp, fish star flower duck; You Do duck duck fish, car, pear, flower in place 8; exit): no errors; steps already lists
- practice level checked: warm-up count 6 and 9, stacking, under (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Identify_units_of_repeating_patterns
- [tools] all 13 problems had generic tools (bare cube / objects / patternmaker, counters 6) -> patternmaker loaded with each problem's pattern (AB, ABC, AAB, ABB; repeats / blanks as shown) and picture counters with big and small balls (n per problem) for the size patterns
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dot card 5 + fingers 5, unitmeasure pencils 9 and 5, counters 6 in rows of 3, shapes2d circle / triangle / square)
- answers rechecked (5, top pencil, 3 and 3 plates, square; blue, small shell; pink yellow blue, big small; apple banana pear, clap clap jump, 3 repeats, drum bell bell; You Do stone shell card, yellow yellow green, green red blue x2, big small; exit red blue blue): no errors; steps already lists
- practice level checked: warm-up count 5, longer, fair share 6, 4 sides (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Introduce_zero
- [tools] I Do 1: counters color "orange" (counters take red / yellow only) -> picture counters 3 fish + tenframe 0; We Do 2: counters color "brown" -> counters 3 red + tenframe 0
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (fish / apples with each picture's count, tenframe 0 to 5, numbertrack 0 to 5 from 3, dot card 3, fingers 0, numcards 0 to 5; warm: fingers 5, shapes2d circle / rectangle / triangle, tenframe 5, patternmaker AB)
- answers rechecked (5 fingers, rectangle middle, 5 cubes, star; 5 strawberries, empty plate; zero fish, zero apples; 3 2 1 0, empty plate, sort; You Do right bowl, left tree, 0 middle, five frame + fist; exit empty plate): no errors; steps already lists
- practice level checked: warm-up count 5, rectangle, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Make_arrangements_of_10
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (problem tools were already pre-loaded: tenframe 10, partwhole 10 with each problem's parts 5+5 / 7+3 / 6+4 / 9+1, counters 10; cards add tenframe 9 vs 10, counters 8 in rows of 4 for the not-10 group; warm: dot card 6, shapes2d circle / square / triangle, unitmeasure towers 2 and 5, tenframe 7 -> 8 + numbertrack 0 to 10 from 7)
- answers rechecked (6, triangle right, blue tower (5), 8; 10 stars, full frame; 5 and 5, still 10; 7+3, 6+4, 9+1, 10 and 10; You Do 10, 10, 2 groups (not the 8), draw 10; exit 6 and 4 = 10): no errors; steps already lists
- practice level checked: warm-up count 6, triangle, taller, 7 and 1 more (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Make_pairs_odd_and_even
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (problem tools already pre-loaded with each count; cards add counters in rows of 2 (pairs side by side) with each problem's number, picture-counter socks by color for the sock problems (2 red + 1 blue; 2 red, 2 blue, 2 green; 2 red, 2 blue, 1 green), 8 apples; warm: fingers 6, tenframe 7 + numcards 6 to 8, 2 plain containers big / small, small / big teddy)
- answers rechecked (6, 7, mug, right teddy; 6 children, red socks 1st and last; 6 even, 7 odd, 8 even, 5 odd, 6 even; You Do 3 loops, green sock, 7 odd, 8 even; exit 6 even / 7 odd): no errors; steps already lists
- practice level checked: warm-up count 6 and 7, holds less, big (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Manipulate_shapes
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (problem tools already pre-loaded: shapes2d with each problem's shapes and turns; cards add pattern blocks square + triangle for the house, tangram parallelogram for the flip, tangram square outline; warm: dot card 5 + fingers 5, counters 6 in rows of 3, tenframe 10 + 2 (2 frames), patternmaker AB)
- answers rechecked (5, 4 cookies left, 12, blue circle; triangle right, 2 triangles; house slide / turn, boat flip; triangle turned into the square, triangle fits, triangle slot, own picture; You Do triangle, square slot, square + triangle, blue-green piece flipped; exit triangle): no errors; steps already lists
- practice level checked: warm-up count 5, 6 take away 2, count 12 (full frame + 2; numbers beyond 10 is an earlier PK4 step, Build numbers beyond 10), AB pattern: no change
- audit 0 missing, check_layout 0 FAIL

## PK_Match_objects
- [tools] all 11 I Do / We Do / You Do / exit problems had a bare {"k": "objects"} -> picture counters pre-loaded with the problem's set: exact where the kinds exist (3 red cars + 1 blue car; 2 red apples + green apple + ball; 3 yellow stars + 1 blue star; ball / teddy / apple pairs), else a matching set of stand-in kinds labelled "find the match" (cow, frog, button, pencil, duck are not picture-counter kinds); lesson tool list adds objects
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: blue / red / yellow balls, shapes2d triangle / square / circle, dot card 2 + fingers 2, small / big teddy)
- answers rechecked (red ball middle, circle right, 2 dots, big teddy right; cow, same; cow, frog; button 1st, pencil 3rd, feely bag, blue car 3rd; You Do duck middle, ball-cat-apple lines, red apple middle, blue star last; exit pencil middle): no errors; steps already lists
- practice level checked: warm-up color, shape, count 2, big (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Match_pictures_and_objects
- [tools] the 10 I Do / We Do / You Do / exit problems with a bare {"k": "objects"} -> picture counters pre-loaded with the problem's set (exact kinds where they exist: apple / car / fish pairs, car / ball / ball set; stand-in kinds labelled "find the match" for pear, sheep, button, pencil, mug, duck, cat); We Do 3 Snap: timer + 2 leaf picture counters; lesson tool list adds objects
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: red / blue / yellow set, fingers 2, big / small ball, ball match set)
- answers rechecked (yellow duck right, 2 fingers, small ball right, ball middle; spoon middle, pear; pear card 2nd, sheep card 3rd; button card last, teddy shadow middle, leaf snap, pencil box middle; You Do mug card middle, shadow lines, object-card lines, ball cards 2nd and 4th; exit ball card last): no errors; steps already lists
- practice level checked: warm-up color, count 2, small, matching (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_My_day_and_night
- [tools] 11 problems had a bare {"k": "clock"} (no time) -> clock pre-loaded with the routine's time and a label (wake up 6:00, breakfast 6:30, school 7:00, bedtime 8:00; first / then: 6:00 to 7:00); We Do 2 (first, then): timer + clock 6:00 to 7:00; We Do 3 (3 sleeps): counters 3 + numbertrack 3 back to 0
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dot card 4 + fingers 4, shapes2d circle / triangle / square, position scene, jugs full / empty)
- answers rechecked (4, square right, cat in box = 2nd picture, full bottle left; night sky right, awake child right; wake up, sleep; sort day / night, first / then, 3 sleeps; You Do pajamas right, breakfast right, bed-night / school-day, draw; exit pajamas + bed): no errors; steps already lists
- practice level checked: warm-up count 4, square, in, full (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Order_and_sequence_time
- [tools] You Do 3 (order the towers): bare {"k": "cube"} -> cube towers [5, 1, 3] + unitmeasure height towers 5 / 1 / 3 (+ the number track 1 to 3 kept)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (problem tools already pre-loaded: number track 1 to 2 / 1 to 3 / 1 to 7 with the day marked (Sunday = 1), timer; warm: dot card 4 + fingers 4, shapes2d square / triangle / circle, unitmeasure towers 2 and 4, counters 6 + numcards 5 to 7 / tenframe 6)
- answers rechecked (4, triangle middle, orange tower, 6 ducks; seed, finished timer left; sandwich order, Thursday (Sunday-first week strip); Saturday, seed-sprout-flower, egg-crack-chick, Tuesday; You Do bread right, flower, 3 1 2, chick; exit sandwich order + Wednesday): no errors; steps already lists
- practice level checked: warm-up count 4 and 6, triangle, taller (PK): no change
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- player/tools2.js objects (Picture counters): many PK picture kinds are missing (cow, frog, sheep, duck, cat, pear, button, pencil, shell, acorn, mug); match lessons use labelled stand-in kinds. Proposed: add those kinds to ICON / the objects palette.
- player/tools2.js position: only "on / under / next to / in front of / behind / above / far from the table"; no "in" (a box). PK_My_day_and_night warm box "cat in the box" uses the scene with a label. Proposed: add an "in" place (a box) to the scene.
- player/tools2.js patternmaker: items are shapes / colors / objects only, so action and sound patterns (clap, stamp, jump) load as colored cubes. Proposed (optional): an "actions" item set.

COUNTS reviewed=12 found=21 fixed=21 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=12, practice-level=0, tools=9

---
# b18_log.md
# qw7 b18 log

## PK_Patterns_and_relationships
- [tools] ido 1: tools had a bare {"k": "cube"} with no values -> picture counters cube n=4 (the 4 small rods)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (unitmeasure with each problem's rods as lengths in cubes and colors, numbertrack for the stairs; warm: dotcards 6, balance leaf / cube, position, tenframe 9 + numcards 8 to 10)
- answers rechecked (longer yellow; 2 purple; 4 small = purple; double; 6; not fair, yellow; 3 red; light green 3; You Do 3, row of 4, purple, 3 red; exit 4 red): no errors; steps already lists
- practice level checked: warm-up count 6 dots, lighter, next to, count 9 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Patterns_in_the_environment
- [tools] all 13 problems: tools listed a bare {"k": "patternmaker"} (generic) -> patternmaker pre-loaded with each problem's unit (AB / ABB / ABC), items colors or shapes, repeats and blanks; wedo 3 counters n 6 -> 10 (10 beads on the plate); You Do 4 counters red n 6 -> yellow n 9 (9 beads)
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (patternmaker per problem, counters for the plates; warm: tenframe 7, shapes3d cube + sphere, balance, dice 3 and 3 / domino 3 + 3)
- answers rechecked (blue; yellow, green, green copy; red, white; hearts and stars; blue, yellow; red, black, white; red, yellow; star, heart; You Do top strip, yellow stripe, green red green, blue blue yellow; exit star, moon): no errors; steps already lists
- practice level checked: warm-up count 7, rolls, lighter, double 3 + 3 (PK): no change
- audit 0 missing, check_layout 0 FAIL (6 WARN)

## PK_Play_with_and_build_doubles
- r7-additions-only: check_layout before the edit 2 FAIL (3 pages, cap 2; renderer could not keep the cap); no layout changes made
- [tools] 6 problems listed a bare {"k": "cube"} -> picture counters cube with the problem's count (check 6, I Do 4, We Do 8, You Do 6 and 10, exit 8); We Do 3 bare {"k": "dice"} -> dice 2 dice 1 and 1 (doubles); You Do 2 bare {"k": "dice"} -> domino dot card 4 and 4
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (tenframe / cubes / domino dot cards / fingers with each double; warm: dotcards 5, shapes2d, unitmeasure pencils 5 and 8, equalgroups 3 groups of 2)
- answers rechecked (3 and 3 towers, 4; double 5 is 10, 2; 6, 4, 2; You Do 2 spots, 4 and 4 domino, 6, 5; exit 8): no errors; steps already lists
- practice level checked: warm-up count 5, square, shorter, groups of 2 (PK): no change
- audit 0 missing, check_layout 2 FAIL (same as before the edit: page cap, owned by round 7)

## PK_Recognise_and_name_3_D_shapes
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes3d with each problem's solids, faces / faces2d where the problem is about faces, shapes2d for the circle check; warm: numbertrack 7 to 10 with 10 hidden + fingers 9, jug containers full / empty, patternmaker AB objects, domino 3 and 3)
- answers rechecked (ball rolls; circle; cube, cuboid, sphere, cylinder, cone, pyramid; You Do cylinder, cube, sphere + cylinder, can-cylinder / ball-sphere / box-cuboid; exit sphere rolls): no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up next number after 9, empty, AB pattern, double 3 + 3 (PK): no change
- audit 0 missing, check_layout 0 FAIL (4 WARN)

## PK_Replicate_and_build_scenes_and_constructions
- [tools] all 13 problems: tools were generic ({"k": "position"} with no setup, bare {"k": "cube"} and {"k": "objects"}) -> position with the problem's object (ball / car / teddy), picture-counter cubes in each tower's colors (red, blue, yellow; green, red, blue), toy set for the scenes, pattern blocks 2 squares + triangle for the block house
- [other] I Do 1 How to do it: one step held "1. Put the cat behind the tree. 2. Put the car in front of the house." (numbers inside a step) -> 2 separate steps
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (gridmap picture "scene map" with the scene's things in place, position, cube towers in the problem's colors, pattern blocks; warm: dotcards 5, unitmeasure towers 2 and 5, equalgroups 2 plates of 2, patternmaker AB objects)
- answers rechecked (cat behind = second picture; towers 1 and 3; scene places; car moved; ball under the bench; red, blue, yellow; house; You Do right copy, green / red / blue, ball under the table, the cat; exit cat behind the tree): no errors
- practice level checked: warm-up count 5, taller, share 4 equally, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL (7 WARN)

## PK_Represent_0_to_5
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (five frame = tenframe frames 1 with the problem's count, fingers, number cards 0 to 5, picture counters with the problem's objects; warm: numbertrack 1 to 5 with 5 hidden, shapes2d rectangle / square / triangle, balance, dotcards 5 flash)
- answers rechecked (3 ducks; 0; 4 three ways; 0 empty; 2 cubes; 3 shells; 5, 2, 0; You Do 3 counters, 2-2 and 5-5, empty frame, 4 things; exit 3): no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up next after 4, square, heavier, see 5 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Represent_1_2_and_3
- [tools] You Do 4 (draw 2 spoons) had no tools -> picture counters spoon n=2 + fingers 2
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (picture counters with each problem's objects and count, five frame with the count, fingers, number cards 1 to 3; warm: picture counters yellow / red / blue fish, compare 2 and 5, balance, patternmaker AB shapes)
- answers rechecked (3 dots, 2 bananas; 3 bears, 3 cups; 3 bowls, 3 spoons, 3 candles, 2 claps; You Do 2 apples, 1 candle, 3 of 5 cups, 2 spoons; exit 3): no errors; steps already lists
- practice level checked: warm-up color, more (2 vs 5), lighter, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL (4 WARN)

## PK_Represent_4_and_5
- full review: sheet, Extra Practice and all 17 slides looked at; every answer recounted against its picture (5 shells; 4; 4 shells, still 4 as 2 and 2; 1 and 3 dates; 5 on 1 or 2 hands; 4 counters 1 gap; cake with 4 candles on the right; You Do 5 candles, 4 boxes + 1 gap, 4 camels, 4 dots new way; exit full frame 5): no math or picture errors; no PK test types listed in gaps_by_lesson.md
- [teacher-notes] all 13 problem notes had no Introduce, no Tools, and no How to do it on check / I Do / We Do / exit -> added intro, 2 to 4 list steps and pre-loaded tools (five frame, fingers, number cards, dot cards in the problem's parts) to every note; Learn note got an intro
- [other] You Do How to do it written as one "1. ... 2. ..." string (the player split them into "Say", "3. Find ..."; seen on the slide) -> lists on all 4 You Do notes
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (warm: dotcards 3, big / small apple, shapes2d circle / triangle / square, position ball)
- practice level checked: warm-up count 3, small, triangle, in (PK): no change
- audit 0 missing, check_layout 0 FAIL (3 WARN)

## PK_Represent_6_7_and_8
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (ten frame with the problem's number, top row first, fingers, number cards 6 to 8, picture counters 7 cars, 5 as a flash frame; warm: dotcards 5, jug containers, balance, shapes2d triangle / square / circle)
- answers rechecked (7 cars; 5 full row; 6, 8, 7, 7, 8, 6 on the ten frame; You Do 6, color 7, plate 8-frame 8 / plate 6-frame 6, draw 2 to make 8; exit 7 with 5 on top): no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up count 5, holds more, heavier, circle (PK): no change
- audit 0 missing, check_layout 0 FAIL (4 WARN)

## PK_Represent_9_and_10
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (ten frame / rekenrek / fingers with 9 or 10, number cards with 9 hidden for the missing card, picture counters 10 stars; warm: dotcards 5, balance, number cards 1 and 2 for first / then, tenframe 7 + numbertrack marker 6)
- answers rechecked (10 stars, 8 fingers; 9 as 5 and 4, full frame 10; beads 9 and 10, 9 cubes, missing 9; You Do 9 counters, frame-10 / fingers-9, bottom string 9, 10 things; exit 10 then 9): no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up count 5, heavier, first, 6 and 1 more (PK): no change
- audit 0 missing, check_layout 0 FAIL (4 WARN)

## PK_Represent_maps_with_models
- [tools] check A (cat next to the box): tools were 1 red counter (not this problem) -> position tool
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (gridmap picture maps with no character, holding the problem's things in place; map vs model pairs for the compare problems; warm: dotcards 6, jug containers, apples + number cards 4 to 6, patternmaker AB objects)
- answers rechecked (cat next to the box at the bottom; pond; farm things; cow next to the tree; ducks in the pond; sheep next to the pond; cow and sheep swapped; park; You Do tree both, ducks in the pond, bottom model, tree next to the house; exit house): no errors; steps already lists
- practice level checked: warm-up count 6, full, count 5, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL (3 WARN)

## PK_Rotate_shapes
- [tools] You Do 1: tools showed hexagon + triangle but the choices are square, circle, triangle -> shapes2d square, circle, triangle; exit: tools showed a turned triangle that is not on the page -> rectangle (lying and standing), circle, triangle as drawn
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes2d with the problem's shapes and turns, pattern blocks with the pieces / outline, turns tool with the half or quarter turn needed; warm: fingers 3, five frame 5 take 1, numbertrack 11 to 15 with 13 hidden + ten frame 10 and 3, balance)
- answers rechecked (square; hexagon; triangle turned point down; square on its corner; roof point up; sail; triangle turned; trapezoid long side up; You Do triangle, 3 triangles, tall rectangle, triangle point up; exit standing rectangle): no errors; steps already lists
- practice level checked: warm-up count 3, 5 take 1, missing 13 on an 11 to 15 track (counting beyond 10 is PK content: Reception Summer Block 1, before this Summer Block 3 lesson), heavier: no change
- audit 0 missing, check_layout 0 FAIL (8 WARN)

## Needs shared fix
none

COUNTS reviewed=12 found=10 fixed=10 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=1, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=2, support=12, practice-level=0, tools=7

---
# b19_log.md
# qw7 b19 log

## PK_Select_shapes_for_a_purpose
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (shapes2d with each problem's shapes, turned square, sides / vertices shown; patternblocks trapezoid + triangle for the boat; picture counters for the colored circles; warm: dice 4 + dotcards 4, toy cars 3 + 2 and tenframe 3 / 2, unitmeasure blue 4 / red 7 ribbons, patternmaker AB colors)
- answers rechecked (4, 5 cars, red ribbon, blue circle; triangle, big circle; WODB squares / circles any answer with a reason; circle wheel, triangle roof, trapezoid + triangle boat; You Do blue circle, small triangle, tall rectangle door, triangle tent; exit yes, turned square): no errors; steps already lists
- practice level checked: warm-up count 4, 3 and 2 more, longer, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Shapes_in_the_environment
- [layout-pages] sheet was 3 pages (cap 2): You Do 1 picture was marked write-in (_w) so the ★ boxes took a full page -> plain picture, smaller You Do pictures (circles grid, trace, match), ★★★ "not a triangle" extra=True; now 2 pages + 1 Extra Practice (trace ★ and ★★★ moved)
- [teacher-notes] prereq, I Do, We Do, exit notes had no intro / steps and no problem had tools -> intro, steps (lists) and shapes2d tools with each problem's shapes added on all 13 problems
- [teacher-notes] You Do steps were one "1. ... 2. ..." string (player splits on "N. ") -> Python lists
- [other] lesson tools list was timer, counters, cube -> shapes2d, objects, counters
- [support] support cards on 13 problems + 4 warm4_guides; tools preloaded (shapes2d circle / triangle / oval / turned triangle with sides and vertices; warm: dotcards 3, balance teddy vs ball, patternmaker AB objects, picture counters 2 + 1 apples and numbertrack 1 to 5 marker 2)
- answers rechecked (3, teddy, pear, 3; circle, triangle; clock circle, sign triangle, sun / window / roof / flag, plate circle vs bumpy slice, sort hoops, prints; You Do wheel + button, trace, orange-circle / tent-triangle, cake slice; exit): pictures match, no errors; no CCSS gaps entry for this id
- practice level checked: warm-up count 3, heavier, AB pattern, 1 more than 2 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Sharing
- [teacher-notes] We Do 1 point said "The same buttons for more teddies" (the problem shares dates) -> "The same 6 dates for more teddies"
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (equalgroups with each problem's groups / each / remainder + counters with its total; warm: tenframe 6, shapes2d square and 2 right triangles for the cut, tenframe 4 + 1, unitmeasure towers 5 / 2 / 6)
- answers rechecked (6, 2 triangles, 5 apples, purple tower; fair yes, 8 shells; 6 / 2 = 3, 10 / 2 = 5, 6 / 3 = 2, 6 / 4 = 1 r 2, 7 / 2 = 3 r 1, 9 / 3 = 3; You Do 2, 1, 2, 2 r 1; exit 4): no errors; steps already lists
- [practice-level] warm-up box 3: 4 frogs and 2 more = 6 (combining past 5) -> 4 apples and 1 more = 5 (set built in the def from the shared warm bank; Rotate line, warm_domains and warm tier2 rebuilt; warm4_guides box 3 updated)
- audit 0 missing, check_layout 0 FAIL

## PK_Sort_objects_to_a_type
- [tools] every problem tool was a bare {"k": "objects"} / counters n only, the check had none -> picture counters pre-loaded with each problem's set (leaves vs not leaves, brown / not brown, 3 red buttons + 3 not red, 3 animals + 3 cars, 3 acorns, 3 blue stars + 2 not stars, leaf + stones, fruit, 3 cars + 3 not cars), labelled where a stand-in picture is used
- [support] support cards on 15 problems + 4 warm4_guides; support tools reuse each problem's pre-loaded set (warm: colored cubes for the crayons, fingers 2, apple + ball, find the match)
- answers rechecked (green crayon, 2, ball, frog; different, green / red; leaves / not leaves, brown / not brown, 3 red buttons, animals / cars; You Do 3 acorns, 3 star buttons, leaf / stone hoops, any fruit; exit cars / not cars): no errors; steps already lists
- practice level checked: warm-up color, count 2, odd one out, match (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Subitise_0_to_5
- [support] support cards on 14 problems + 4 warm4_guides; tools preloaded (dotcards with each problem's amount and flash 2 s, scatter 4 for "same amount, new pattern", empty card for 0, fingers to show the number, numcards with the problem's choices; warm: numbertrack 1 to 5 with 5 hidden, clock 8:00 for night, tenframe 4, patternmaker AB)
- answers rechecked (5, night, 4 ducks, apple; 2, 3; 3 candles, 0, 5, 4 and 4, memory pairs 3/3 and 0/0; You Do 2, 3, 4-4 and 1-1, 4 dots; exit 5 and 0): no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up next number to 5, night, count 4, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Subitise_1_2_and_3
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (dotcards with each problem's amount, flash 2 s, line / scatter layouts for "looks different, still 3", fingers and numcards 1 to 3; warm: colored cubes for the hats, jug 3 cups 0.9 / 0 / 0.5, big and small teddy, 2 fish)
- answers rechecked (red hat, empty middle cup, big dog left, 2 fish; 3 stars, 2; 2, 3, 3 and 3, 2 then 1, match 2/3/1, partners; You Do plates 1 and 3 (2 dots), 3, plates 1 and 3 (3 dots), draw 3; exit 3): no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up color, empty, big, match (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Subitise_4_and_5
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (dotcards with each problem's amount, flash 2 s, parts 2 and 2 / 3 and 1 / 3 and 2 for "how did you see it", scatter for new arrangements, fingers, numcards 4 to 5 and 1 to 5; exit support loads both 4 and 5; warm: numbertrack 1 to 5 with 4 hidden, shapes2d circle / triangle / circle, position ball, patternmaker AB)
- answers rechecked (4, circles 1st and 3rd, ball under (2nd), banana; 3, 4 cars; 4, 5, 4, 5, match 5W-5 / zigzag-4, beanbag 4; You Do plate 1, cross-5 / line-3, ring and 2-and-3 plates, draw 5; exit 4 then 5): no errors; steps already lists
- practice level checked: warm-up next number, circles, under, AB pattern (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Take_away
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (tenframe + counters with each problem's first amount, to push off the ones taken away; fingers 5 and 4 for 1 less; warm: tenframe 7, jug glasses 0.2 / 1.0, tenframe 10 + 3, numbertrack 25 to 31 with 30 hidden)
- answers rechecked (7, full glass, 13, 30; 7 buns, 4 fingers; 10 - 2 = 8, 8 - 3 = 5, 5 - 2 = 3, 3 - 1 = 2, 9 - 4 = 5, 6 - 2 = 4; You Do 3, 2, 7, 6; exit 4): pictures match, no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up count 7, full, 13 as 10 and 3, after 29 (teen numbers and counting to 30 are taught earlier in PK4): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Talk_about_time
- [wording-sped-ell] exit prompt "1. Count your claps. 2. Explain what you did yesterday." (numbered "N. " text, which the player splits) -> "Count your claps. Explain what you did yesterday."
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (timer, tally with the example count, counters / tenframe with each count, numbertrack 1 to 7 week strip marked at Wednesday; warm: numbertrack 5 to 10 with 9 hidden, unitmeasure green 8 / orange 5 pencils, patternmaker AB, tenframe 5 + 1)
- answers rechecked (9, green pencil, banana, 6; night, 5; jumps / claps any count, yesterday Tuesday / tomorrow Thursday, 8 pom poms, starting timer middle, light toast; You Do finished timer right, 6, dark toast, drawing; exit): no errors; note: the lesson uses a 30-second timer while the I can line says one minute (WRM uses both) -> left
- practice level checked: warm-up next number 9, longer, AB pattern, 1 more than 5 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Use_3_D_shapes_for_tasks
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (shapes3d with each problem's solids, faces / faces2d shown where flat faces matter; warm: fingers 3, clock 8:00 for night, compare 6 and 9, shapes3d cube / cylinder / sphere)
- answers rechecked (3, night, group of 9, cylinder; cone, cuboid; curved, flat; sphere rolls, sphere rolls off, cuboid at the bottom, cone on top; You Do cylinder, sphere, sphere-roll / cube and cuboid-stack, tower; exit cube or cuboid): no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up fingers 3, night, more of 6 and 9, cylinder (PK): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Verbal_counting_beyond_20
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (counters in rows of 5 with each set's count, numbertrack 1 to 30 marked at the last number, tenframes 10 + n for sets to 20, hundred square 1 to 30 shaded to the count past 20, numbertracks with the problem's start / hidden number / count back; warm: tenframe 9, shapes2d with sides, unitmeasure ribbons 4 / 7, tenframe 10 + 6)
- answers rechecked (9, square, red ribbon, 16; 17 fish (6 + 6 + 5), 20; 27, 18, 21, 23, 23 to 30, 25 back to 20; You Do 22, 27, 25, 25; exit 25): pictures match, no errors; problem tools already pre-loaded; steps already lists
- practice level checked: warm-up count 9, 4 sides, longer, 16 as 10 and 6 (teen numbers taught earlier in PK4): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Verbal_counting_patterns
- [tools] You Do 4: the hundred square shaded 24, the answer -> shade 1 to 4 and 21 to 23, 24 hidden (tap to show)
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (numbertracks around each number with the next one hidden, hundred square 1 to 40 with the problem's hidden / shaded numbers, tenframes 10 + 9 for 19 to 20; warm: tenframe 6, clock 8:00 for night, jug 0.5 / 0 / 1.0, tenframe 10 + 6)
- answers rechecked (6, night, empty jug middle, 16; 21, 10; 11, 20, 31, 20, 21 to 23 pattern, 32 back to 26; You Do 40, 19, 23, 24; exit 20 and 30): no errors; steps already lists
- practice level checked: warm-up count 6, night, empty, 16 as 10 and 6 (teen numbers taught earlier in PK4): no change
- audit 0 missing, check_layout 0 FAIL

## PK_Visualise_from_different_positions
- [tools] problem tools were bare {"k": "position"} / {"k": "objects"} / {"k": "shapes2d"} -> position with the problem's object (teddy for the animals, ball) and hide on, picture counters for the tree and animal, shapes2d circle / square top views; lesson tools list cube, counters, timer -> position, shapes3d, shapes2d
- [support] support cards on 15 problems + 4 warm4_guides; tools preloaded (position, shapes3d cup / box / ball with faces2d; warm: dotcards 4, picture counters 2 and 3 balls, unitmeasure towers 6 / 3, equalgroups 2 x 3 dates)
- answers rechecked (4, hoop of 3, tower of 3, 3 and 3 dates; ball next to the box, giraffe / tree; giraffe in front (Ali) / behind (Sara) checked against the drawing order, bird hidden by the tree, cow, cat seen from the back, cup-circle / box-square; You Do teddy right, ball right, box-square / ball-circle, duck behind; exit camel behind / in front): no errors; steps already lists
- practice level checked: warm-up count 4, 3 balls, shorter, share 6 as 3 and 3 (PK): no change
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- defs/_pk_b8.py SETS["sharing"]: box 3 "frogs" (4 and 2 more = 6) combines past 5 for a PK warm-up; PK_Sharing now builds its set in the def with "apples" (4 and 1 more). Proposed: SETS["sharing"] = ["tf6", "cut2", "apples", "shorter_t"] (then the def override can go). Other SETS using "frogs" may need the same check.
- defs/_w07_k.py _w (data-write="1") on a circle-the-picture You Do makes the sheet size it as a write-in box and the ★ boxes took a whole page (PK_Shapes_in_the_environment went to 3 pages); fixed in the def by not using _w there. Worth checking other PK defs that wrap circle-only pictures in _w.
- player tools2.js objects ("Picture counters") has no kinds for acorn, stone, stick, frog, cat, giraffe, duck: stand-ins (brown cube, fish, teddy) are used with a label in PK_Sort_objects_to_a_type and PK_Visualise_from_different_positions; adding those kinds would let the tools match the pictures.

COUNTS reviewed=13 found=10 fixed=10 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=3, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=1, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=1, support=13, practice-level=1, tools=3

---
# b20_log.md
# qw7 b20 log

## G4_Multiples
- source: G4 dict in lessons/_kit/lessons.py (not a defs/ file); only G4's data edited (support= on its _gd calls, warm4 / warm items, new G4["warm4_guides"] after G4["student_intro"]); no function, helper or other lesson touched
- [support] support cards on 19 problems (3 check, 2 I Do, 4 We Do, 8 You Do, 2 exit) + 4 warm4_guides; tools preloaded (array / equalgroups with each problem's groups, each, total and remainder (13 = 4 threes r 1, 47 = 11 fours r 3, 53 = 10 fives r 3, 57 = 9 sixes r 3), hundred square shading that problem's multiples (3, 5, 7, 9, 10, Rosie and Jack's 15s shaded), number lines with that problem's jumps (+3, +4, +5, +6, +7, +8, +9, +15 from 90 with 100 and 160 marked), bundles 10 tens 5 ones for the 15s; warm: numberline 300 to 400 with 372 marked + pvchart 372, column 506 − 248 + open number line 248 to 506, multchart 4s hit 9 + equalgroups ? groups of 4 in 36, clock 8:10 to 8:45 + minutes time line)
- [practice-level] warm4 box 1: Round 4,372 to the nearest 100 = 4,400 (G4, 4-digit) -> Round 372 to the nearest 100 = 400 (round_line 300 to 400; slide, answer updated)
- [practice-level] warm4 box 3: 73 ÷ 4 = 18 r 1 (G4, 2-digit ÷ 1-digit with remainder) -> 36 ÷ 4 = 9 (G3 fact; slide, answer updated; strand Divide and guide "Rotate" line still right)
- [practice-level] old warm rows (data only, warm4 is what renders): 6,358 + 2,794 = 9,152 -> 458 + 276 = 734; Round 4,372 to the nearest hundred -> Round 372 = 400; Round 386,519 to the nearest 10,000 -> Round 386 to the nearest ten = 390
- warm4 boxes 2 (506 − 248 = 258) and 4 (8:10 to 8:45 = 35 minutes) are G3: no change
- [tools] existing problem tools were already pre-loaded with each problem's numbers: no change needed; all new tools use only TOOLS_SPEC.md keys / fields
- answers rechecked (15, 20; 30; Yes; 3, 6, 9 and 3 × 2 = 6; 35, 70, 84; 5, 10, 15, 20; 9s track 0 to 90; 2s to 20; 6, 18, 21; 4s to 20; 28, 35, 56, 63; 0, 24, 32, 48, 56, 64, 72, 80; 25, 40, 70, 85; 47 No; 6; 105, 120, 135, 150; Rosie and Jack 30; exit 6, 12, 18, 24, 30 and 57 No): no errors; steps already lists; no slash fractions or decimals students see in the rendered warm-up
- check_layout before edit: 0 FAIL, 7 WARN; after: 0 FAIL, 7 WARN (same space WARNs); support check prints `[] 4`; `import lessons` clean
- audit 0 missing, check_layout 0 FAIL

## Needs shared fix
- G4_Multiples lives in lessons.py (shared file) rather than a defs/ file, so every later content pass needs a lessons.py exception; moving the G4 dict (and its guides) to defs/g4_multiples.py would make it like every other lesson.
- G4["warm"] / G4["warm_domains"] are dead data once G4["warm4"] exists (render_html.warm4 uses warm4); still read by the old render_sheet.py / render_slides.py only. Kept in step anyway.

COUNTS reviewed=1 found=5 fixed=5 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=0, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=1, practice-level=4, tools=0
