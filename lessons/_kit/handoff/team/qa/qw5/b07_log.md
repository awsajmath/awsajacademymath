# QA wave 3 (qw5), batch b07 (G4), restart 27 Nov

## G4_Short_division
- [practice-level] warm4 box 3: "213 × 3" (3-digit × 1-digit, G4) -> "6 × 40" (240, G3 multiply by a multiple of 10)
- [teacher-notes] 13 notes had steps as one "1. ... 2. ..." string that the player split wrongly ("7 ÷ 2 = 3 r", "2. Small 1 before 4") -> steps as lists (fixed the garbled ones: ido 3, youdo 1, 2, 4, Noor)
- [wording-sped-ell] youdo[0] "Work out 648 ÷ 2"; exit[1] "Work out 552 ÷ 6. What do you write in the hundreds place?" (2 questions) -> "Find ...", "Find 552 ÷ 6. Write the digit in the hundreds place."
- [support] support cards on 20 problems + 4 warm4_guides (also set as warm4[i]["guide"], which render_site.py reads)
- [tools] every problem now has tools pre-loaded (column ÷ short layout with a/b, pvchart digits, equal groups, share bar model, multchart); before: none
- answers all recomputed (23, 371, 104, 321, 126, 74, 238, 324, 26, 121, 168, 103, 104 x3, 206, 29, 59, 92): correct. CCSS hidden-divisor item present (exit). No fractions, money QR.

## G4_Solve_problems_with_multiplication
- [practice-level] warm4 box 3: "1,470 + 299" (4-digit addition, G4) -> "470 + 299" (769, G3 3-digit addition)
- [tools] prereq A tool {"k": "pvchart", "n": 3500} ("n" is not a pvchart field) -> digits 35 on Th H T O; prereq C and both exit problems had no tools -> added; every problem's tools now pre-loaded (column, equal-group bar models, number line jump back / on for × 99 and × 101, compare bars, arrays)
- [teacher-notes] 10 You Do notes had steps as one "1. ... 2. ..." string -> lists
- [wording-sped-ell] 11 prompts "Work out ..." (youdo[0] two commands "Work out 41 × 100. Then use it to work out 41 × 99.") -> "Find ...", "Find 41 × 99. Use 41 × 100 first."
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (17,964; 3,663; 2,736; 2,277; 4,343; 1,452; QR 1,340; 4,059; 3,168; 670; 20,979; 1,880; 416; 4,455 false; 5,289 / 4,488 / 801; 5,049; 40,936): correct. No CCSS gaps listed. Money QR.

## G4_Square_numbers
- [repeat] wedo[2] "Tiny says 6² = 12" was the same item as exit[1] "Find 6². Tiny says 12" -> wedo[2] "Tiny says 4² = 8" (False, 16); youdo[4] row "4² = 16" -> "1² = 1" so 4² is not repeated; note, route and watch lines updated
- [wording-sped-ell] youdo[6] "50 tiles are down" (idiom) -> "50 tiles are already on the garden" (note too)
- [tools] exit problems had no tools -> arrays; every problem's tools pre-loaded (arrays with its own size, multiplication chart column, grid 9 by 9, part-whole bar 81 / 50)
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- [practice-level] warm-up checked: 6 × 8, quarts to pints, perimeter 5 by 3, round 4,637: no change
- answers all recomputed (36, 9, 16, 9, 25, 16 and 25, 16, 25, 4 / 49, 16 / 25, 64, T F T, 30 no, 81 / 31, 4 × 4, 5 × 5 = 5², 36): correct. No fractions, no money.

## G4_Subtract_decimals_with_the_same_number_of_decimal_places
- [layout-overflow] check B "1 tenth = [ ] hundredths": answer line 60 mm in a 54 mm cell (check_layout FAIL) -> "1 tenth =" on its own line, then "[ ] hundredths" -> 0 FAIL
- [practice-level] warm4 box 4: "4,325 − 1,618" (4-digit subtraction, G4) -> "425 − 168" (257, G3)
- [repeat] warm4 box 2: "0.6 + 0.7" (adding decimals, the step this lesson builds on, and above G3) -> "3 kg = ___ g" (3,000, mass); strand list updated
- [tools] tools had wrong fields: pvchart {"value": n} (no such field), column a/b as floats (5.00 -> "5.0"), {"k": "money"} (key is "coins") -> every problem re-loaded: column with string numbers, pvchart digits with O t h columns, decimal grid, coins with the price, compare bar model
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (10, 10, 3.3, 2.23, 2.15, 4.7, 9.27, QR 2.64, 3.8, 2.44, 5.4, 0.3, 3.57, 8.39, T F T, 2.37 / 8.87, 3.7, 5.25, QR 2.75): correct. Money QR. No fractions.

