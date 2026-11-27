# qw2 part 06 log (G1, content QA wave 3 + 26 Nov additions)

## G1_10s_on_the_number_line_to_100
- [wording-sped-ell] check C "How many intervals?" (sheet + slide "0 to 50. How many intervals (gaps)?") -> "Count the intervals." / "Count the intervals (gaps) from 0 to 50."; warm box 3 "Which shape has 6 sides?" -> "Circle the shape with 6 sides." (sheet + slide)
- [tools] check A / B tools loaded the ANSWER (bundles 4 tens for 10, 20, 30, ___; 7 tens for 10 more than 60) -> 3 tens + hundred square with 40 hidden; 6 tens + track 60 to 70 with 70 hidden
- [support] support cards on 20 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded (number lines with the problem's start/end, "?" marks and jumps of 10, hundred square 10s with the answer hidden, rods)
- practice level OK (7 + 3, 15 − 7, 5 tens 2 ones). No CCSS gaps listed. Answers recomputed: correct. slashcheck 0.
- note: render env had no weasyprint; installed it with pip (weasyprint 70.0) to render

## G1_Compose_and_recompose_shapes
- [repeat] the CCSS-gap items added later duplicated older dashed items: wedo[1] "Show 4 triangles and 1 rhombus" (same as wedo[2]) -> "Show 2 triangles and 2 rhombuses" (leave out 2 lines not next to each other); youdo dashed circle "Show 1 half circle and 2 quarter circles" (same as youdo[4]) -> "Draw a line on the dashed lines. Show 2 half circles." (answers, notes, guides rewritten)
- [practice-level] warm4 box 4: 23 + 14 (2-digit add, G1) -> 50 + 30 (= 80, add tens; K level); strand, warm_domains, Rotate line and tier2 help updated
- [wording-sped-ell] warm box 3 "Count. How many?" / slide "4 tens and 7 ones. How many?" -> "Count the tens and ones. Write the number." (sheet + slide)
- [tools] invalid tool keys / names: {"k": "fractioncircles"}, shapes2d "half circle" / "quarter circle", bare {"k": "patternblocks"} -> shapes2d semicircle/circle, pattern blocks pre-loaded with the pieces and the hexagon outline; cube-count problems now also load counters with the cube count (4, 5, 5, 4)
- [support] support cards on 22 problems + 4 warm4_guides (attached to warm4 boxes); tools preloaded (pattern blocks with the problem's pieces and outline, shapes, counters for the cubes)
- CCSS G test Q4/Q5 (draw lines inside hexagon / circle) present. Answers and cube counts recomputed: correct. slashcheck 0.

## Needs shared fix
- shapes2d has no "quarter circle" shape (TOOLS_SPEC lists semicircle only); quarter-circle problems in G1_Compose_and_recompose_shapes load semicircle + circle instead.
- environment: weasyprint was not installed in this container (render_sheet import failed); installed with `pip install weasyprint` (70.0). If other reviewers rendered with a different version, page layout could differ.

COUNTS reviewed=2 found=8 fixed=8 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=0, omission=0, fraction-slash=0, money=0, layout-overflow=0, layout-fill=0, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=1, other=0, support=2, practice-level=1, tools=2
