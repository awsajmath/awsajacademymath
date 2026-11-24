# QA2 log: independent review of new-design G3, G4, G5 lessons (24 Nov)

Scope: every lesson with `warm4` and `student_intro` in grades 3 to 5 that is NOT in `year/yb*.txt`: 23 lessons (G3 3, G4 10, G5 10).
Method: for each lesson, build with `render_site.py`, render PNGs of sheet.pdf, extra.pdf and every slide, and view them all. Then work out every answer and check the picture/text match, SPED/ELL wording, teacher notes (with WHY), every section present, stacked fractions, Qatari money, overflow and fill, work grids, and the CCSS test types in `tests/gaps_by_lesson.md`. Fix errors in the lesson defs and rebuild.
Final checks (all 23 IDs): `audit.py`: "problems missing something: 0". `check_layout.py`: 0 FAIL (3 PASS, 20 WARN only).

## Totals

| Error type | Found |
|---|---|
| answer | 2 |
| picture-mismatch | 9 |
| count | 0 |
| unanswerable | 1 |
| sped-ell | 13 |
| teacher-notes | 24 |
| omission | 8 |
| fraction-slash | 14 |
| money | 4 |
| overflow | 39 |
| fill | 11 |
| work-area | 7 (one entry may cover several problems; about 30 problems now have work grids) |
| ccss-test-type | 16 |
| other | 26 |
| **Total** | **174** |
| Fixed | 168 (165 in lesson defs, plus 3 resolved by the 2 shared-file fixes below) |
| Not fixed | 6 (listed under "Open items") |

