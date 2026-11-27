# qw2 part 10 log (G1, content QA wave 3 + 26 Nov additions)

## G1_Unit_fractions
- [picture-mismatch] youdo ★★ "1 group is circled. Write the fraction that is circled." (Extra Practice 4): no group was circled in the picture (3 plain plates) -> def-local ring_plates() draws a thick ring round the first plate
- [wording-sped-ell] check C "Are the parts equal? Circle." -> "Circle Yes or No." (sheet + slide)
- [tools] exits had no tools -> circle in 3 + fraction bar 3; fraction bars 1/2, 2/3, 1/4, 3/4; youdo circle-the-unit-fractions now loads all 3 unit fractions (1/2 added)
- [support] support cards on 20 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded (fraction bars with each problem's denominators and shaded parts, shapes, counters, equal groups, ten frames 7 + 7, bundles 62, number line in 10s to 90)
- [layout-fill] youdo ★★ "Circle the shapes with 1 equal part shaded" shapes small in a half cell (WARN 62% empty) -> sizes raised (w 150, s 140, r 62); renderer still caps by cell width, WARN only -> not fixed further (a wide cell would push the sheet over 5 pages)
- [other] slides show the "1 over box" work line as "1 □" (no fraction bar) on slides for UNIT_BOX1 / unit_slots; sheet is stacked -> not fixed: slide renderer (see Needs shared fix)
- practice level OK (7 + 7, 60 + 2, count in 10s). exit[1] goes to Extra Practice by the renderer (page cap). Answers recomputed: correct. No CCSS gaps listed. slashcheck 0.

## G1_Word_problems_within_20_bar_models
- [picture-mismatch] youdo ★★★ Tiny "18 + 9 = 27. Circle True or False." (Extra Practice 5): the answer frame printed "18 − 9 = ___", giving away the operation -> "? = ___" like the other You Do items
- [wording-sped-ell] 16 story questions "How many ... ?" (I Do, We Do, You Do, exit) -> "Find how many ...." (sheet + slides); warm box 2 "Count. How many?" -> "Count the dots."; warm/check slides "How many sides does a triangle have?", "What is the other part?" -> "Count the sides of the triangle.", "Find the other part."
- [support] support cards on 20 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded (bar model with the story's numbers, cube/counter count, ten frames, number line jump of each story)
- tools were already problem-specific (bar models with each story's numbers). Practice level OK (6 + 4, 2 + 3 + 5, count 10 and 4). Answers recomputed: correct. No CCSS gaps listed. slashcheck 0. check_layout WARN only (empty space in tall I Do cells).

## Needs shared fix
- Slides (render_site / player slide renderer): a stacked "1 over box" answer frame (G1_Unit_fractions UNIT_BOX1 "<span/class=...>" and _yb18.unit_slots) shows on slides as "1 □" with no fraction bar; the sheet is stacked. slashcheck does not flag it (no slash). Proposed: slide renderer should keep the sfrac markup (or parse "<span/class").
- check_layout "space" WARN on a labeled() row of 3 small shapes in a half cell: size params do nothing because the picture is capped by cell width (G1_Unit_fractions You Do ★★ circle the shapes).

COUNTS reviewed=2 found=10 fixed=9 by type: math=0, picture-mismatch=2, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=1, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=1, support=2, practice-level=0, tools=1 (not fixed: 1 slide "1 □" frame, renderer; layout-fill partly, WARN only)
