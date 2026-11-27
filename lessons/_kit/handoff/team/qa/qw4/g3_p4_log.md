# qw4 G3 reviewer p4 log (G3 brief, 26 Nov additions)

## G3_Complete_a_symmetric_figure
- [math] We Do 3 answer + note: "the square next to the line is not next to the line" / "ended up 1 square away" is wrong (no left square touches the line; nearest is 1 square away, its slid partner 2) -> "the squares are not the same distance from the line on both sides" / "the nearest square is 1 square from the line, but its partner is 2 squares from the line"
- [practice-level] warm4 box 1: 9 × 6 -> 8 × 6 = 48
- [practice-level] warm4 box 4: 2,456 + 1,378 -> 456 + 378 = 834
- [other] warm4 box 2 (lines of symmetry = what this lesson builds on, also Check A) and box 3 (translation, same geometry domain as box 2 and the lesson) -> money QR 2.50 + QR 1.25 = QR 3.75 and time "25 minutes after 3:40" = 4:05; guide strands + warm tier2 text updated
- [omission] no warm4_guides -> added 4 (_gd intro/steps/point/ell/tier2/watch/tools/support) + attached to warm4 boxes
- [support-card] all 20 problems (check 3, I Do 3, We Do 4, You Do 8, exit 2): added support cards
- [tools-preload] every grid tool was a generic 10 × 8 -> grid cols/rows of each problem's own picture; shapes2d with the named shape; exit had no tools -> added
- [layout-fill] money warm box wrapped "QR / 2.50" on the slide -> non-breaking space
- Checked: every answer recomputed from the def coordinates (I Do 1 to exit 2, incl. diagonal ★★★ and A/C of You Do 6). Slashcheck 0. Audit 0 missing, check_layout 0 FAIL (1 WARN I Do 1 space, pre-existing).

## G3_Perimeter_on_a_grid
- [practice-level] warm4 box 1: 7 × 6 -> 3 × 7 = 21
- [other] warm4 box 2 was area (the lesson's own MD domain, the classic area/perimeter mix-up) -> money QR 5.00 − QR 1.50 = QR 3.50; guide strands + warm tier2 text updated
- [other] warm4 box 3 slide said "3 of 4 equal parts" (gives the answer) -> "What fraction is shaded?"
- [other] Check A slide said "It is 5 squares long" (gives the answer) -> removed
- [repeat] Check B 9 + 3 + 9 + 3 = 24 was the same sum as I Do 1 -> 8 + 2 + 8 + 2 = 20 (guide checks + note updated)
- [repeat] Exit 1 4 by 2 rectangle (12 cm) repeated I Do 2 -> 7 by 2 rectangle, 18 cm (note, watch, guide exits updated)
- [layout-fill] Check B text wrapped "numbers. 8 / + 2 + 8 + 2" -> prompt in its own paragraph
- [layout-fill] money warm box: non-breaking spaces in QR amounts
- [omission] no warm4_guides -> added 4 + attached
- [support-card] all 19 problems: added support cards
- [tools-preload] added number lines with each problem's side-length jumps, grid sizes per picture, octagon shapes2d + 8 × 4 equal groups; exit had no tools -> added
- Checked: all perimeters recomputed (L shapes, C shape 22, octagon 32, staircase 12). Slashcheck 0. Audit 0, check_layout 0 FAIL (WARN warm box 3 box-shape, pre-existing).

## G3_Thousands
- [other] warm4 box 2 was place value (400 + 60 + 3: this lesson's own strand / what it builds on) -> money QR 4.25 + QR 2.50 = QR 6.75; guide Warm-up Rotate line + warm_guide tier2 updated
- [tools-preload] numbertrack tools (We Do 1, 2, You Do 3, 4, exit 1) were useless: the track steps by 1 and caps at 120 cells (2,000 to 2,119) -> number lines step 1,000 with the given values labelled and "?" boxes at the missing ones (counting-back ones with back jumps)
- [tools-preload] check A {'k':'pv10'} and check C {'k':'flat'} had no values -> pvchart 100 / 400 + number lines; I Do / You Do number lines now carry the problem's jumps or marks
- [omission] no warm4_guides -> added 4 + attached
- [support-card] all 20 problems: support cards appended to each problem's guide
- [layout-fill] money warm box wrapped "QR / 2.50" on the slide -> non-breaking spaces
- Not fixed: the check row renders B above A and C on the sheet (renderer packing; letters stay right). 6 space WARNs pre-existing.
- Checked: all answers correct (7,000; 5,000/6,000; 10 hundreds; tracks; 40 hundreds; B and C; 60, 80, 5,000; Rosie yes; 9,000/5,000; exit 70). Gaps file lists no test types for this id. Slashcheck 0. Audit 0, check_layout 0 FAIL.

## Needs shared fix
- player tools.js numbertrack: no `step` field (always counts in 1s, max 120 cells), so it cannot show a track in 100s or 1,000s; add `step` (TOOLS_SPEC numbertrack) if tracks in 10s/100s/1,000s are wanted.
- render_html.py: `frac_html` import failed for defs/g3_make_a_whole_with_tenths.py during one render ("cannot import name 'frac_html'"); was transient (another session editing?) but worth a check. Not my lesson.

COUNTS reviewed=3 found=26 fixed=26 by type: math=1, practice-level=3, other=6, repeat=2, layout-fill=4, omission=3, support-card=3, tools-preload=4