## Shared-file fixes made by QA2
1. `check_layout.py` `ref_box`: a multi-step problem sits in the `.mleft` column beside its work grid (render_sheet2 `mstep` cells, required by Tim's multi-step rule). The checker measured centering against the whole cell, so it failed "center" on every work-grid cell. It now centers against `.mleft`, the same way it treats `.pwork`. This removed about 40 false FAILs in 7 of these lessons (also seen on G2_Hundreds_tens_and_ones).
2. `render_sheet2.py` sheet title: the header printed `L["title"]` without `stack_fracs`, so "1/10" in the G5_Compare_digit_values pacing title printed with a slash. The title is now stacked, like every other sheet block and the slide header.

## Open items (shared renderer files, not changed)
- **Exit slide (render_html exit_body):** when an exit problem has a picture or a work frame, the answer line prints below the exit box, over the "Then tick: I can do this / I need more practice" line. Seen in G4 Angles, G4 Points, G3 Properties, G4 Place value and G5 Area.
- **Slides:** a picture given in `work=` does not show. Answer choices can show as run-together text. The G5 Divide slide 8 check line is cut off at the bottom because the bar picture stretches to full width.
- **Small pictures:** some pictures print small in tall cells (G5 Classify family tree, G4 angle diagrams, warm-up pictures). check_layout "space" WARNs only.
- **Page cap:** a ★★★ You Do moved to Extra Practice in G4 Length and weight (Hamad) and G4 Line plots (You Do 8). The second exit moved to Extra Practice in G4 Place value (5-page cap).
- **Not in this scope:** slash fractions with blanks ("___/6") still print as slash text in g4_add_fractions_with_total_greater_than_1, g4_add_fractions_within_1, g4_add_subtract_fractions_same_denominator and g4_add_to_a_mixed_number. The text converter does not stack a blank numerator.
- **Note for builders:** in these defs `work=` holds the answer frame. The flag that gives a multi-step work grid is `multistep=True`; `work=True` removes the answer box (render_sheet2 `_cell`) and breaks render_html.

## Findings and fixes per lesson


### G3_Build_a_line_plot_from_inch_measurements (g3-build-a-line-plot-from-inch-measurements)
- [overflow] check C / slide 4-5 : slide text "Circle the longer length: 2 1/4 inches or 2 3/4 inches." broke the mixed number 2 3/4 across lines (and the sheet's choice buttons were small) -> slide text is now "Circle the longer length."; the two lengths are drawn as stacked mixed numbers (2 1/4 in / or / 2 3/4 in) in a write-in picture, so they never wrap and show on slide and sheet
- [picture-mismatch] Learn "Say it" : stem "___ pencils are ___ inches long." but the Learn line plot named no object -> plot caption is now "Pencil lengths (inches)" so the stem matches the picture
- [sped-ell] check B slide : question "How many X marks are above 3?" -> "Find how many X marks are above 3."
- [fill] exit[0] : line plot drawn smaller (W=420) than every other plot -> default size
- [fill] youdo[5] (shells longer than 2) : plot shrank to half a cell on Extra Practice -> wide=True, full-width plot
- [work-area] youdo[7] (pencils in all + most common length) : auto work grid squeezed the plot and wrapped "1. [box] / pencils" (reading a plot, no calculation) -> multistep=False, full-width plot, frames on one line
- [teacher-notes] prereq A/B, ido 1-3, wedo 1-3, youdo 1-8 : Point lines only restated answers -> each Point now says WHY (starts at 0 so the end mark is the length; one X per object; 4 quarters per inch; most common = tallest column = most objects)
- answers all re-worked (every plot count, every ruler reading, warm-up 48, 3/8 < 5/8, 2,837, 35 minutes): all correct
- ccss-test-type: no gaps listed for this lesson

### G3_Properties_of_multiplication (g3-properties-of-multiplication-commutative-identity-and-distributive)
- [ccss-test-type] youdo[4] : OA test Q7 (distributive with parentheses, "do not work it out") missing -> replaced "[ ] × 1 = 23" (repeat of We Do 2) with "3 × (4 + 5) = 27. Complete. Do not multiply. (3 × 4) + (3 × 5) = [ ]" (27), full notes, array tool split 3 | 9 at 4
- [ccss-test-type] exit[0] : distributive never written with parentheses on the exit -> work is now "7 × 4 = (5 × 4) + (2 × 4) = [ ]" under the split array (28)
- [ccss-test-type] youdo[1] : identity test item is 65 × 1 -> "7 × 1" changed to "65 × 1 = [ ]" (65)
- [ccss-test-type] youdo[6] (7 × 8 from 5 × 8 and 2 × 8) : now shows "7 × 8 = (5 × 8) + (2 × 8)", multistep=True (work grid)
- [other] Learn rule : distributive written "6 × 4 = 5 × 4 + 1 × 4" -> "(5 × 4) + (1 × 4)"
- [overflow] slides 9, 12, 17, 22 (split arrays) : third answer line "7 × 6 = [ ]" ran off the bottom of the slide -> the two part products share one line (SPLIT3), ★★★ 9 × 6 prompt shortened to one line; all now fit
- [overflow] check C (sheet p1) : "7 = 5 + [ ]" answer line 56 mm in a 54 mm cell (check_layout FAIL) -> "Split 7. 5 + [ ] = 7"
- [fill] youdo[7] (9 × 6) : array drawn at r=9, tiny -> r=12, multistep=True like the other split problems; exit array r=12 -> r=16
- [overflow] youdo[4] (new) : "(3 × 4) + (3 / × 5)" broke inside the parentheses in a half cell -> wide=True, one line
- [teacher-notes] all Point lines : answers only -> WHY added (turning the array adds or removes no counters; 1 group keeps the number; the red line splits the rows, no counters lost, so 7 × 6 = (5 × 6) + (2 × 6))
- answers all re-worked: correct
- NOT FIXED (shared): check_layout still reports 9 "center" FAILs, all on the multi-step rows (problem left, work grid right: I Do 3, We Do 3, You Do 4, 7, 8). check_layout's ref_box() does not know the renderer's .mleft column and measures against the whole row, so every work-grid problem fails "center" (the same happened in improper fractions and line plot until those cells stopped being multi-step). The grids are what BUILD2 asks for, so I kept them. Fix belongs in check_layout.py (treat .mleft like .pwork).
- NOT FIXED (shared): exit slide (render_html exit_body) prints a problem's `work` frame below the exit cell, over the "Then tick" line, whenever the exit has a picture (also in the place value exit). It was like this before my edits.

### G3_Understand_improper_fractions (g3-understand-improper-fractions)
- [unanswerable] exit[0] : the blank was only "___" inside the prompt, with no answer box (work="") -> prompt "There are 4 quarters in 1 whole. Find the quarters in 3 wholes." with a "[ ] quarters" box
- [sped-ell] prompts that were questions -> command verbs: "How many thirds in 1 whole?" -> "Count the thirds in 1 whole."; "How many wholes?" (ido 1, youdo 2, youdo 6) -> "Find how many wholes."; "Where is 5/4?" -> "Find 5/4 on the double number line."; "Which fractions make this true?" -> "Circle the 2 fractions that make this true."; Dexter/Kim "it shows ... Who is right?" -> "the bars show ... Circle who is right."
- [fraction-slash] youdo[7] : answer boxes were 2 plain boxes for fractions -> students now circle the cards (write-in cards), no plain fraction boxes
- [fill] check B : no prompt and a tiny "4/4 = [ ] whole" -> "Complete." with a large 4/4 = [ ] and "whole" under it; check C : 4 tiny fractions on one line -> 2 rows at fs 40
- [overflow] warm-up 3 slide : slide text "Circle the greater fraction: 2/6 or 5/6." wrapped onto the "Fractions" label -> "Circle the greater fraction."; warm-up 4 slide text shortened (it ran into the "Multiply" label)
- [other] check B and C slides repeated the picture as text -> slide text "Complete." / "Count in quarters."
- [overflow] ido[2] teacher steps : "5/4 is 1 / 1/4" mixed number broke in the notes panel -> step reworded "Look up: 1 1/4 is the same point."
- [overflow] wedo[0] and exit[0] (check_layout num-size FAIL, digits 0.39 of box height in a long sentence) -> short frames "[ ] thirds" / "[ ] quarters", first clause moved to the prompt, multistep=False (they were auto-flagged as multi-step and lost their full-width picture)
- [teacher-notes] every Point (prereq, I Do, We Do, You Do, exit) : labels such as "★★ Shade past 1 whole." or "Count parts across wholes." -> WHY lines (4 quarters fill 1 bar so 8 quarters fill 2 bars; the denominator is the parts in ONE whole; 5/5 is improper because same as counts)
- answers all re-worked (12/4 = 3, 5/2, 9/4, 3 improper cards, 6/3/2, 8/3 and 12/5, 3/3 4/3 6/3 9/3, 5/3/2, 11/3 = 3 2/3, 13/6 and 17/6, 12/4, 5/5 and 7/4): correct
- ccss-test-type: no gaps listed for this lesson

### G4_Add_tenths_and_hundredths (g4-add-tenths-and-hundredths-rename-tenths-as-hundredths)
- [fraction-slash] check B and C slides : slide text "1/10 = ___/100", "3/10 + 4/10 = ___/10" showed "[ ]/100" with a slash -> slide text "Complete." / "Find the sum." (the picture shows the stacked sentence)
- [fraction-slash] youdo[2], youdo[5] teacher intro : "7/10 = ___/100", "3/10 + ___/100 = 52/100" showed "___/100" with a slash in the notes panel -> "Complete: 7 tenths = ___ hundredths." / "Find the missing number of hundredths."
- [fraction-slash] vocab "equivalent fractions" : meaning "3/10 = 30/100" showed as slash text in the player's key-word panel -> meaning "fractions with the same value" (the Learn picture shows 3/10 = 30/100 stacked)
- [overflow] Learn slide : rule + 2-sentence stem ran off the bottom -> rule "Rename the tenths: 1 tenth = 10 hundredths. Then add.", stem "___ tenths = ___ hundredths."
- [picture-mismatch] prereq A notes : said "Count the shaded squares: 23" but there is no grid -> notes rewritten (hundredths: denominator 100, 23 parts: numerator 23)
- [other] exit[0] : 5/10 + 7/100 = 57/100 repeated the You Do ★★★ result (3/10 + 2/10 + 7/100 = 57/100) -> 5/10 + 9/100 = 59/100 (notes, watch 14/110, guide Exit list updated)
- [fill] wedo[3] Tiny grid cell=20, small -> cell=26
- [teacher-notes] every Point : bare sums -> WHY (we only add parts of the same size; each tenth column is 10 hundredths; adding denominators makes a part size that is not in the picture)
- answers all re-worked: correct
- ccss-test-type: no gaps listed for this lesson

### G4_Place_value_10_times_and_one_tenth (g4-place-value-10-times-and-one-tenth-of-a-digit-s-value)
- [ccss-test-type] youdo[3] : NBT test Q2 (multiple choice: which number has a digit worth 10 times / one tenth of a digit in another number) missing -> replaced "5,000 is [ ] times 500" (repeat of I Do 1) with "Find the number with a 4 worth 10 times the 4 in 8,240. Circle it." 6,412 / 4,179 / 1,354 (6,412), chart of 8,240, full notes
- [ccss-test-type] exit : added "Find the number with a 5 worth one tenth of the 5 in 5,280. Circle it." 3,507 / 1,452 / 5,013 (3,507) in place of "one tenth of 5,000"; put it first so it prints on the exit ticket (the sheet's page cap moves the 2nd exit to Extra Practice)
- [overflow] warm-up 2 : round_line labels "46,000" and "47,000" were cut off at the picture edges -> local pad_svg() widens the viewBox (svg.py untouched)
- [overflow] warm-up 4 slide : slide text ran into the "Measurement" label -> "Find the perimeter."
- [overflow] exit "2 in 200" (check_layout num-size FAIL) : long sentence "The 2 in 200 is [ ] times the 2 in 20." -> prompt "Compare the 2 in 200 and the 2 in 20.", frame "200 is [ ] times 20."
- [teacher-notes] Points : "6,000 and 600.", "30, 300, 3,000.", "10 times." -> WHY (10 tens make 1 hundred, so one place left is 10 times; same digit, different place, different value)
- answers all re-worked (63, 46,000, 47,791, 26 cm, 400, 10 tens, 70, 10, 700, 10, 40 and 10, 6,000, 200, No/10, 800, 90, 6,000 and 600, 6,412, 10, 300 and 3,000, 10, No/10, 3,507, 10): correct

### Also seen (other people's lessons, not edited)
- Slash fractions with a blank ("___/6", "___/___") survive in slide text / notes in g4_add_fractions_with_total_greater_than_1, g4_add_fractions_within_1, g4_add_subtract_fractions_same_denominator, g4_add_to_a_mixed_number (FRAC_RE does not match "___/6").
- "You Do answers" and "Check answers" slides show no answers in the screenshots; teacher "tell" lines are labeled "Students say" in the panel (player/render, shared).



### G4_Angles_are_additive (g4-angles-are-additive-find-an-unknown-angle-in-a-decomposed-angle)
- [overflow] youdo[6] (3-part whole, sheet p4): "[ ] + [ ] + [ ] = [ ]" ran past the right cell edge -> work is now "30 + 30 + 30 = [ ]"
- [omission] exit (sheet p5): only exit 1 fit on the exit half page; exit 2 was moved to Extra Practice -> removed wide=True from both exits so they sit side by side; both are on the sheet now
- [picture-mismatch] exit[1]: the "15°" label sat on top of the ray (the part was too thin for the label) -> changed to a 30° part + ? (90 − 30 = 60); updated the answer, the note and the guide Exit line
- [fraction-slash] warm4[3] slide: "0.45 = ___/100" showed a slash fraction on the slide -> slide text is now "Complete." (the stacked picture carries the fraction)
- [other] warm4[1] slide: the slide text repeated the picture's equation -> slide text is now "Find the difference."
- [teacher-notes] prereq A/B/C, exit 1/2, youdo[5] Point gave only the answer ("55.", "70°.") -> rewrote them to say WHY (the parts do not overlap so they add; the whole minus the known part; a square corner is 90°)
- [other] youdo[7] (fan, a one-step add): the auto multi-step grid had a check_layout centering FAIL -> multistep=False (it is a single step); check_layout now PASS
- Checked: every angle drawn to scale matches its stated degrees (angle_split draws the real measures); all 17 answers recomputed.

### G4_Points_lines_line_segments_and_rays (g4-points-lines-line-segments-and-rays)
- [other] warm4: 2 boxes were from the same strand (9 × 6 and 2,465 × 3, both Multiply) -> box 3 is now 5,002 − 1,348 = 3,654 (Subtract); updated the guide Rotate lines
- [omission] exit: exit 2 (draw RS) was pushed to Extra Practice -> removed wide=True and made the dot paper smaller; both exits are on the sheet now
- [other] check: the sheet showed B above A (the wide cell came first) -> swapped prereq 0 and 1 (vertices is now A) along with the notes and the guide Check list
- [overflow] wedo[2], youdo[5]: the "[ ] line segments" frame wrapped and crossed the cell edge by 0.9 mm (check_layout FAIL) -> answer box only (prompt says "Count the line segments.")
- [fill] warm4 boxes 2 and 4: small pictures -> bigger grid cells and counters (the renderer still limits them; minor)
- Checked: segment counts (rectangle + diagonal = 5, house = 6), 3 rays from O, ray/segment/line arrows match each name.

### G4_Customary_capacity (g4-customary-capacity-cups-pints-quarts-and-gallons)
- [other] warm4: Multiply and Divide are one strand -> box 3 is now 6,405 − 2,738 = 3,667 (Subtract); updated the guide Rotate lines
- [picture-mismatch] prereq C slide: showed only the gallon (2 svgs in one vis, the slide kept the first) -> one picture with gallon and cup
- [other] warm4[3] slide: the slide text repeated the picture -> "Write <, > or =."
- [work-area] youdo[7] (Mr. Ali, convert then subtract): no working grid -> multistep=True (grid at the right); text frames for the 2 steps
- [teacher-notes] prereq A, youdo[0], exit 1/2 Point gave only the answer -> now says why (each quart is 2 pints, so 6 groups of 2; each row is 4 more)
- Checked: every conversion (1 gal = 4 qt, 1 qt = 2 pt, 1 pt = 2 c) and all table blanks.

### G4_Customary_length_and_weight (g4-customary-length-and-weight-inches-feet-yards-ounces-and-pounds)
- [ccss-test-type] Exit had no "best estimate" multiple choice (gaps_by_lesson MD Q2) -> exit[0] is now "Circle the best estimate for the mass of a laptop." a) 4 pounds b) 4 grams c) 40 kilograms d) 4 tons (a); it is taught first in a new We Do 1 (apple: 5 ounces / 5 pounds / 5 kilograms / 5 tons). Full notes on both
- [other] repeated items: wedo[0] 4 feet = 48 repeated I Do 1; youdo[2] 2 pounds = 32 repeated I Do 2; exit 3 feet = 36 repeated I Do 1 -> replaced (wedo[0] estimate, youdo[2] 4 pounds = 64, youdo[4] 6 and 7 pounds = 96 and 112, exit table 8 and 10 feet = 96 and 120)
- [other] warm4: perimeter (4.MD.A.3, same cluster as the lesson) and angles were both measurement -> perimeter is now "Round 7,451 to the nearest hundred." (7,500, Place value); guide Rotate lines updated
- [fraction-slash] warm4[3]: "3/5 + 4/5 = [ ]" had a single (not stacked) answer box -> stacked xeq picture with a box over 5
- [overflow] warm4[1]: "130° + [ ]° = 180°" crossed the cell edge by 1.4 mm (check_layout FAIL) -> drawn as a non-wrapping eqs picture
- [overflow] wedo[1]: "3 pounds = [ ] ounces" wrapped badly / cut off -> "[ ] ounces" (the scale shows 3 pounds)
- [work-area] youdo[7] Hamad (convert then add): no grid -> multistep=True with 2 step frames
- [teacher-notes] youdo[0..2] Watch had no Response line; youdo Point lines began with stray ★ -> added responses, removed the stars
- NOT FIXED [other]: youdo[7] (Hamad, ★★★) moves to Extra Practice (the 5-page cap is full); it is on extra.pdf and the extra slide
- Checked: every conversion (12 in, 3 ft, 16 oz), table blanks, compare items (24 > 20, 48 < 50).

