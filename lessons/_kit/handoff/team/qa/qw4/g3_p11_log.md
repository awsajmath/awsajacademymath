# qw4 G3 p11 log (content QA wave 3 + 26 Nov additions)

## G3_Solve_addition_and_subtraction_word_problems_within_1000_using_bar_models
- [unanswerable] You Do ★★ "Solve in columns." used the `big` key, which this renderer ignores: the sheet cell and the slide showed no numbers -> work line "837 − 659 = [box]" + slide text; it now prints (moved to Extra Practice by the page cap, with the other ★★/★★★ items)
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (concrete, visual, say, ideas, tools with this problem's numbers)
- [support-card] warm4: added L["warm4_guides"] (round 74, 7 × 8, estimate 398 + 205, × 4 rule table) with tools and support, attached to the boxes
- [practice-level] warm4 checked: rounding to 10, 7 × 8, rounding to 100, × 4 rule: G3 fluency / earlier G3 -> no change; no decimals or money
- [math] all answers and watch-for wrong answers recomputed (513, 335, 170, 534, 455, 235, 709, 377, 440, 220, 126, 178, 533, 187, 355, 663, 375) -> all correct
- after: audit 0 missing, check_layout 0 FAIL (3 WARN), slashcheck 0

## G3_Compare_and_order_mixed_numbers
- [money] warm4 box 3 coins read "0.25" (coins_svg grade="Grade 3") and the answer was "QR 1.50", slide "0.25, 0.25" (decimals in G3) -> coins labelled "25 dh", answer line "QR ___ and ___ dh", a = "QR 1 and 50 dh", slide reworded; warm tier2 line updated
- [practice-level] warm4 box 4 "2,456 + 1,378" (4-digit addition is the G4 standard) -> "345 + 278" (623)
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (fraction strips / number lines with this problem's numbers; fractions in words)
- [support-card] warm4: added L["warm4_guides"] (7 × 6, clock 4:45, money QR 1 + 25 dh + 25 dh, column 345 + 278) with tools and support, attached to the boxes
- [math] all compare / order answers rechecked -> correct
- after: audit 0 missing, check_layout 0 FAIL (3 WARN), slashcheck 0

## G3_Distributive_and_additive_area
- [practice-level] warm4 box 1 "23 × 3" (2-digit × 1-digit is the G4 standard 4.NBT.5) -> "56 + 27" (83, addition, G2 level); guide warm-up line and warm_domains updated
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (square tiles split into A and B, grid-paper drawing, arrays with this problem's split)
- [support-card] warm4: added L["warm4_guides"] (56 + 27, round 347, clock 7:15, 8 × 7 split 5 and 2) with tools and support, attached to the boxes
- [math] every L shape checked against its labels (side lengths add up) and every area recomputed (28, 24, 21, 54, 16, 29, 24, 18, 12, 18, 24, 56, 28, 19, 51, 32, 24) -> correct
- after: audit 0 missing, check_layout 0 FAIL (3 WARN), slashcheck 0

## G3_Equivalent_lengths_kilometres_and_metres
- [practice-level] warm4 box 3 "56 ÷ 4 = 14" (2-digit ÷ 1-digit is G4) -> "36 ÷ 4 = 9"; box 4 "3,450 + 1,200" (4-digit addition is G4) -> "450 + 270" (720); guide warm-up strands updated
- [layout-overflow] I Do 1 double number line: the last label "4,000" was cut at the right edge (sheet and Learn) -> local DNL() wrapper widens the picture 34 units (helper not edited)
- [teacher-notes] You Do ★★ Park/Beach watch line "Circling Park (2 > 2,500 looks smaller)" was garbled -> "Circling Park (2 km looks like more)"
- [tools-preload] both exits had no tools -> convert km-m, place value chart 6,450
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (1,000 m cards, place value counters, double number lines with this problem's numbers)
- [support-card] warm4: added L["warm4_guides"] (8 × 6, area 8 × 3, 36 ÷ 4, 450 + 270) with tools and support, attached to the boxes
- [math] all conversions rechecked (2,000, 3,000, 5,000, 2,400, 6,000, 2, 4,000, 8, 3 km 500 m, 250, 1,600, F/T/T, 5 km 300 m, Beach, 300, 4,070, 6 km 450 m) -> correct
- [layout-fill] check_layout box-fit WARNs (answer "5,000 m" includes the unit printed outside the box) -> not changed (WARN only)
- after: audit 0 missing, check_layout 0 FAIL (10 WARN, box-fit/space), slashcheck 0

## G3_Interpret_charts
- [repeat] You Do ★★★ "Draw the bars: Blue 8, Yellow 5, Green 13, Red 12" was the same task and data as We Do 2 -> new data "Cats 6, Dogs 11, Fish 3, Birds 9" (scale of 2, max 12); notes, steps and tool updated
- [repeat] You Do ★★★ total used the We Do votes (38) -> pets table, 6 + 11 + 3 + 9 = 29 children; notes and tools updated
- [omission] exit: wide=True exits made the ticket too tall, so exit 2 (True / False key) moved to Extra Practice and the sheet exit had 1 problem -> exits not wide; both exits on page 5
- [wording-sped-ell] warm4 box 2 "3:00 p.m. = ___ (24-hour time)" wrapped badly -> "Write 3:00 p.m. in 24-hour time." with the answer box below
- [support-card] all 18 problems (check 3, I Do 2, We Do 2, You Do 8, exit 2): added support cards (counters on paper circles for the key, cube towers by the scale, picture/bar graph tools with this problem's data)
- [support-card] warm4: added L["warm4_guides"] (7 × 8, 3:00 p.m. = 15:00, square perimeter 20 cm, 346 + 278) with tools and support, attached to the boxes
- [practice-level] warm4 checked: G3 level -> no change
- [math] all graph readings rechecked against the drawn graphs (10, 3, False, 8, 15, 10 cars, 7, 9, 2, 29, 8, False) -> correct
- after: audit 0 missing, check_layout 0 FAIL (3 WARN), slashcheck 0; Extra Practice now empty (it only held the moved exit)

## G3_Multiply_and_divide_by_6
- [other] warm4 box 4 answer "&gt;" showed as a literal "&gt;" on the slides (slashcheck 1) -> answer ">"
- [repeat] exit 1 "8 × 3, 8 × 6" repeated You Do ★★ (8 × 3 = 24, which is 8 × 6?) and the check (8 × 3) -> "Find 6 × 6. Use a 3s fact." (18; 36); guide exit line, notes and tools updated
- [repeat] exit 2 "30 ÷ 6" repeated You Do ★ (30 apples in bags of 6) -> "60 ÷ 6" (10)
- [omission] exit: wide=True exits made exit 2 move to Extra Practice (sheet exit had 1 problem) -> exits not wide and not calc-grid; both exits on page 5
- [tools-preload] exits had no tools -> array 6 × 6 + multchart 6; share bar 60 into 6
- [support-card] all 18 problems (check 3, I Do 2, We Do 3, You Do 8, exit 2): added support cards (cups, plates, arrays split into 3 and 3 with this problem's numbers)
- [support-card] warm4: added L["warm4_guides"] (4 × 3, 300 + 40 + 5, 46 + 27, 5 × 10 vs 45) with tools and support, attached to the boxes
- [practice-level] warm4 checked: G2/G3 fluency -> no change
- after: audit 0 missing, check_layout 0 FAIL (7 WARN), slashcheck 0

## G3_Order_numbers_to_10000
- [money] warm4 box 4 coins read "0.50, 0.10, 0.05" and the answer was "QR 0.75" (decimals in G3) -> coins labelled in dh, answer line "___ dh", a = "75 dh", slide "50 dh, 10 dh, 10 dh and 5 dh"; warm tier2 line updated
- [repeat] warm4 box 2 "Circle the greater number: 4,099 or 4,109" was today's skill (comparing 4-digit numbers) -> "Round 46 to the nearest 10" (50)
- [practice-level] warm4 box 3 "100 more than 2,950" (4-digit, the G4 standard) -> "100 more than 450" (550); guide strands updated
- [other] slashcheck 19 literal "&lt;" / "&gt;" in the answers shown on the slides (and check B a=GT) -> answers use plain < and >
- [other] slashcheck "undefined" in the guide ("Leaving ascending and descending undefined") -> "Not teaching what ascending and descending mean"
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (number cards on a Th H T O chart, counters, number lines with this problem's numbers)
- [support-card] warm4: added L["warm4_guides"] (72 − 38, round 46, 100 more than 450, 75 dh) with tools and support, attached to the boxes
- [math] counters in the I Do 1 / You Do 1 charts checked against 3,150 / 2,400 / 3,105 and 1,230 / 3,020 / 2,130; all orders rechecked -> correct
- [layout-fill] We Do 3 distance table prints small beside the 4 name choices -> not fixed (sized by the renderer; still readable at print size)
- after: audit 0 missing, check_layout 0 FAIL (9 WARN), slashcheck 0

## G3_Plot_coordinates
- [practice-level] warm4 box 3 "0.35 = 0.3 + ___" (decimals: none in G3, dc1 rule) -> "83 − 27" (56, subtract); guide warm-up rotate line and warm_guide strands updated
- [omission] exit: wide=True exits made exit 2 (plot (0, 3)) move to Extra Practice (sheet exit had 1 problem) -> exits not wide; both exits on page 5
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (floor grid walk across then up, rulers, colored axes, gridmap with this problem's points to plot)
- [support-card] warm4: added L["warm4_guides"] (7 × 6, x-coordinate of (3, 5), 83 − 27, round 682) with tools and support, attached to the boxes
- [math] crosses checked on the pictures (Tiny's cross at (3, 4), P at (1, 4)); all answers rechecked -> correct
- after: audit 0 missing, check_layout 0 FAIL (7 WARN), slashcheck 0

## G3_Subtract_two_4_digit_numbers_more_than_one_exchange
- [repeat] warm4 box 3 "4,526 − 1,314" was today's skill (4-digit subtraction, the G4 standard) -> "58 + 36" (94, add); guide warm-up line, warm_guide point and tier2 updated
- [repeat] You Do ★★★ True/False lines "3,402 − 1,319" and "5,000 − 1,745" were I Do 2 and I Do 3 -> "4,301 − 1,276 = 3,135" (False, 3,025) and "6,000 − 2,358 = 3,642" (True); notes and tools updated
- [repeat] You Do ★ "5,435 − 2,136" was choice b) of We Do 2 -> "6,254 − 3,178" (3,076, 2 exchanges), counter chart redrawn; notes updated
- [picture-mismatch] I Do 1 and You Do ★ counter charts: the 5 tens counters ran past the Tens cell into the Ones cell (cw too small for 5 a row) -> wider cells (cw 128 / 140)
- [omission] exit: wide=True exits made exit 2 (1,702 − 928) move to Extra Practice -> exits not wide; both on page 5
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (place value counters with exchanges, column method in steps, bar model for the jug)
- [support-card] warm4: added L["warm4_guides"] (8 × 4, hundreds in 1 thousand, 58 + 36, square perimeter) with tools and support, attached to the boxes
- [math] all differences recomputed (221, 1,937, 2,083, 3,255, 2,533, 4,179, 8, 4,919, 6,714, 3,076, 3,239, 4,744, 360, 984, T/F/T, 2,889, 774) -> correct
- after: audit 0 missing, check_layout 0 FAIL (5 WARN), slashcheck 0

## G3_Use_factor_pairs
- [repeat] warm4 box 1 "6 × 7 = 42" was the I Do 1 fact (7 × 6 = 42) -> "4 × 9" (36)
- [repeat] exit 2 "3 × ___ = 27" repeated the check (9 × 3 = 27) -> "3 × ___ = 21" (7); guide exit line and note updated
- [omission] exit: wide=True exits (and then a long 2-line chain) made exit 2 move to Extra Practice -> exits not wide, exit 2 on one line, exit 1 as "Find 8 × 6. Split 6 into 3 × 2." with "8 × 3 = ___" / "___ × 2 = ___"; both exits on page 5
- [tools-preload] I Do 2, We Do 2-4, You Do ★★ 16 × 5, crayons, Mo, b, exit 1 had no tools -> factorpairs 16 / 18 / 8, arrays (13 × 6, 8 × 10, 6 × 6, 12 × 3, 8 × 6), equal groups 8 × 15, number cards, multchart
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards (counter arrays split by a pencil, factor rainbow, factor cards in any order)
- [support-card] warm4: added L["warm4_guides"] (4 × 9, factor pair of 12, 2 × 3 × 4, 46 + 38) with tools and support, attached to the boxes
- [math] all chains rechecked (42, 48, 84, 24, 78, False 126, 48, 63, 84, 6/45, 80, 70/8, 120, 36, b = 3, 48, 7/24) -> correct
- after: audit 0 missing, check_layout 0 FAIL (7 WARN), slashcheck 0

## Needs shared fix
- player/tools.js coins tool: from Grade 3 the Money tool labels coins as riyal decimals ("0.25", "QR 1.25"), and lessons.coins_svg / lessons.money with grade="Grade 3" draw "0.25" / "QR 0.75". Under the 27 Nov dc1 rule (no decimals in G3) these should read "25 dh" / "QR 1 and 25 dh" for Grade 3 (worked around in the defs by calling coins_svg without grade; the coins tool pre-loads in G3_Compare_and_order_mixed_numbers and G3_Order_numbers_to_10000 warm-ups will still show decimals until the tool is changed).
- render_sheet_weasy exit plan: `wide=True` exits (and some 2-line exits) push exit 2 silently onto Extra Practice (5 of my 10 lessons). Fixed per lesson; an audit flag "exit moved to Extra" would catch the rest.
- render_sheet2 ignores the `big` key on a You Do problem in the custom-CCSS (_cc_b3) defs: "Solve in columns." printed with no numbers (fixed in G3_Solve_addition... by a work line); other defs using `big=` may have the same blank cell.

COUNTS reviewed=10 found=55 fixed=53 by type: support-card=20, repeat=10, omission=5, practice-level=5, money=2, tools-preload=3, other=3, unanswerable=1, layout-overflow=1, picture-mismatch=1, teacher-notes=1, wording-sped-ell=1, layout-fill=2 (not fixed), math=0, fraction-slash=0