## G4_Subtract_fractions
- [practice-level] warm4 box 2: "1/4 + 1/8" (adding unlike fractions: G5 operation and the sibling of today's skill) -> "Round 2,486 to the nearest 10" (2,490); strand lists updated
- [practice-level] warm4 box 4: "5,060 − 2,345" (4-digit, G4) -> "506 − 245" (261, G3)
- [repeat] youdo[0] "5/6 − 1/2" was the same calculation as wedo[3] (Tiny 5/6 − 1/2) -> "5/6 − 2/3" (2/3 = 4/6; 1/6), note rebuilt
- [tools] every problem's tools pre-loaded (fraction bar in the common denominator with the first fraction shaded, fraction lines with both denominators and marks, equal groups / multchart for 15 ÷ 5)
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- [omission] no Extra Practice sheet: everything fits on 5 pages, and the renderer only makes Extra Practice from problems that overflow -> not fixed: renderer behavior (see Needs shared fix)
- answers all recomputed (4/10, 6/8, 3, 3/8, 6/15, 5/10, 3/6, 5/8, 3/12, 2/6 (No), 1/6, 1/8, 5/10, 13/20, False 11/21, three cards = 3/8, 1/9 km, 4/12, 2/6, 5/10): correct. All fractions on the sheet are stacked.

## G4_Subtract_whole_numbers_more_than_four_digits
- [practice-level] warm4 box 2: "38,724 + 15,368" (5-digit addition, G4) -> "472 + 365" (837, G3); strand names updated
- [tools] youdo[4] and both exit problems had no tools -> added; every problem's tools pre-loaded (column with its numbers, pvchart with the first number, part-whole / compare bar models, open number lines counting on to 10,000)
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (3,921; 10; 4; 23,381; 28,260; 26,207; 1,675; 34,187 False; QR 19,058; 3,273; 35,211; 27,808; 33,841; 117,215; a and c; 4,857; 19,415 / 75,305; 19,676 False; 34,148; 6,544); Amir's and Rosie's wrong answers match the smaller-from-larger error. CCSS NBT Q6 item 4,214 − 2,539 present. Money QR.

## G4_Translation_with_coordinates
- [repeat] warm4 box 2: "Write the coordinates of the point 6 across and 2 up" (plotting coordinates: what this lesson builds on, and the check's job) -> "3 m = ___ cm" (300, length); strand list and warm tier 2 updated
- [practice-level] warm4 box 4: "2,406 × 3" (4-digit × 1-digit, G4) -> "23 × 4" (92, 2-digit × 1-digit)
- [tools] prereq B, youdo[4] and both exit problems had no tools -> added; every problem's tools pre-loaded (grid map with the start point, the route and the end point as goal, coordinate grid with the shape's vertices, x and y number lines for (15, 20))
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- [omission] no Extra Practice sheet (everything fits on 5 pages) -> not fixed: renderer only makes Extra Practice from overflow (Needs shared fix)
- answers all recomputed ((4, 3), slide, 4, (5, 4), (10, 8), rectangle (4, 6) (7, 6) (7, 8) (4, 8), (8, 4), (6, 4), False (7, 2), (3, 7), (5, 3), (6, 5), triangle (5, 2) (7, 2) (5, 5), b) (2, 8), (25, 15), 4 right 2 up, (5, 5) (9, 5) (9, 8) (5, 8), x / (8, 8), (7, 7), (5, 1)); all images fit their grids.

## G4_Two_way_tables
- [repeat] youdo[4] "Find a and b" used the same SPORT table and answers (13; 20) as exit[1] (both also on Extra Practice) -> new Cat / Dog table (a = 26 − 10 = 16, b = 11 + 16 = 27); note updated
- [picture-mismatch] wedo[3] "Complete the table" (TRIP with gaps) was the full TRIP table shown in wedo[0] on the same page, so the picture gave the answers away -> new Bus / Walk table (boys walk 8, girls bus 15, walk total 19); note updated
- [practice-level] warm4 box 4: "2,450 + 1,375" (4-digit, G4) -> "450 + 375" (825, G3)
- [wording-sped-ell] warm4 box 3 "180 − 95" labeled Angles with no angle -> "180° − 95° =" (85°)
- [tools] tools were generic ({"k": "grid", "cols": 3, "rows": 3}, number line 60 to 100 with no marks) -> every problem's tools pre-loaded: datatable with the problem's own table, cell highlighted, "?" cells with answers; part-whole / compare bars with its numbers
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (9, 34, 19, 11, 6, 19, 12, 13 / 28, False, 8 / 15 / 19, 29, 38, 9, 24, 16 / 27, 13, clues table 20 / 12 / 7 / 13 / 21, 36 / 2, 18, 13 / 20): correct; every table's rows and columns add up.

