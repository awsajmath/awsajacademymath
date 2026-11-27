# qw2 part 07 log (G1, content QA wave 3 + 26 Nov additions)

## G1_Count_on_to_120
- [omission] exit[1] (count 11 bundles and 3 = 113) did not fit in half a page and was moved to Extra Practice by the exit plan -> exits no longer wide, bundles in one row (s 0.6, per 12), track h 40; both exit problems now on the sheet (exit small)
- [wording-sped-ell] check A slide "97, 98, 99, ___" had no instruction -> "Count on: 97, 98, 99, ___"
- [tools] warm-up boxes had no tools -> ten frame 6 + 4, place value chart 43, bundles / number line 40 to 70 with 40, 46, 64, ten frames 13 − 5
- [support] support cards on 20 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded (bundles, number tracks, 120-chart windows, number lines with the jumps)
- [layout-fill] check B track renders small in its third-width cell (WARN only) -> not fixed: picture size param changes nothing at level 2
- practice level OK (6 + 4, 13 − 5). No CCSS gaps listed. Answers recomputed: correct. slashcheck 0.

## G1_Equal_and_unequal_parts
- [omission] exit[1] (circle equal or unequal, strip 1, 3, 2) did not fit in half a page and went to Extra Practice -> exit square s 100 -> 70, strip h 80 -> 60; both exit problems now on the sheet (exit small)
- [picture-mismatch] youdo[0] shape B (rect 1 : 2) looked nearly equal at its small size -> 1 : 3, clearly unequal
- [wording-sped-ell] ido answers began "Yes." / "No." with no yes/no question -> "4 equal groups. 3 in each group.", "Equal. 4 equal parts.", "Unequal. The last part is bigger."
- [wording-sped-ell] slides: check "Are the groups equal?", "How many sweets on each plate?", "Which 2 towers are equal?", warm "What number is the arrow on?" -> Circle yes or no / Count the sweets / Circle the 2 towers / Write the number the arrow is on
- [tools] generic tools (check C counters 11 for towers 3, 5, 3; bare grid; exits had none) -> cube towers 3, 5, 3; grid paper sized to each shape (2x2, 4x2, 4x4, 6x1); fraction bars with the part count; warm-up boxes had no tools -> ten frames 9 + 4, pencil lengths, bundles / place value 43, number line in 10s to 40
- [support] support cards on 20 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded (paper folding, plates and counters, grid paper counts)
- practice level OK (9 + 4, 40 + 3, count in 10s). No CCSS gaps listed. No fractions or slashes. Answers recomputed: correct. slashcheck 0.

## Needs shared fix
- render_sheet_weasy.py exit_plan: when 2 exit problems are a little taller than half a page the second exit silently moves to Extra Practice (both lessons here); worth a check_layout WARN/FAIL so it is not missed (fixed def-side by shrinking exit pictures).
- Environment: weasyprint was not installed in this container (render_site crashed); installed with pip (weasyprint 70.0) to render.

COUNTS reviewed=2 found=13 fixed=12 by type: math=0, picture-mismatch=1, count-mismatch=0, unanswerable=0, wording-sped-ell=3, teacher-notes=0, omission=2, fraction-slash=0, money=0, layout-overflow=0, layout-fill=1, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=2, practice-level=0, tools=2 (not fixed: 1 layout-fill WARN-only)