### G4_Line_plots_with_fractions (g4-line-plots-with-fractions)
- [ccss-test-type] no "total of ALL the data on the plot" item (gaps_by_lesson MD Q5) -> youdo[6] (a one-column total, the same type as I Do 3 and You Do 5) is now "Each X is the laps 1 student ran. Find the total laps of all the students." eighths plot with X at 2/8, 3/8, 3/8, 6/8; boxes [ ]/8 + [ ]/8 + [ ]/8 + [ ]/8 = [ ]/8; answer 14/8 = 1 6/8 laps; full notes
- [answer] wedo[1] Point said "feet"; the plot and the answer say inches -> inches, with a WHY
- [picture-mismatch] wedo[1], youdo[5]: the plot labels are mixed numbers (1 3/4, 2 3/4) but the boxes were "[ ]/4 − [ ]/4 = [ ]/4" (improper) -> mixed-number boxes ([ ] [ ]/4); steps updated
- [sped-ell] wedo[0] data title "Water in cups (liters)" mixed two units -> "Water in bottles (liters)"
- [fraction-slash] youdo[7]: the answer frames showed plain (not stacked) boxes for eighths -> stacked [ ]/8 boxes
- [teacher-notes] youdo[1] Watch talked about "2/2" but the list shows "1" -> new Watch line
- NOT FIXED [other]: youdo[7] (★★★) now moves to Extra Practice (the 5-page cap); it is on extra.pdf and the extra slide
- Checked: every X count matches its data list (prereq B, I Do 2/3, We Do 2/3/4, You Do 1/3/5/6/7/8, exit 2); all differences and totals recomputed.

