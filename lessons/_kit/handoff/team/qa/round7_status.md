# Round 7 status (builder A, renderer)

Round 7 was stopped early because usage ran out. The renderer edits are saved in the working tree but not committed.

## Checked results
- The 7 samples pass check_layout with 0 FAIL, within their page caps (last checked after all the renderer edits below except the calculation-cell grid-share rule).
- G1_10_more_10_less, G1_Add_and_subtract_10s and G1_Bonds_to_100_tens now pass with 0 FAIL. G1_Mixed_addition_and_subtraction now FAILs only on space (2 pictures using under half of their cell's free height).

## What round 7 changed
Files: render_sheet2.py, render_sheet_weasy.py, check_layout.py.
- **num-size:** a bare number unit (digits and boxes, no sentence words; units such as tens, cm and kg allowed) always prints at the digit size, at least 0.5 x the box height, even when the line also has a lead sentence such as "Count in 10s.". A unit with sentence words ("10 less: [ ]") keeps the sentence's size; it is marked `sw` and check_layout skips it, matching the teacher rule.
- **Number sentences:** the "sum / = [ ]" wrap is used only for pure number sentences whose box ends the line. Lines with words ("triangle + square = [ ]", "1 ten = [ ] ones") wrap between words instead, which fixes the cell-edge overflows.
- **Check row:** when a wide check (a track) leaves the other checks a slot too narrow for them, the wide check gets a row of its own (this used to apply only to non-track wide checks).
- **Pictures:** a very wide, short picture is never forced wider than its box (the 20 px minimum height no longer widens it).
- **Page 1:** a 5th tightening step (t5) and a small safety margin, so page 1 no longer runs 1 mm past its body.
- **Pictures with 2 or 3 answer lines** go beside the lines only when the lines fit a 52 mm estimate (was 58).
- **Calculation cells (option A):** enough grid rows that the white band stays under about 30% of the cell (the "42% not grid paper" FAILs). Not yet checked.

## Unfinished
- The re-render of the 210 failing lessons (python3 render_site.py, 3 at a time) was stopped partway; some lessons/<slug>/ folders were re-rendered with this code and the rest were not. No fails_after_r7.txt was written.
- The CONTENT / RENDERER split of the remaining FAILs has not been done. From the fail lists, these look like content: page caps where every problem is flagged multistep or has large pictures (G3_Calculate_the_perimeter_of_rectilinear_shapes, K_Understand_14_15_and_16, K_Find_a_quarter_of_a_quantity, other K lessons). These look like the renderer: overflow, center, num-size, calc, space.
- The calculation-cell grid-share rule needs a check: it makes page-1 calculation cells taller, which may push some page 1s to t5.
- Next step: run check_layout on the ids in the fail lists (rerender_fails_*.txt), tag what still fails, then re-render.
