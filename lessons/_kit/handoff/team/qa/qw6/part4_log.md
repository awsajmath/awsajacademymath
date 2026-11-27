# QA wave 6, part 4 (G5)

Note for all entries: the renderer does not read L["warm4_guides"] yet, so each def also sets L["warm4"][i]["guide"] to the same note
(render_site already shows warm4[i]["guide"] in the Guide panel). Support cards are appended to each problem's guide
(`p["guide"] += _gd(support=...)`) at the end of the def, so no helper changes. Tool keys only from TOOLS_SPEC.md.

## G5_Add_or_multiply
- [practice-level] warm4 box 3: "3.45 + 2.7 =" (G5 decimal addition) -> "4,358 + 2,764 =" (7,122), strand Addition; rotate text + warm strands updated
- [support] support cards on 20 problems + 4 warm4_guides (12 × 6, simplify 6 eighths, 4,358 + 2,764, round 4,567,890); tools preloaded (bars, equal groups, rule tables × 3 / × 4, number lines with marks, column +, pvchart)
- answers recomputed (72, 3 quarters, 7,122, 5,000,000; 6; ÷ 4; 16; 6; 4; 9 or 12; 8 and 3; 20 or 36; 12, 18, 24; first 3 true; ± 10; × 3 ÷ 3; 4; 15, 20 / 20, 40; 24, 36, 48; a); True/False; Both; 6 and 3; 35 and 63): correct. No CCSS gaps listed. Pictures match. audit 0, check_layout 0 FAIL.

