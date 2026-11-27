# QA wave qw5, batch b06 (G4), restart 27 Nov

## G4_Prime_numbers
- [math] wedo[2] answer: 777 is a multiple of 3 only; 7 is also right (7 × 111) -> answer accepts 3 or 7
- [wording-sped-ell] "Ring" (wedo[1], youdo[5], notes) -> "Circle"; "How do you know?" (wedo[2]) -> "Explain why."; Mo "Do you agree?" -> "Circle Agree or Disagree."; "List the factors" (check B, C) -> "Write the factors"; exit[0] "Is 15 prime? List its factors." and youdo[3] -> "Write the factors of 15. Is 15 prime?"; exit[1] -> "Circle the only even prime number."
- [teacher-notes] steps written as one "1. .. 2. .." string were split at every full stop in the player ("1 ×", "2. 5 ×") -> rendered as a numbered list (def-side _steps_ol)
- [practice-level] warm4 box 3: 5,207 + 2,946 (G4) -> 527 + 346 = 873; box 2: 3,600 ÷ 100 -> "3,600 = ___ hundreds" (36)
- [support] support cards on 20 problems (check, I Do, We Do, You Do, exit; Extra Practice items covered) + 4 warm-up notes (warm4_guides, also set on each warm4 box so the sheet view shows them); tools preloaded (counters/array per factor pair, hundred square windows, column ÷ for 126/175/777, multchart)
- [tools] no problem had a Tools row -> every problem now has tools with its own numbers
- answers recomputed: primes to 20, 51 to 80 (53, 59, 61, 67, 71, 73, 79), 17 and 23, Teddy 37, Kim 23, table rows: correct. No CCSS gaps listed. No slash fractions.

