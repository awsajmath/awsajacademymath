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

## G5_Multi_step_problems
- [practice-level] warm4 box 2: "1/2 × 1/4" (G5 fraction ×) -> "2/5 + 1/5" (3/5, G4 same denominator); box 3: "3.6 × 4" (G5 decimal ×) -> "1,236 × 4" (4,944); strand lists (Guide D + warm guide) updated
- [omission] no Extra Practice sheet -> 3 more You Do: ★★ 1/2 + 1/3 + 1/6 (6/6 = 1), ★★ Sam walks 1 1/2 km then 3/4 km (2 1/4 km, CCSS word format), ★★★ Lina 5 m ribbon uses 1 1/2 and 2 1/4 (1 1/4 m, work grid); notes + tools; ★★ before ★★★; Extra Practice now 1 page
- [support] support cards on 22 problems + 4 warm4_guides (12 × 11, 2/5 + 1/5, 1,236 × 4, 2 3/4 to quarters); tools preloaded (fraction lines with the problem's denominators, mixed numbers with the problem's improper fraction, part-whole with the given parts, number lines in eighths / quarters with marks and jumps, jug, column ×, array)
- answers recomputed (132, 3/5, 4,944, 11/4; 5/6, 1 3/4, 1/2; 1 5/9, 17/20 L; 19/20, 1 5/8, 6 3/4, 1; 11/12, 2 1/4, 1 1/2, True, 7/10, 2 3/4, 1, 2 1/4, 1 5/8, 2 3/8, 1 1/4; 1 7/12, 11/20): correct. CCSS NF Q3/Q4 formats present. audit 0, check_layout 0 FAIL.

## G5_Negative_numbers
- [layout-fill] check A: number line −4 to 4 drawn about 15 mm wide in its cell (labels unreadable) -> the same question as a number row "−4, −3, □, −1, 0"
- [layout-fill] youdo[5] thermometer −8 to 10 small -> sized to 4.5 box heights (now full height on Extra Practice); ido[1] thermometer sized too (still smallish in its half cell, readable)
- [support] support cards on 20 problems + 4 warm4_guides (7 × 8, round 4,762, 2,450 + 380, 6,000 − 1,250); tools preloaded (number lines with the start marked and the 2 jumps to 0 and past 0 for each problem, vertical difference lines, column + −, multchart, arrays)
- answers recomputed (56, 4,800, 2,830, 4,750; −2, −3, −3 °C; −3, 13, 2 and 0; 2, 12 and 24, 16 m, −7 −4 −2 0 3; −5 −3 −1 2, −2 and 2, −2 °C, −4 and 3, floor −2, 14, F T T, −1 °C; −4 and 3, 10): correct. Practice level OK. No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Order_fractions_decimals_and_percentages
- [practice-level] warm4 box 4: "2.5 × 3 =" (G5 decimal ×) -> "2,508 × 3 =" (7,524), strand Multiply; strand list + tier2 updated
- [repeat] exit[0] "3 fifths ___ 35%" = We Do 3 word for word -> "4 fifths ___ 85%" (<, 80%); notes, tools, Guide D exits updated
- [repeat] youdo[3] ordered the same cards as We Do 2 (0.6, 2 fifths, 11%) -> cards 0.7, 3 fifths, 18% (18%, 3 fifths, 0.7); Point / Watch updated
- [tools] prereq[1] and youdo[5] had a bare {"k": "pvchart"} -> pvchart with 0.45 / 0.09 in O t h (+ decimal grid)
- [support] support cards on 19 problems + 4 warm4_guides (12 × 5, 0.35 as %, d ÷ 4 = 9, 2,508 × 3); tools preloaded (decimal grid with the first amount, 0 to 1 number line marking every amount as hundredths, fraction bars, part-whole bar for the cake, column ×)
- answers recomputed (60, 35%, 36, 7,524; 60%, <, 0.5 = 50%; 3 fourths 95% 0.97, less / more; D A C B, No 0.6, >, b) 7 twentieths; >, =, 0.45 2 fifths 9%, 18% 3 fifths 0.7, 0.8 3 fourths 72%, T T F, No 80%, Bea 25%; <, 13 hundredths 21% 7 tenths 0.9): correct. No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Place_value_integers_and_decimals
- [repeat] exit[1] "4 tens, 3 ones, 0 tenths, 2 hundredths, 7 thousandths" = 43.027, the I Do 2 number -> 6 tens, 1 one, 0 tenths, 5 hundredths, 9 thousandths (61.059); notes, tools, Guide D exits updated
- [layout-fill] check boxes printed in the order B, A, C (the wide B box goes first) -> check items reordered so the wide one is Check A (0.6 = ___ hundredths); check text as frames
- [support] support cards on 18 problems + 4 warm4_guides (9 × 6, 3,120 ÷ 4, round 6,451,309, QR 2.50 + QR 1.25); tools preloaded (pvchart T O t h th with each problem's number, decimal grids 60 / 12 / 50, column ÷, number line 6,450,000 to 6,460,000, Qatari money notes and coins)
- answers recomputed (54, 780, 6,450,000, QR 3.75; 60, 0.007, 40; 23.507, 40 3 0.02 0.007; 7 0 8, 5 0.5 50, T T; 14.062, 50.38, 0.08, 0.2 / 0.4 + 0.07, c), a) c), 5 / 5 and 0, 20.73; 3 0.3 0.003, 61.059): correct. Practice level OK. No CCSS gaps listed. audit 0, check_layout 0 FAIL (sheet prints at squeeze level 2; youdo[0] chart counters small but countable).