### NOT FIXED (shared files, for the lead)
- check_layout FAIL "answer line off center" on every multi-step (grid) cell: G4_Customary_capacity You Do 8 and G4_Customary_length_and_weight Extra You Do 8. render_sheet2.with_workspace puts the problem in a left 40% pane; check_layout measures centering against the whole cell. The two rules conflict (shared renderer/checker).
- Slide exit ticket: the "Then tick: I can do this / I need more practice" line overlaps the first exit's answer/choices on the slide (seen in angles, points; render_html, shared).
- Slides drop a picture given in `work=` (svg) and show choices as plain run-together text ("4 pounds 4 grams ..."); I lettered the exit MC options a) to d) so the slide still reads clearly.
- Fill: many pictures (angle diagrams in You Do, tables, warm-up pictures) render small with empty space in their cells; the renderer decides the scale.



### G4_Measurement_word_problems (g4-measurement-word-problems-distance-time-mass-money-and-capacity)
Checked: every answer and unit conversion (2 kg = 2,000 g, 2 L = 2,000 mL, 1 L = 1,000 mL, 1 h = 60 min, 1 lb = 16 oz), all QR amounts, times across the hour, every PNG (sheet, extra, all slides).
- [ccss-test-type] youdo[6] : MD test Q3 (divide then convert pounds to ounces) was missing -> replaced the cake item (same kg/divide skill as We Do 2) with "6 books weigh 12 pounds in all ... 1. pounds for 1 book 2. ounces for 1 book" (12 ÷ 6 = 2, 2 × 16 = 32), bar model with 6 equal parts + "1 pound = 16 ounces" card, two answer boxes, full notes, tools barmodel + convert lb-oz.
- [work-area] wedo[0], wedo[1], youdo[2], youdo[6], youdo[7], exit[0] : multi-step items (convert then operate, or two operations) had no grid working area -> multistep=True (the `work` key already holds the answer frame, so the flag is the renderer's equivalent `multistep`). Single-step items the renderer had auto-gridded (ido 0-2, wedo 2-3, youdo 0,1,3,4,5) marked multistep=False so the sheet fits the 5-page cap.
- [fraction-slash] youdo[5] picture : bar parts read "3/4 km" as slash text in the SVG -> local fbm() draws each part as a stacked fraction + km; answer set to "6/4" so the answer box renders stacked.
- [money] wedo[2] note step "10.00 − 3.75" rendered as "00 − 3.75" (leading "10." eaten as a list number) -> "QR 10.00 − QR 3.75 = QR 6.25."
- [money] youdo[4] note step "2.50 × 3 = 7.50" rendered as "50 × 3" -> "QR 2.50 × 3 = QR 7.50."; youdo[7] steps also written with QR.
- [money] ido[2] note step "Add the dirhams: 0.50 + 0.25" -> "50 + 25 = 75 dirhams".
- [overflow] wedo[2], youdo[7] prompts : "QR / 3.75", "QR / 6.50" broke across lines -> QR&nbsp; in every prompt amount; "2&nbsp;kg".
- [sped-ell] youdo[6], youdo[7] : "1. ... 2. ..." steps ran on one line -> each step on its own line (<br>); youdo[7] got two answer boxes (cost, change) instead of one.
- [picture-mismatch] wedo[1] : bar showed "250 | ?" so the ? looked like the mL left, not the number of cups -> bar shows equal 250 mL cups then "…" under 2 L = 2,000 mL.
- [overflow] wedo[1] picture : first fix had "250250250" overlapping -> part widths widened.
- [omission] exit[1] : only 1 of 2 exit problems fitted on the sheet (exit 2 went to Extra Practice, labeled as You Do) -> removed the exit pictures (students draw the bar in the grid; the time item is answered alone, real clock allowed in tier2); both exits now on page 5.
- [teacher-notes] I Do watch "4:15 + 1:30 done as 415 + 130" (gives the right answer, so not an error) -> "Adding only the 30 minutes (4:45)". Exit 2 point now says why (jump back to the friendly time 7:00).
- [sped-ell] warm4[3] slide "Find the area of a rectangle 7 m by 4 m." broke "7 / m" -> "Find the area." (picture shows the sides).
- [overflow] check_layout "center" FAIL x10 on every multi-step cell (problem left, grid right) : NOT FIXED: the checker measures the left column against the full row; this is the renderer's designed work-area layout (render_sheet2.with_workspace / check_layout.py, shared files). Only fix in the def would be removing the required grids.

### G4_Multiples (g4-multiples)
Checked: all answers (tracks of 7s, 8s, 9s; multiples of 3, 5, 7, 8, 15; Rosie/Jack 30, 60, 90), clocks 8:10/8:45 at 150 dpi, every PNG. Edited only the G4 dict and the G4-only note/guide assignments in lessons.py (G4["warm_guide"], G4[...] problem notes, G4["learn_guide"], G4["guide"] Exit line); no helpers, G1 or loader touched.
- [overflow] prereq[0] (Check A) : num-size FAIL (digits 0.39 of box height) -> sequence in a frame, 2 blanks (0, 5, 10, 15, 20); notes updated.
- [overflow] ido[0] : num-size FAIL on the long stem sentence -> "6 is a multiple of 3 because" as text, "3 × [ ] = 6" as the large frame.
- [fill] wedo[0] : ten-frame picture tiny (about 25% of cell width) -> drawn in the dict with svg.frames_h(..., cell=36).
- [sped-ell] prompts : "What numbers are shown?" / "List ..." / "Which number is not ...? Circle it." / "Is ...? How do you know?" / "first five" -> command-verb starts (Write, Circle), "Circle Yes or No. Explain how you know.", digits ("first 5").
- [sped-ell] prereq[1] notes : "lots of" (avoided word) -> "groups of".
- [teacher-notes] points said only what to do ("Recall a times table fact.", "List multiples of 4 from 4.", "Multiples of 5 end in 5 or 0." ...) -> 14 points rewritten to say WHY (groups of n, equal steps, 2 fives make a ten, 4 is 2 groups of 2 so multiples are even, etc.).
- [teacher-notes] warm_guide had no ell / watch; learn_guide had no watch -> added.
- no CCSS gap section exists for this lesson.

### G4_Multiply_divide_multiples_of_10_basic_facts (g4-multiply-and-divide-multiples-of-10-using-basic-facts-e-g-90-x-50-300-30)
Checked: every answer (3 × 40 ... 5,400 ÷ 90 = 60; 4,800 ÷ 80 = 60; 30 × 40 = 1,200), every PNG.
- [omission] exit : only exit 1 fitted on the sheet (exit 2 on Extra) -> both exits made half-width; both now on page 5.
- [overflow] ido[1], wedo[1], wedo[3], youdo[3], youdo[5], exit[0] : num-size FAIL x6 ("9 tens × 5 tens = [ ] hundreds" shrunk to 0.39 of box height) -> the place line is set in large type and "= [ ] hundreds" in its own frame (local TT helper).
- [fill] ido[0], wedo[0] : counter pictures tiny (one long row of groups) -> 2 columns per group.
- [sped-ell] wedo[3] : "Is Tiny right?" had no command verb -> "... Circle Yes or No."
- [teacher-notes] points for prereq 6 × 7, 36 ÷ 4, I Do 300 ÷ 30, You Do 4,800 ÷ 80 and both exits said only the result -> now say why (groups, inverse, 1 ten × 1 ten = 1 hundred, how many groups of 9 tens).
- [overflow] youdo[7] (pens) : one-step problem auto-gridded, causing a "center" FAIL -> multistep=False.
- [sped-ell] warm4[1] slide repeated the numbers with a blank box after the picture -> "Write <, > or =."
- no CCSS gap section exists for this lesson.

### G5_Compare_digit_values (g5-compare-digit-values-a-digit-is-worth-10-times-the-place-to-its-right-and-1-10-of-the-place-to-its-left)
Checked: every value and comparison, every PNG.
- [ccss-test-type] youdo[6] : NBT Q1 multiple choice ("which number has a digit worth 10 times ...") missing -> "Which number has a 3 worth 10 times the 3 in 527.31? Circle it." (4,613.82 / 82.03; answer 4,613.82) with a place value chart, full notes. Replaces the "9 in each number" item (same as We Do 4).
- [ccss-test-type] exit[1] : same test type (1/10 direction) missing in Exit -> "Which number has an 8 worth 1/10 of the 8 in 157.82? Circle it." (3.48 / 8.34; answer 3.48); guide exit line updated.
- [fraction-slash] ido[1], youdo[7] : answer "1/10" in a single (non-stacked) box -> sentences changed so the box takes a whole number or decimal ("0.04 is 1/10 of [ ]" = 0.4; "7 is [ ] times 0.7" = 10).
- [omission] exit : only exit 1 fitted on the sheet -> exit 1 chart cut to Ones | Tenths and work "4 = [ ] × 0.4"; both exits now on page 5.
- [overflow] warm4[3], ido[0], exit[0] : text crossed the cell edge by 0.9 mm -> shorter answer lines ("[ ]°", "30 = [ ] × 3", "4 = [ ] × 0.4").
- [overflow] wedo[3] : num-size FAIL on the long sentence -> "A: [ ]", "B: [ ]", "A is [ ] times B." (still lands on Extra Practice when the page cap is hit; renderer choice).
- [sped-ell] youdo[7] : "1. Circle. 2. Complete." -> "Circle right or wrong. Complete the sentence."
- [teacher-notes] prereq[2] tier2 "Count back in 10s from 50" (wrong) -> "Count in 50s: 10 jumps of 50 make 500."; wedo[2] watch "Writing 0.70 as bigger than 0.7" (confusing) -> "Writing 0.007".
- [fraction-slash] sheet header : the title "... and 1/10 of the place to its left" prints with a slash on every sheet page (check_layout text FAIL) : NOT FIXED: the title must match the site's pacing title; the sheet header renderer (shared) should stack it as the slide header already does.

## Counts


### G5_Classify_two_dimensional_figures_in_a_hierarchy (g5-classify-two-dimensional-figures-in-a-hierarchy)
- Checked: every answer and hierarchy statement (all squares are rectangles and rhombuses; all rhombuses are parallelograms; not all rectangles are squares; not all parallelograms are rectangles; parallelograms in youdo[5] = A square, C rhombus, E rectangle; riddle = rhombus), warm4 (54, 12 cubes = 8 + 4, 50°, 12), pictures' ticks/arrows/right-angle marks, all 5 sheet pages, extra and every slide.
- [ccss-test-type] exit : G test Q4 "Draw 3 different quadrilaterals. Name each one." was missing -> added as exit[1] (dot paper, wide) with a full teacher note; put first so the exit ticket keeps it (renderer keeps only exit 1 when the exit is taller than half a page).
- [teacher-notes] youdo[1,3,5,6,7,8], exit[1,2] : Point only gave the answer, no WHY -> rewrote each to give the reason (property that defines the category, turning does not change angles, etc.).
- [overflow] youdo[3] (sheet p4) : "right angles" answer frame wrapped and crossed the cell edge by 0.9 mm (check_layout FAIL) -> frame is now just the box (prompt already says right angles).
- [fill] extra (exit items) : after the exit change the two moved exit items sat in tall, 47-70% empty cells -> made them wide so the pictures fill their rows.
- [other] warm-up slide 2 : long slide text ran under the "Volume"/"Angles" strand tags -> shortened to "Count the cubes." / "Find the missing angle."
- [fill] youdo[7] (Sara explain) : the family tree picture prints small (renderer limits the picture height in that cell; wide=True did not change it) -> NOT FIXED: sizing is in the shared renderer; still legible.

### G5_Convert_customary_units_of_length (g5-convert-customary-units-of-length-inches-feet-yards-miles)
- Checked: every conversion (36, 18, 4, 60, 12, 10,560, 3, 24, 9, 36, 6, 5, 4 ft < 50 in, 16 ft, 4 laps, 96, 8), warm4 (96, 15, 46, 30°), tables/yard bars match the numbers, all sheet pages, extra and every slide.
- [ccss-test-type] youdo : MD test Q2 (add two lengths in feet, answer in inches) was missing -> added youdo[8] "Ali jumps 6 feet. Omar jumps 5 feet. Find the total length in inches." (132 inches), multistep grid, full note with steps/tell and tools.
- [teacher-notes] wedo[4] : Point said "How many groups of 3 feet are in 24 feet?" for the 9 feet problem -> "in 9 feet", plus why (yards are bigger, so fewer).
- [teacher-notes] youdo[1,2,3,5], exit[1,2] : Watch for had the error but no response line -> added a Response to each.
- [overflow] wedo[3] (sheet p3) : "2 miles = 2 × 5,280 = [ ] feet" broke "2 × 5,280" across lines -> wide cell, sentence "2 miles = [ ] feet" (the × 5,280 stays in the steps).
- [work-area] youdo[7] rope and youdo[9] laps : relied on auto detection -> marked multistep=True (keeps the answer box and adds the grid; work=True would delete the answer frame in render_sheet2._cell).
- [other] tools : added the "convert" tool (pair + rows) to I Do 1, I Do 3, We Do 3, We Do 4 and the new problem.
- [other] warm-up slide 2 : box 4 slide text ran under the "Angles" tag -> shortened to "60° + ___° = 90°".
- [other] check_layout FAIL "answer line off center" on youdo[7] (p5) and extra youdo[8], [9] -> NOT FIXED: false positive; these are multistep cells (problem left in .mleft, grid right in .mgrid) and check_layout.ref_box measures the answer against the whole cell instead of the .mleft column. The answer is centered in its column. Needs a check_layout.py change (shared file).
- Note: MD test Q1 metric items (km to m, m to cm) belong to the unbuilt "Convert metric measures" lesson; not added here.

### G5_Divide_whole_by_unit_fraction (g5-divide-a-whole-number-by-a-unit-fraction)
- Checked: every quotient (6, 12, 10, 8, 9, 8 people, 10, 5, 8, 6, 12, 12, 15 pieces, 24 cups, 10 and 15, 15, 12 pieces) and the checks (12 × 1/4 = 3, 10 × 1/2 = 5), warm4 (42, 4.25, 4, 234), bar and number line pictures match the stated wholes and unit fractions (hops counted), all sheet pages, extra and every slide.
- [fraction-slash] prompts, rule, notes, slides (19 places) : "1/3s", "1/4s", "1/5s", "1/2s", "1/6s" printed with a slash (the renderer only stacks a/b that is not followed by a letter) -> written as words: thirds, quarters, fifths, halves, sixths (the number sentences keep the stacked 1/d).
- [fraction-slash] prereq[1] : "1 = [ ]/4" printed box-slash-4; slide "(___/4)" -> stacked box over 4 (sfrac fbox), slide "1 whole = ___ quarters".
- [omission] Extra Practice : no Extra Practice sheet (all You Do fit) -> added 2 on-topic You Do problems (★★ hops of 1/8 from 0 to 2 = 16; ★★★ 6 cups, 1/3 cup per bowl = 18 bowls) with full notes; they print as the Extra Practice page.
- [overflow] ido[2], wedo[4] (check_layout FAIL num-size) : "Check: [ ] × 1/4 = 3" shrank to 0.37 of box height -> dropped the word "Check:" from the frame ("Then check." moved into the I Do prompt).
- [overflow] slide 12 (We Do 3) and slide 16 (exit 1) : sentence cut off / spilled under the cell -> wider, shorter bar pictures (whole_bars W=560) so the sentence fits.
- [teacher-notes] youdo[1,2], exit[1,2] : Watch for without a response -> added Response lines; youdo[7] ELL note said "Pre-teach “pours”" (word not in the problem) -> "holds".
- [overflow] slide 8 (I Do 2) : the second line "___ × 1/4 = 3" is cut at the slide bottom -> NOT FIXED: the slide renderer scales the bar picture to the full width whatever its proportions; needs render_slides/player change. The sheet is correct.
- Note: NF test Q12 (unit fraction ÷ whole number, 1/9 ÷ 3) belongs to the unbuilt "Divide a fraction by an integer" lesson; not added to this whole ÷ unit fraction lesson.

### G5_Area_rectangle_fractional_sides (g5-find-the-area-of-a-rectangle-with-fractional-side-lengths)
- Checked: every product (1/6, 6/12, 1, 2/6, 3/10, 3/8 m², 5/8, 1/8, 2/9, 3/8, 2/10 m², 9/16 ft², 8/15, 3/4 m², A = B = 1/4 m², 6/12, 3/10 m²), prereq (12 cm², 1/6, 6/20), warm4 (48, 3/6, 2.4, 16); every area model: columns = length denominator, rows = width denominator, shaded block matches both labels, incl. the 2-unit pictures (1 1/2 = 3 half-columns by 2 thirds; 1 1/4 = 5 quarter-columns by 1 half); all sheet pages, both extra pages and every slide.
- [omission] wedo[4] (1 1/4 × 1/2) : missing from the sheet and the Extra Practice (dropped by the page planner) because ido[3] got an unwanted grid work area -> set multistep=False on the two picture problems (ido[3], wedo[4]); We Do 4 now prints.
- [overflow] ido[3] (sheet p3) : "square units" ran into the auto grid -> fixed by the same change.
- [picture-mismatch] youdo[4] (2/5 m by 1/2 m) : drawn wider than tall although 2/5 < 1/2 -> drawn to scale (W=160, H=200); wedo[3] tile and exit[2] card also drawn to scale.
- [overflow] slides 7-12, 18-20 (area model slides) : the 2-line prompt pushed the number sentence below the slide edge (denominators cut) -> shorter one-line prompt "Square: 1 unit by 1 unit. Find the shaded area." ("Each square: ..." for the 2-unit pictures).
- [teacher-notes] youdo[1,2,3,6], exit[1,2] : Watch for without a response -> added Response lines; youdo[7] watch explanation was muddled ("1 × 1/2 + 1/2 × 1/2 missed") -> "keeps the 1 and multiplies only 1/2 × 1/2", with the response.
- [other] exit slide 16 : the number sentence prints under the exit box, below "Then tick" -> NOT FIXED: exit slide layout is in render_html.exit_body (shared).
- Note: NF test Q7 bare fraction × whole (2/5 × 6) belongs to the unbuilt "Multiply fractions by fractions" lesson; this lesson already has bare 1/2 × 1/3 and 3/4 × 2/5 in the check. Not added.

### G5_Fraction_line_plots (g5-fraction-line-plots)
- Checked: every X count against the data lists and pictures (crayons at 2 = 3, ribbons at 5/8 = 3, strips at 1 = 3, 7 days, ribbons 3/8 vs 1/8 = 4 - 2, beads at 3/4 = 3), totals and differences (3 × 1/2 = 1 1/2, 4 × 1/4 = 1, 1 1/2 − 1/2 = 1, 1 3/4 − 3/4 = 1, 4 × 1/2 = 2, all 6 cups = 3 liters, 8 beakers = 4 liters, 4 ÷ 8 = 1/2, 1 3/4 − 1/4 = 1 1/2), make-a-plot cards vs answers, prereq (3/4, 3/4, 4 eighths), warm4 (56, 16 cubes, 12, 312); all sheet pages, extra and every slide.
- [fraction-slash] warm-up guide (Tier 2) : "How many 1/4s in 3?" printed with a slash -> "How many quarters in 3?".
- [work-area] youdo[7] (total of all 6 cups: 3 column totals then a sum) : no grid working area -> multistep=True; youdo[8] (total then share) marked multistep=True too.
- [fill] youdo[7], youdo[8] : line plot used 40-47% of the free height in the narrow multistep column (check_layout FAIL "scale it up", present before my change on youdo[8]) -> narrower, taller plots (ppu=56, rows=6).
- [teacher-notes] youdo[2,4,5] : Point gave only the answer -> now says why (each X is one day / longest is furthest right / each X is one ½-kg bag); youdo[4] Watch "Writing 2 (1¾ + ¼?)" was unclear -> "Writing 2½ (adding 1¾ + ¾)" with a response.
- [other] warm-up slide 2 : long slide text ran under the "Volume" tag -> "Count the cubes."
- [other] check_layout FAIL "picture/answer line off center" on youdo[7] (p5) and extra youdo[8] -> NOT FIXED: same false positive as in Convert: multistep cells put the problem in .mleft beside the .mgrid grid, and check_layout.ref_box centers against the whole cell. youdo[8] already failed this way before my change (auto-detected multistep).

## Counts


### G5_Multiplication_as_scaling (g5-multiplication-as-scaling)
- [fraction-slash] I Do 2, You Do 2, Learn picture (scale_bars SVG labels "1/2 × 6", "1/2 × 10") : slash fractions inside the bar pictures -> local scale_bars/_mtxt in the def draws every a/b label stacked
- [ccss-test-type] youdo[6] : NF test Q9 (compare 3/8 × 1/2 with 3/8 × 1/3 without multiplying, explain) missing -> replaced the ★★ "order 3 products" item with "Do not multiply. Circle the greater product. Explain." (A/B choices + "Explain: 1/2 is [ ] than 1/3."), with a full guide note (WHY: halving 3/8 leaves more than taking a third)
- [other] slides 9 to 12, 16 (all >,<,= problems) : "<" choice was swallowed as an HTML tag on the slides (showed "> =") -> choices use &lt; / &gt;
- [picture-mismatch] Learn picture : bar labelled "6 × 1/2" while all text says "1/2 × 6" -> label made "1/2 × 6"
- [sped-ell] youdo[7] : prompt "1. Circle: taller or shorter? 2. ..." (2 questions in one sentence, broke the slide list) -> "1. Circle. 2. Find the height of Omar's plant."
- checked: every answer worked out (warm4, check, I Do, We Do, You Do, exit), notes complete, layout 0 FAIL, audit 0 missing.

### G5_Read_write_decimals_thousandths (g5-read-and-write-decimals-to-thousandths-in-word-form-and-expanded-form)
- [ccss-test-type] youdo[7] : NBT Q3 (expanded form with × 1/10, × 1/100, × 1/1000 AND word form in words) only partly present (1.408 boxes, no words) -> "1. Complete the expanded form of 6.215. 2. Write 6.215 in words." (6 × 1 + [ ] × 1/10 + [ ] × 1/100 + [ ] × 1/1000, write line; answer "six and two hundred fifteen thousandths")
- [ccss-test-type] exit : no × 1/10 form and no word form in words -> exit 1 "Complete the expanded form of 2.375" (× unit fractions), exit 2 "Write 4.09 in words" (four and nine hundredths: words + 0 place holder)
- [omission] exit[1] : second exit ticket item was pushed to Extra Practice (exit too tall) -> exit made compact; both exit items now on the sheet
- [overflow] We Do 2, We Do 3, You Do 2, Exit 1 : expanded-form lines ran past the cell / page edge (check_layout FAIL x7) -> frames split ("4.62 = [ ]" / "+ [ ] + [ ]"), each line keeps a box; 0 FAIL now
- [answer] I Do 1/2, We Do 1, You Do 4 answers : word form given only as "456 thousandths" -> answers add the exact words ("four hundred fifty-six thousandths" etc.); I Do 1 steps say the words
- [teacher-notes] guide skip/exits text updated for the new test items
- remaining WARN only (Extra You Do box 23 mm for 9.042; check boxes 49% empty).

### G5_Solve_multi_step_problems (g5-solve-multi-step-problems)
- [work-area] all 16 word problems : no explicit work flag; We Do 4 (Jack, Yes/No) and the water-pack ★★★ had no grid -> every problem has multistep=True (the render_sheet2 flag equal to work=True; work=True itself would break render_html, which concatenates p["work"] as a string)
- [overflow] sheet was 6 pages (cap 5), FAIL "renderer could not keep the sheet within its page cap"; shared step planner's answer box crossed into the grid column -> local narrow planner (answer box under the steps) for I Do; We Do / You Do / Exit use an answer line beside the grid; ★ problems get 1 line per step. Now 5 pages + 1 Extra, all 4 We Do and both exits on the sheet
- [money] Extra You Do : "QR / 5" broke across lines -> all "QR n" use a no-break space
- [overflow] Warm-up 4 : "34° + [ ]° = 90°" crossed the cell edge -> "Find the missing angle" + [ ]° (answer 56°)
- [sped-ell] You Do 8 : 2 questions in one sentence -> "1. Circle the cheaper packs. 2. Find how much cheaper." with choices; "Nijah" (tricky name) -> Noor; You Do 6 split into short sentences
- [num-size] You Do 1/2 step lines ("Step 1:" labels shrank the digits, FAIL) -> plain "5 × 8 = [ ]", "[ ] − 26 =" lines
- [teacher-notes] planner references in tier 2 / Support / You Do notes updated to the new sheet layout
- NOT FIXED (shared checker): 16 check_layout "center" FAILs on the work-grid cells (answer line / picture measured against the whole cell, not the 40% problem column). Same FAIL appears on G2_Hundreds_tens_and_ones, the only other lesson with a grid work cell; needs a check_layout.py change.

### G5_Volume_of_composite_solids (g5-volume-of-composite-solids)
- [overflow] Warm-up 2 : "¾ of 20" calc cell 36% not grid (FAIL) -> "Find ¾ of 20." with an answer box (calc=False)
- checked: every solid's drawn lengths and cube counts match the stated volumes (I Do 16 cubes / 92 cm³, We Do 18 / 54 / 42 / 27 m³, You Do 12 / 18 / 16 / 100 / 70 m³ / 44 / 42 / 78 (Omar 105), exit 32 / 48); notes complete.
- NOT FIXED (shared checker): 2 "center" FAILs on You Do 6 and You Do 8 grid cells (same check_layout limitation as above).
- note: gaps_by_lesson lists MD Q9 (volume word problem with no picture, Exit) under the unbuilt "Volume of a cuboid" lesson; You Do 6 here already practises it, the exit was left as is.