## G4_Understand_and_use_degrees
- [practice-level] warm4 box 2: "Write 0.7 as a percentage" (percentages are not taught before G5/G6) -> "How many seconds are in 2 minutes?" (120, time); strand list and tier 2 updated
- [practice-level] warm4 box 4: "2,456 + 3,875" (4-digit, G4) -> "456 + 375" (831, G3)
- [repeat] youdo[1] "three-quarter turn = ___°" repeated ido[2] -> "The minute hand turns from 12 to 9. How many degrees?" (270°); note rebuilt
- [repeat] exit[1] "A full turn = ___°, a quarter turn = ___°" repeated ido[0] / youdo[0] -> "Sara faces north. Sara turns clockwise to face west. How many degrees?" (270°, compass); note and guide Exit line updated
- [layout-fill] check C: the 3 angles were drawn tiny (2 per row in a narrow cell) -> one row of 3 (cols=3), now readable
- [tools] tools were generic ({"k": "turns", "start": "up"} on 6 problems, protractor 180 for a full turn, clock without the turn) -> every problem pre-loaded: turns with the turn size, direction and compass words, clock from 12:00 to the end time, angle maker at each angle's degrees
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (quarter clockwise, 180, C, 360°, 90°, 270°, 180°, east, 90°, c) 135°, 90° / 180°, 270°, west, acute right obtuse obtuse, 180°, T F T, 270° three-quarter, False full, 89 acute 91 obtuse 174 obtuse 90 right, 270°): correct. CCSS classify-by-degrees item present (exit).

## G4_Understand_negative_numbers
- [repeat] exit[0] "Read the temperature" (−3 °C) was the same thermometer as ido[0] -> −5 °C
- [repeat] exit[1] "Which is colder, −2 °C or −5 °C?" was the same pair as ido[2] -> −1 °C or −6 °C (−6 °C); notes and guide Exit line updated
- [practice-level] warm4 box 2: "Round 6.47 to 1 decimal place" (G5 skill) -> "Round 6.47 to the nearest whole number" (6)
- [practice-level] warm4 box 3: "5,000 − 1,250" (4-digit, G4) -> "500 − 125" (375, G3)
- [tools] every problem's number line now marks its own temperatures / numbers with the problem's jumps (prereq C had none: counters 23)
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (0, 6 °C, 0, −3 °C, −1 −3 −5, B −5 °C, −7 °C, −2 −6, False −1, −8 °C, −4 °C, −3, −1 −2, −6 and −12, −5 −1 3, −2 °C, 7, False −1, −5 °C, −6 °C): correct.

## G4_Use_fractions_as_operators
- [repeat] warm4 box 2: "3/5 of 20" (fraction of an amount = today's skill) -> "Round 3,482 to the nearest 100" (3,500); guide Warm-up rotate line and tier 2 updated
- [practice-level] warm4 box 4: "4,000 − 1,265" (4-digit, G4) -> "400 − 165" (235, G3)
- [repeat] exit[0] "2/3 of 6 and 6 × 2/3" repeated ido[1]; exit[1] "3/4 of 24" repeated youdo[2] (both also on Extra Practice) -> "3/5 of 10 and 10 × 3/5" (6, 6, same) and "4/5 of 25" (20); notes and guide Exit updated
- [teacher-notes] 10 notes had steps as one "1. ... 2. ..." string -> lists
- [tools] Teddy / Annie had no tools -> added; every problem's tools pre-loaded (share bar model with total, groups and answer; equal groups; fraction bars and mixed-number tool with its own fractions; jug at 300 of 750 ml)
- [support] support cards on 19 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (4, 2, 6/5, 2 / 2, 4 / 4, 3 / 3, 9 / 9, 7/5 = 1 2/5, 300 ml, 5 / 5, 10 / 10, 18, three cards = 6, T F T, c), both 18, 45 boxes, 6 / 6, 20): correct. All fractions on the sheet stacked; warm-up slide text in words.

## Needs shared fix
- render_site.py (warm-up guide panels, line ~131) reads each warm-up box's note from L["warm4"][i]["guide"], not from L["warm4_guides"]: the briefs' warm4_guides are never shown. Defs in b07 set both; proposed: render_site.py uses L.get("warm4_guides", [])[i] when warm4[i] has no "guide" (player session pl1).
- render_sheet_weasy.py (render, ~line 621): Extra Practice is only built from problems that overflow the page cap, so a lesson whose sheet fits in 5 pages gets no Extra Practice at all (G4_Subtract_fractions, G4_Translation_with_coordinates). Proposed: if nothing moved, still build extra.pdf from a lesson's L["extra"] list (or repeat the ★★/★★★ You Do with new numbers), or accept "no Extra Practice" when nothing overflows.
- Player: teacher-note steps given as ONE string "1. ... 2. ..." are split wrongly in the guide panel (e.g. "7 ÷ 2 = 3 r", "2. Small 1 before 4") wherever a step itself contains ". " or a number; fixed in b07 defs by using lists. Other defs using the string form (e.g. yb21-era G4 lessons) likely show the same split.

COUNTS reviewed=11 found=58 fixed=56 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=4, teacher-notes=3, omission=2 (not fixed: renderer), fraction-slash=0, money=0, layout-overflow=1, layout-fill=1, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=11, other=0, practice-level=13, tools=11, support=11 (219 support cards + 44 warm4_guides)