## G5_Problem_solving_across_strands
- [practice-level] warm4 box 3: "20% of 50 =" (percent of an amount, G6) -> "250 ÷ 5 =" (50, Division); box 4: "3.6 + 2.75 =" (G5 decimal +) -> "3,600 + 2,750 =" (6,350, Addition); strand list + tier2 updated
- [layout-fill] check boxes printed in the order B, A, C (wide box first) -> reordered so 1 kg = ___ g is Check A
- [tools] prereq[2], wedo[3], youdo[2], youdo[6], youdo[7] had no tools -> grid 7 × 5, bar 10 × 3, bar graph 6 8 10, column 3.50 − 1.75, bar 240 shared in 4
- [support] support cards on 20 problems + 4 warm4_guides (8 × 7, net of 6 squares, 250 ÷ 5, 3,600 + 2,750); tools preloaded (Qatari notes, bar models part-whole / equal / share / group with each problem's numbers, clock 8:45 to 10:10, volume 5 × 4 × 3, jug 2,000 / 3,500 ml, calendar 14 days, convert m-cm and kg-g, column ×, shapes3d cube)
- answers recomputed (56, cube, 50, 6,350; 1,000, 3.25, 16; QR 12.50, 40 m² and 26 m, 8 cups; 18, 10:10, 60 cm³, True; QR 15.25, 50 cm, 8, QR 12.50, 28 cm, 1,750, 2.55 liters, 20; QR 22.50, 165 cm): correct. Fractions in prompts are stacked by the renderer. No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## G5_Read_and_write_numbers_to_10000000
- [support] support cards on 19 problems + 4 warm4_guides (96 ÷ 4, factors of 12, 2 kg in g, 0.45 vs 0.5); tools preloaded (grouped pvchart and part-whole split at the commas for each number, number lines to 1,000,000 / 1,500,000 with the numbers marked, arrays, convert kg-g, decimal grids, share bar)
- answers recomputed (24, 1 2 6 12, 2,000, 0.5; three hundred twenty-six, 4,326,509, 2,000,000; 1,250,341 words, 2,046,143; 326,000 + words, 5,317,418, 500,000 and 3,500,000, True; 2,615,307 words, 4,200,060, 3,704,215 expanded, b), 550,000 and 1,500,000, 9,080,800 words, False 1,070,012, thousands; 2,083,012 and 500,000, 4,505,604 words): correct; US words, no "and". Practice level OK. Long answers in a=. No CCSS gaps listed. audit 0, check_layout 0 FAIL. No content errors found.