## G5_Area_and_perimeter
- [layout-fill] youdo[3] (★★ rectilinear shape, 9 m by 7 m): picture squeezed to about 20 mm, side labels unreadable -> shape made 9 m by 6 m (picture not marked write-on, labels fs 44); answer, Point, steps and Watch recomputed: area 27 + 15 = 42 square m, perimeter 9 + 3 + 4 + 3 + 5 + 6 = 30 m
- [tools] youdo[5] generic {"k": "multchart"} -> arrays 4 by 6 and 3 by 8
- [support] support cards on 20 problems + 4 warm4_guides (12 × 7, 3 feet to inches, 1 quarter as a decimal, 345 × 6); tools preloaded (arrays, grids, convert ft-in, decimal grid, column ×)
- answers recomputed (84, 36, 0.25, 2,070; 20, 18, perimeter; 24/20, 30/26, width 4 / 24; 35/24, 36/28, A, False/True; 24/22, 25/20, perimeter, 42/30, 4/26, a) d), 5 by 5 = 25, 72/34; 28/22, 39/28): correct. Practice level OK (all G4). No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Common_factors
- [spelling-style] wedo[2] "35 sweets" (UK word) in prompt, work, answer, notes -> "candies"
- [support] support cards on 20 problems + 4 warm4_guides (8 × 6, round 7.46, 6,000 − 2,450, lines of symmetry of a square); tools preloaded (arrays per number, equal groups 5 × 7 / 6 × 4 / 18 = 4 × 4 r 2, number lines, column −, pvchart, shapes2d square)
- answers recomputed (48, 7.5, 3,550, 4; 2 4 8, yes, 1 11; 1 2 5 10, 1 2 4, 45; Venn 15/24, 1 2 4, 5 bags 7 + 5, yes; 1 3, Venn 8/10, yes 8 11, 1 2 5 10, 6, T F T, 12, 6 bags 4 + 3; 24 list, 1 2 3 6): correct. Practice level OK (rounding 7.46 is not an operation). No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Consolidation_of_arithmetic
- [practice-level] warm4 box 2: "25% of 40 =" (G5/G6 percentages) -> "40 ÷ 4 =" (10), strand Division facts; warm strand list + tier2 updated
- [omission] no Extra Practice sheet (all 8 You Do fit on 5 pages) -> 3 more You Do: ★★ "6.4 + 2.75 =" (9.15), ★★ "1,296 ÷ 6 =" (216), ★★★ "15 boxes of 24 cans, sells 196: how many left?" (164, work grid); full notes + tools; You Do reordered ★, ★★, ★★★; the cans problem now goes to Extra Practice (1 page)
- [teacher-notes] wedo[0] Watch "Writing 32 ((20 − 8) × 2 ... left to right)": left to right gives 24 -> "Writing 24 (20 − 8 = 12, then × 2)"
- [wording-sped-ell] notes used "regroup" (fixed word is "exchange") in 14 places -> "exchange"
- [support] support cards on 23 problems + 4 warm4_guides (6 × 8, 40 ÷ 4, 0.45 vs 45%, 1 quarter + 2 quarters); tools preloaded (arrays, equal groups, pvchart, number lines with marks, column + − × ÷, bar models share / part-whole, fraction bars, decimal grid)
- answers recomputed (48, 10, equal, 3 quarters; 42, 275, 4 × 2; 36, 4,131, 1,344; 4, 5.12, False 26, 1,500; 21, 2,325, 2,052, 216, 3 fifths, 3 of 4 = 24, 558, (5 + 3) × 4, 9.15, 216, 164; 5, 1,081): correct. No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Divide_by_10_100_and_1000
- [practice-level] warm4 box 2: "3.4 × 100 =" (G5 decimal × 100) -> "34 × 100 =" (3,400), strand Multiply
- [layout-fill] ido[0] Gattegno chart digits about 1.5 mm high (fs 19) -> gattegno(cw=62, rh=50, fs=27): digits readable
- [layout-fill] youdo[5] chain 586 ÷ 10 ÷ 10 ÷ 10 boxes and labels small -> fs 34, box height 90
- [support] support cards on 20 problems + 4 warm4_guides (56 ÷ 7, 34 × 100, 1,000 − 368, right triangle); tools preloaded (pvchart with each problem's digits and columns, bar model share 40.8 ÷ 2, number line 368 to 1,000, column −, multchart hit, shapes2d, angle 90)
- answers recomputed (8, 3,400, 632, right; 320, 0.06, 42; 0.3 0.8, 21, 0.21; 0.434, 123 12.3 1.23 0.123, 2.04, =; 6.4, 0.48, 0.35, 2.9 0.614 0.075, 1,000 50.9 0.207, 0.586, T F T, No 30.06; 5.06 0.024, No 0.63): correct. No tricks in notes ("move the decimal point" only named under Avoid). No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Dual_bar_charts
- [practice-level] warm4 box 4: "3.4 + 2.75 =" (G5 decimal addition) -> "3,425 + 2,750 =" (6,175), strand Addition; strand list updated
- [layout-fill] prereq[0] apples bar graph sized at 3.5 box heights (labels tiny) -> 4.5 (default), fs 24
- [support] support cards on 20 problems + 4 warm4_guides (48 ÷ 6, volume 4 × 3 × 2, triangle area base 6 height 4, 3,425 + 2,750); tools preloaded (barchart with each graph's exact data, number lines in the graph's interval, compare bar model, datatable of the sport pairs, partwhole 6 + 9, volume tool, grid, column +)
- answers recomputed (8, 24, 12, 6,175; 8, 8, 5; 13, Mon, 6; 1,000, 200, False, bars 6 9 10 7; 14, 12, Basketball, 4, Running, 15, 8, 10 6 Grade 4; 15, 300): correct; graph data match the answers. CCSS test type (draw bars, scale of 2) present (wedo[3]). audit 0, check_layout 0 FAIL.

## G5_Evaluate_expressions_with_brackets
- [practice-level] warm4 box 3: "0.4 × 3 =" (G5 decimal ×) -> "4,312 − 1,856 =" (2,456), strand Subtract; warm strand list updated
- [layout-overflow] check A, B, C: the expression broke over 2 lines in the narrow grid cells ("(3 + 4) / × 2 =") -> not grid cells; one line "(3 + 4) × 2 = □" in a frame (no wrap)
- [support] support cards on 19 problems + 4 warm4_guides (12 × 6, common multiple of 4 and 6, 4,312 − 1,856, round 248,615); tools preloaded (equal groups and share bar models for each layer's numbers, number lines, array 6 × 12, hundred squares of 4s and 6s, column −, pvchart). Problem notes had no tools: there is no order-of-operations key in TOOLS_SPEC (see Needs shared fix), so tools are on the support cards.
- answers recomputed (72, 24, 2,456, 250,000; 11, 14, 9; 18, 3; 25, 4, 16 ≠ 4, No 12; 16, 20, 6, 10, 10, = (4 and 4), 50, 2 × [(3 + 4) − 1]; 26, 9): correct. No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Imperial_measures
- [practice-level] warm4 box 3: "3.5 × 100 =" (G5 decimal × 100) -> "2,450 ÷ 5 =" (490), strand Divide; strand list + tier2 updated
- [repeat] exit = I Do 2 and 3 word for word (10 feet = 120 inches; 240 ounces = 15 pounds) -> exit "7 feet = ___ inches" (84) and "160 ounces = ___ pounds" (10); notes, tools and Guide D exits updated
- [omission] no Extra Practice sheet (all You Do fit) -> 3 more You Do: ★★ 7 pounds to ounces (112, ratio table), ★★ 3 feet ___ 40 inches (<), ★★★ 2 pounds 4 ounces in ounces (36, work grid); notes + tools; ★★ before ★★★; Extra Practice now 1 page
- [tools] check A, B (12 × 5, 16 × 3) had a generic grid -> arrays 5 × 12 and 3 × 16 split at 10
- [support] support cards on 23 problems + 4 warm4_guides (12 × 4, 10 miles to km, 2,450 ÷ 5, 1 m to cm); tools preloaded (convert ft-in / lb-oz / gallons-pints with the problem's rows, bar models equal / group with the numbers, rulers in inches and cm, convert miles-km and m-cm, column ÷)
- answers recomputed (48, 16, 490, 100; 60, 48, centimeter; pound ounce inch, 120, 15; 5, 60 and 68, >, False; 12, 16, 24, 6, 240, >, 112, <, 32 pints, 155 cm, 36; 84, 10): correct. No CCSS gaps listed. audit 0, check_layout 0 FAIL.