## G4_Read_and_interpret_line_graphs
- [unanswerable] heart rate graph (lines every 10) asked for 61, 77, 82, 102, 98 and the sunflower (lines every 5) for 72, 79; temperatures 26, 11 on a 5s scale: exact answers could not be read -> data on grid lines: heart 60, 70, 75, 85, 100, 110 ... 95 with a line every 5; sunflower 0, 15, 35, 60, 70, 80, 85; Doha 20, 20, 25, 30, 35, 35, London 5, 5, 10, 10, 15, 15. All answers, statements (week 5 to 6 grows 5 cm; Doha 35 °C in June; "both lines go up every month" now False), notes and exit (100 − 95 = 5) updated
- [picture-mismatch] check C graph showed the dashed answer lines (gave 60 away) and was unreadable at check size -> simple 4-point graph, no read lines
- [unanswerable] youdo[2] "fewest car sales" had no graph (it printed alone in Extra Practice) -> cars graph added
- [omission] We Do 3 (Tiny) and We Do 4 (circle all that are true) were "slides only" (not on any paper) -> wide graphs made smaller; all items now on the sheet or Extra Practice
- [layout-fill] You Do 1 graph bigger (k 7); half-width line graphs still print small (renderer caps their height) -> see Needs shared fix
- [wording-sped-ell] Tiny / exit 2 "Explain." -> "Circle Yes or No. Explain why."; "Which month had the fewest...? Circle one." -> "Circle the month with the fewest car sales."; "In how many months ...?" -> "Count the months when ..."
- [practice-level] warm4 box 1: 9,000 ÷ 2 -> 72 ÷ 8 = 9; box 3: 2,936 − 1,935 -> 642 − 318 = 324
- [support] support cards on 19 problems + 4 warm-up notes (warm4_guides + each box's guide); [tools] generic ruler rows replaced: data table of each graph's values, compare bar models with both readings, number lines around the estimate, column method
- answers recomputed: 1,500; about 80; 10; 20; No (70); a b d; 80; 3,000; Jan; 15; 3 months; F T F; about 75; 7,000; 5: correct. No CCSS gaps listed.

## G4_Read_and_interpret_tables
- [picture-mismatch] I Do 1 pool table showed Friday = 62, the answer to I Do 2 on the same page -> Friday hidden ("?") in I Do 1 too
- [wording-sped-ell] 12 prompts began "How many ...?" / "Who won ...?" / "Which sport ...?" (no command verb) -> "Find how many ...", "Circle the winner ...", "Circle the most popular sport."; Tiny item "Explain." -> "Write the winner."
- [spelling-style] check C note "carry 1 ten" (banned word) -> "Exchange 10 ones for 1 ten"
- [practice-level] warm4 box 4: 4,302 − 1,275 -> 604 − 275 = 329
- [tools] generic {"k": "grid"} / {"k": "column"} with no numbers, partwhole with no numbers, and "money" (not a tool key) -> data tables with each table's values (highlighted cells), compare / part-whole bar models with the problem's numbers, column method with the numbers, coins with QR 20
- [support] support cards on 20 problems + 4 warm-up notes (warm4_guides + each box's guide)
- answers recomputed (12, 18, 72, 37, 62, 8, Swimming 46, 58, Rami, 51, 17, Thursday, 16, 25, 4A and 4C, 5, QR 5, "more", 14, Rami): correct. No CCSS gaps listed.

## G4_Read_and_interpret_timetables
- [picture-mismatch] I Do 1 bus table ringed 13:03 (the answer) -> only the 12:30 start is ringed
- [unanswerable] You Do ★★★ "Ali takes the 09:10 train ..." had no timetable (svg=None) and printed apart from any table -> train timetable added
- [wording-sped-ell] 14 prompts were questions with no command verb ("When does it arrive ...?", "How long is the trip?", "Which is the latest bus ...?", "What lesson ...?") -> "Write the time it arrives ...", "Find how long the trip takes.", "Find the latest bus ...", "Write the lesson ..."; Tiny item "Explain." -> "Complete the sentence." (it has a sentence frame)
- [tools] generic numberline / grid rows -> data table of each timetable, clock with start and end times (its time line counts on); [support] support cards on 21 problems + 4 warm-up notes (warm4_guides + each box's guide)
- practice level: warm-up 7 × 6, perimeter, angle, 15:40 -> fine. Answers recomputed (60, 35, Break, 13:03, 14:20 / 14:35, 58, 08:30, 10:36, 1 h 6 min, False 4, 07:35, 07:05, 35, 07:12, 31, F/T, 1 h 21 min, 2, 14:20, 2 h 16 min): correct. No CCSS gaps listed.
- train timetables in half-width cells print small (renderer); left, see Needs shared fix

## G4_Read_and_plot_coordinates
- [fraction-slash] warm4 box 2 "3/8 + 2/8 =" drawn in an SVG (eqs) with a slash -> replaced (see practice-level)
- [practice-level] warm4 box 2: 3/8 + 2/8 (G4 skill) -> "1 whole = ___ eighths" (8); box 3: QR 2.50 + QR 1.25 (decimal money, G4) -> QR 25 + QR 50 = QR 75; box 4: round 4,567 to the nearest 100 -> round 567 (600); boxes are plain text now so the 4 boxes share a 2 x 2 grid (the SVG versions took full rows and squeezed the 8 × 7 calc cell to a FAIL)
- [layout-fill] You Do ★★★ rectangle: tiny grid beside a big empty work grid -> wide cell, big plot grid, no work grid (plotting, not calculating)
- [wording-sped-ell] check A "Where is the origin?" -> "Circle the origin."; Tiny item "Is Tiny right?" -> "+ Write Yes or No."
- [tools] gridmap rows kept as problem tools were replaced by coordgrid with each problem's points (plot: true where students plot); [support] support cards on 20 problems + 4 warm-up notes (warm4_guides + each box's guide)
- answers recomputed ((2, 4), A/(9, 4), (7, 4)/(9, 4), (2, 4)/(2, 8), D (2, 7), No (5, 4), A (1, 7) B (6, 9) C (8, 2), Q, (x, 5), (7, 8), D (1, 5), (2, 6), (6, 3)): correct. CCSS gap (label blank axes, 5.G.A.1) belongs to G5_The_first_quadrant; none listed for this id.
- half-width grids print small (renderer); left, see Needs shared fix

## G4_Recognise_equivalent_fractions
- [fraction-slash] warm4 box 2 "1/4 = [ ]/8" (blank numerator, not stacked) -> replaced (see repeat)
- [repeat] warm4 box 2 practised today's skill (1/4 = 2/8 equivalence) -> "Circle the greater fraction: 1/3 or 1/5" with 2 bars (G3 compare)
- [practice-level] warm4 box 4: 84 ÷ 3 (G4) -> 56 ÷ 7 = 8
- [spelling-style] vocab "numerator / denominator = the top number / the bottom number" (fixed words: no top / bottom alone after G3) -> "how many parts / the parts in 1 whole"
- [wording-sped-ell] yes/no questions with no command verb (check C, I Do 2 and 3, We Do 2 to 4, You Do 2 to 5, exit 1) -> "... Circle Yes or No."; "List the common factors" -> "Write ..."; exit 2 "Which are equal to 5/7: ...? Circle them." -> "Circle the fractions equivalent to 5/7."; "Show how." -> "Write the missing numbers."
- [tools] no problem had tools -> fraction bars with each problem's fractions, fraction lines, multiplication chart columns; [support] support cards on 20 problems + 4 warm-up notes (warm4_guides + each box's guide)
- answers recomputed (3; 1, 2, 4; Yes; 6/8; Yes × 4; No × 4 / × 5; 4/6, 8/12; × 4 Yes; ÷ 4 Yes; No × 6 / × 5; 2/4, 4/8; 2/6; × 5 Yes; × 2 / × 3 No; ÷ 3 Yes; 4/32, 100/800, 5/40; both 4/5; 18/24, 81/108, 3/4; × 4 Yes; 10/14, 50/70): correct. No CCSS gaps listed.

## G4_Reflection_in_horizontal_and_vertical_lines
- reviewed: every image recomputed (A′ (8, 6); triangle (9, 2), (7, 2), (7, 5); rectangle (2, 3), (5, 3), (5, 1), (2, 1); A is the flip; L shape; (2, 3), (6, 3), (2, 1); True; (7, 3); (9, 3), (7, 3), (7, 7), (9, 7); (4, 3), (6, 3), (6, 1), (4, 1); (8, 3); (3, 3), (7, 3), (5, 1); (7, 2) with 2 vertices on the line; x = 5; 4 and 9; exit 3 squares right, y-coordinate): correct; pictures match; wording uses command verbs; warm-up is not today's skill and is at practice level (8 × 9, translate, right angle, rounding)
- [tools] 8 problems had an empty coordinate grid (CG([])) and 3 had none -> every problem: coordgrid with the shape's vertices, plus a second coordgrid with the image vertices to plot (plot: true)
- [support] support cards on 20 problems (fold and pin / mirror; count squares to the line) + 4 warm-up notes (warm4_guides + each box's guide)
- No CCSS gaps listed. No fractions.

## G4_Roman_numerals_to_1000
- [repeat] exit 1 "Write 974" repeated I Do 2 (974) -> 683 (DCLXXXIII); exit 2 "CD, DC" repeated I Do 1 -> DCX = 610, CDX = 410; You Do TF "CD = 400" repeated I Do 1 -> "CDL = 450" (True); notes and Guide D exits updated
- [practice-level] warm4 box 1: 7 × 12 -> 7 × 8 = 56; box 4: 3,708 − 1,495 -> 605 − 287 = 318
- [omission] We Do had 3 problems (rule: 4) -> added We Do 4 "Write 456 in Roman numerals" (CD, L, VI: CDLVI) with notes, support and tools
- [wording-sped-ell] "What is XV? Circle." / "What is IX? Circle." -> "Circle the number for XV / IX."; "Which is 444? Circle." -> "Circle 444 in Roman numerals."; warm "A right angle is ? degrees. Circle." -> "Circle the size of a right angle."; book problem "How many pages are left?" -> "Find the pages left."
- [tools] generic pvchart rows (no number) -> Roman numeral key table, place value chart with each problem's number, part-whole with its parts, column method for 465 − 150 (the "roman" builder tool is not built yet, so not used); [support] support cards on 19 problems + 4 warm-up notes (warm4_guides + each box's guide)
- answers recomputed (15, 300 + 40 + 6, 9, 600 / 400, CMLXXIV, 250 / 90, CCXXXVIII, False XCIX, 40 / 60, CCC / D, 700 / 900, CDXLIV, T T F, <, 315, 10 / 40, DCLXXXIII, 610 / 410): correct. No CCSS code, no gaps listed.

## G4_Round_to_1_decimal_place
- [repeat] warm4 box 2 "Round 4.7 to the nearest whole number" was the same item as check C -> "Round 8.3 ..." (8); exit 2 "Round 10.65" repeated We Do 4 -> "Round 8.45" (8.5); notes and Guide D exits updated
- [practice-level] warm4 box 3: 2,413 × 21 (4-digit × 2-digit) -> 34 × 6 = 204
- [wording-sped-ell] check B "Circle it." for a Yes / No -> "Circle Yes or No."
- [tools] number lines kept but now set per problem with the number marked; added place value chart (O, t, h) and decimal grid with the number; 3,086.157 chart with Th to th columns; [support] support cards on 20 problems + 4 warm-up notes (warm4_guides + each box's guide)
- answers recomputed (4.15, Yes, 5, 3.7, 3.5, 7.0, 5.6, 3.8, False 34.0, 10.7, 2.3, 8.6, 4.3 / 7.9, 2.45 2.54 2.49, 3,086.2, 1.7 L, 4.25 and 4.34, False 10.0, 6.5, 8.5): correct. CCSS test item (3,086.157 to the nearest tenth) present.
- check A number line prints small (check cells cap pictures at 22 mm; renderer), see Needs shared fix

## G4_Round_to_nearest_10_100_or_1000
- [omission] the 3 I Do problems had no answer boxes (students "write it with me") -> boxes added (nearest 10 / 100 / 1,000 lines for 62 and 2,755; one box for 3,500); now 5 pages + 2 Extra Practice
- [wording-sped-ell] check B and C put the instruction under the numbers -> "Count in 100s." / "Find halfway." first
- [tools] number lines now carry labels at both multiples and halfway, plus a place value chart with each number; the 3-place items get one number line per place; [support] support cards on 20 problems + 4 warm-up notes (warm4_guides + each box's guide)
- practice level: warm-up 7 × 8, value of a digit, compare, 346 + 278 -> fine. Answers recomputed (730, 800, 750, 60 / 100, 2,760 / 2,800 / 3,000, 4,000, 6,100, 653 645 648, False 5,000, 547,640 / 547,600 / 548,000, 70, 1,600, 9,870 / 9,900 / 10,000, 5,430 5,380 5,425, 21,000, 36,000, True 0, 365 and 374, 4,370 / 4,400 / 4,000, 9,000): correct. CCSS test item (one 6-digit number to several places) present.

## G4_Round_to_the_nearest_whole_number
- [repeat] check C "Is 12.3 closer to 12 or 13?" repeated I Do 1 (12.3) -> 9.2 (9 or 10); exit 2 "Round 3.28" repeated We Do 4 -> "Round 5.38 ... Complete the sentence." (5; less than 5.5); notes and Guide D checks / exits updated
- [practice-level] warm4 box 2: 4,000 × 30 = 120,000 -> 40 × 3 = 120
- [wording-sped-ell] check C "Circle it." -> "Circle the number."; exit 2 "Explain." -> "Complete the sentence." (it has a sentence frame)
- [tools] number lines set per problem (whole numbers and halfway labeled, the number marked), place value chart and decimal grid with each number; [support] support cards on 20 problems + 4 warm-up notes (warm4_guides + each box's guide)
- answers recomputed (40, 4.3, 9, 12, 8, 9, 5, 7, False 5, 3, 2, 16, 4 / 10, 7.5 and 8.4, 3,086, QR 13, 5.5 and 6.4, False 10, 6 / 7, 5 / 5.5): correct. CCSS test item (3,086.157 to the nearest whole number) present.

## G4_Round_within_1000000
- [repeat] warm4 box 1 "Round 65,124 to the nearest 10,000" and box 2 "Round 4,350 to the nearest 100" practised today's skill (rounding) -> "3 kg = ___ g" (3,000) and 245 + 368 = 613; strands, warm tools note updated
- [repeat] exit 1 "Round 547,639" repeated We Do 2 -> 362,815 (400,000; 360,000); note and Guide D exits updated
- [wording-sped-ell] check C "What is halfway ...?" -> "Find halfway ..."; We Do 3 "Which is ...? Circle." -> "Round 82,519 to the nearest 1,000. Circle the answer."; You Do 5 -> "Circle the number that rounds to ..."; eggs "How many boxes? Explain." -> "Find how many boxes it needs."
- [tools] lesson tool key "rounding" does not exist -> "compare"; number lines now labeled with both multiples and halfway and the number marked, one per place for the 4-place items; [support] support cards on 20 problems + 4 warm-up notes (warm4_guides + each box's guide)
- answers recomputed (20,000, 500,000, 25,000, 400,000, 400,000, 700,000, 547,600 / 548,000 / 550,000 / 500,000, 83,000, False 9 boxes, 200,000, 60,000 / 190,000, 600,000 / 500,000, 432,400 / 432,000 / 430,000 / 400,000, 275,600, True / False, 550,000 and 649,999, 96 / 108 / 9, 400,000 / 360,000, 765,000): correct. CCSS NBT Q5 item (one 6-digit number to 4 places) present as a 4-line frame (We Do 2, You Do 4).

## Needs shared fix
- render_site.py: L["warm4_guides"] is not read anywhere; the sheet view reads each warm4 box's own `guide` (render_site.py `gp[f'warm-{i}']` uses `w.get('guide')`). b06 defs set both. Proposed: read L["warm4_guides"][i] when a box has no guide.
- render_sheet2.py `_num_space` / half-width cells: pictures in half-width You Do / Extra cells (line graphs, timetables, coordinate grids) print at about 40 mm, much smaller than the cell, and check cells cap pictures at 22 mm (hmax=22), so a check graph or number line is hard to read for SPED. Proposed: let half-cell pictures grow into the free height of the cell (fill rule), and allow a check picture up to the row height.
- render_site.py drops problems as "slides only (Extra Practice PDF full)" without any check_layout FAIL or WARN (seen on line graphs We Do 3 and 4 before the fix). Proposed: check_layout should FAIL (or at least WARN) when a problem is on no paper.
- player (guide panel): a steps string written "1. ... 2. ..." is split at every full stop ("1 ×", "2. 5 ×"); b06 defs turn them into lists (def-side). Proposed: the shared helper (lessons._gd) could turn numbered step strings into <ol> for every lesson.
- tool "roman" (Roman numeral builder) is in the fixed tool list but not built (no player code), so Roman numerals lesson does not use it.
- unrelated, seen while rendering: defs/g4_subtract_fractions.py fails to import (NameError: name 'conv' is not defined), so that lesson is skipped by render_site.py.

COUNTS reviewed=12 found=42 fixed=42 by type: math=1, picture-mismatch=3, count-mismatch=0, unanswerable=3, wording-sped-ell=11, teacher-notes=1, omission=3, fraction-slash=2, money=0, layout-overflow=0, layout-fill=2, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=2, repeat=6, other=0, practice-level=8 (lessons; 13 items), support=12 (lessons; 237 problems + 48 warm-up notes), tools=12 (lessons)