## G5_Round_any_integer
- [picture-mismatch] youdo[1] 274,815 to the nearest 10,000: on the drawn line the arrow sits on the 275,000 midpoint (looks halfway, so "round up") -> 273,815 (clearly before the midpoint; answer 270,000); Point / steps updated
- [repeat] exit[0] rounded 68,547 = the You Do 4 number -> 34,682 (35,000 and 30,000); notes, tools, Guide D exits updated; exit[1] got a number line tool
- [layout-fill] check boxes printed in the order B, A, C (wide box first) -> reordered so "Count in 10,000s" is Check A
- [spelling-style] Check B stuck note "practise" -> "practice"
- [support] support cards on 20 problems + 4 warm4_guides (9 × 6, 543 vs 554, 45,662 − 28,915, round 46); tools preloaded (number lines from the previous to the next multiple with the midpoint and the number marked, pvchart 547,639 / 68,547, compare tool, column −, multchart)
- answers recomputed (54, <, 16,747, 50; 3,400, 430,000, 5,000; 430,000, 400,000, 33,000; 9,000,000, 547,600 548,000 550,000 500,000, 37,500 38,499 38,050, 70,000; 46,000, 270,000, 3,000,000, 68,550 68,500 69,000 70,000, False 400,000, c), 0 to 4, 74,999; 35,000 30,000, 5,000,000): correct. CCSS test type (one 6-digit number 4 ways) present. Practice level OK (5-digit − is 4.NBT.4). audit 0, check_layout 0 FAIL.

## G5_Short_division
- [support] support cards on 19 problems + 4 warm4_guides (9 × 8, round 4,562,318, 45,210 − 18,635, perimeter 12 by 7); tools preloaded (pvchart with each dividend in its own columns + short division column tool, equal groups 6 × 7 and 758 = 4 × 189 r 2, number lines, column −, grid)
- answers recomputed (72, 5,000,000, 26,575, 38 cm; 7, 300, 10; 1,221, 1,322 r 3, 4,107; 3,123, 87 r 1, False 2,009; 2,141, 1,417, 127 r 2, 23,609, c), 2,306, 163, 87 r 2 less than 3; 1,563, 44): correct; I Do 1 counters match 4,884. Practice level OK. No CCSS gaps listed. audit 0, check_layout 0 FAIL. No content errors found.

## G5_Solve_problems_with_division
- [support] support cards on 19 problems + 4 warm4_guides (72 ÷ 8, 1,368 ÷ 4, 5,000 − 1,236, round 4,567); tools preloaded (part-whole with each problem's friendly parts + equal groups, share bars for divide-by-factors, group bar models + column ÷ for the remainder stories, pvchart 34,000, number lines)
- answers recomputed (9, 342, 3,764, 4,600; 100, 30, 21; 140, 360 then 120, 3 r 10 so 4 buses; 130, No 8, 3,400; 210, 106, 80, 136, a) b) d), 42 r 3 so 42 boxes, QR 120 and QR 600, 528 / 4 left / 23 buses; 217, 32): correct. Practice level OK. No CCSS gaps listed. audit 0, check_layout 0 FAIL. No content errors found.

