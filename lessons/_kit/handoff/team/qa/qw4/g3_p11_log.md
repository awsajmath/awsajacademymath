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