## G5_The_first_quadrant
- [ccss-test-type] G test Q1 (label x-axis, y-axis, origin and number a blank grid, plot incl. a point on an axis) missing -> new You Do ★★ on a blank grid (no numbers, no axis letters): label, number 0 to 10, plot A (8, 9) and E (0, 5), full note + tools; We Do 3 now uses the blank grid too ("Label the axes and the origin. Number each axis 0 to 10. Plot A (7, 1) ...")
- [practice-level] warm4 box 3: "2.4 × 3" (G5 decimal ×) -> "1,245 × 3" (3,735), strand Multiply; Guide D warm-up rotation text updated
- [support] support cards on 20 problems + 4 warm4_guides (8 × 7, divisible by 3, 1,245 × 3, value of 6 in 3.164); tools preloaded (coordgrid with each problem's points, plot mode for plotting problems, the missing corner as "?")
- answers recomputed (56, 42 and 75, 3,735, 6 hundredths; 4, y-axis, 5; A (2, 4), B (0, 8) C (9, 0); A (6, 8) B (3, 4) C (0, 3), (x, 4), right triangle, (9, 1); A (4, 7) B (8, 2), plot P Q R, D (0, 7) E (5, 0), No (2, 5), (3, 3), (4, y), (9, 2) (9, 6) or (1, 2) (1, 6), (12, 6); (3, 5), (0, 6)): correct. audit 0, check_layout 0 FAIL.
- [layout-fill] not fixed: the packer leaves the top half of page 5 empty (You Do ★★ problems go to Extra Practice) and the small read-the-grid pictures (We Do 1, You Do 1) print about 30 mm with small labels; WARN only, renderer packing (see Needs shared fix)

## G5_Use_scale_factors
- [layout-fill] wedo[0] (draw the L enlarged by 2) and youdo[0] (draw the 3 by 1 rectangle enlarged by 2): the grid to draw on printed about 25 mm tall -> sized to 4.5 / 3.5 box heights (now full width)
- [support] support cards on 20 problems + 4 warm4_guides (7 × 6, 2 fifths as a decimal, area 6 by 4, 324 × 6); tools preloaded (grids sized for the enlargement, rule tables × k with the original sides, bar models equal / group / share with the problem's lengths, fraction lines 5 and 10, arrays, column ×)
- answers recomputed (42, 0.4, 24, 1,944; 15, 6, 3 by 2; 6 and 3, 4, 24 and 20; L doubled, 3, No 12 cm, 18; 6 by 2, 21 and 6, 3 and 2, 4, b), a) b) d), 6 by 3, 12 and 36; 20 by 12, 3): correct. Fractions stacked (1 1/2). Practice level OK. No CCSS gaps listed. audit 0, check_layout 0 FAIL.

## Needs shared fix
- render_site.py / render_html.py: L["warm4_guides"] is never read; the warm-up box note comes only from L["warm4"][i]["guide"]. Every def in this part sets both (def-only workaround). Proposed: in render_site.py, before building gp, `for w, g in zip(R.warm4(L), L.get("warm4_guides", [])): w.setdefault("guide", g)` (or copy them in lessons.py after _load_defs).
- render_sheet2.py check-row packing: when one check box is wider (a long one-line answer frame), it is printed first, so the letters come out B, A, C. Worked around by reordering prereq in 3 defs (place value, problem solving, round any integer). Proposed: keep the lesson order in the check row, or letter the boxes in print order.
- render_sheet_weasy.py / render_sheet2.py: G5_The_first_quadrant leaves the top half of sheet page 5 empty while You Do ★★ problems go to Extra Practice, and small read-the-grid pictures in half cells (_g5_coordinates.grid via big(..., 54)) print about 30 mm with tiny labels. WARN only; needs the packer to fill page 5 before moving problems.
- TOOLS_SPEC.md has no order-of-operations / expression tool key (README lists `expression`), so G5_Evaluate_expressions_with_brackets problems only get counters / bar-model tools on the support cards.
- Tall narrow pictures (thermometers in G5_Negative_numbers) still print small in a half cell even with sized(); a per-picture minimum height for tall SVGs would help.

COUNTS reviewed=19 found=42 fixed=41 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=1, teacher-notes=1, omission=3, fraction-slash=0, money=0, layout-overflow=1, layout-fill=11 (1 not fixed), layout-pages=0, work-area=0, ccss-test-type=1, spelling-style=2, repeat=5, other=0, practice-level=12, tools=4 (plus every tools list preloaded on the new support cards), support=19 lessons (381 support cards + 76 warm4_guides)
