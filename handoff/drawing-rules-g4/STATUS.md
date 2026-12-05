# drawing-rules-g4: status

Branch `drawing-rules-g4`, made from origin/main (a073f307d), origin/main merged in again at the end. Head: the commit
that adds this file (the work before it ends at 0040b3f13). One commit per part; source changes only, outputs re-rendered or redrawn by the source functions.

## Commits
088277a56 part 1a, 155b35022 part 1b, 2ed2ae820 part 1c, cf2279365 part 2 (G4), 96fa396b7 (k-tens-to-100
boxes), 0779ec086 merge origin/main, 0040b3f13 (G4 numbers to 1,000,000 extra 1).

## Part 1a: place value shift charts use the hops (DESIGN_RULES 4, variant 1b)
- Source: `defs/_yb21.pvd(shift=...)` draws the hops (new `_shift_hops`, the same look as `_w07_g5.pv_shift`: the
  leading digit ringed, one hop per place, "÷ 10" on each hop, the move named above, "Every digit moves 2 places
  right." under the chart). `_yb04.pv_digits(arrows=True)`, `g3_divide_by_100.chart` and `_yb78.shift` (blue straight
  arrows in the powers of 10 lessons and the place value assessments) use it.
  g4-powers-of-10 "430 is [ ] times the size of 43": the hops are labeled "?" (the label gave the answer).
- Re-rendered: the 7 lessons Tim listed plus g4-powers-of-10 and g5-powers-of-10 (9 lessons, group views,
  parts.json, guide3 realigned).
- Assessments, items unchanged (drawing only): `lessons/_kit/hops_swap_straight.py` redraws the old charts in place
  (keeps every cell, digit and box; fits the new chart in the old picture's box so no page moves).
  52 charts in 40 pages: g4-multiplication-and-division-a, rung-multiplication-division-operations-g4 (the two Tim
  named) and also g4-place-value, g5-place-value, rung-counting-place-value-g5, strand-counting-place-value (blue
  straight arrows). PDFs re-printed (`answer_boxes.py --pdf`, page counts unchanged), 198 paper cut-outs re-cut.
- Counts: straight `#e07b00` shift arrows 42 pages -> 0. Any-colour scan (a diagonal line between the rows of a
  place value chart): 0 shift arrows; the 8 pages it still lists are G2 base-ten cross-outs, not shift arrows.

## Part 1b: decimal circles only where the answer has a point
- Source: `render_html.jbox`, `render_sheet2.digit_strip`, `answer_boxes.points` (no circles for a whole-number answer
  in a problem with decimals). New `answer_boxes.py --nodec` redraws existing boxes with those functions.
- 868 boxes in 353 pages (lessons, sheets, extras, 30 assessment folders) -> 0. 248 PDFs re-printed (page counts
  unchanged), 844 assessment cut-outs re-cut.

## Part 1c: coordinate grids (blue x / red y axes)
- Source: `grid_slides.marks()` (every slide grid: dots, crosses, shapes, solid lines and point letters drawn red or
  blue become dark #333 / grey); `defs/_yb60.qgrid`, `qgrid1` (marks in MARK #333); `defs/_yb62.qgrid` (mirror line
  green dashed, letters dark, red or blue shape fills grey). The blue and red (x, y) answer boxes, "x across" hops
  and dashed x/y guides keep the axis colours (they match the axes).
- Re-rendered: g5-read-and-plot-points-in-four-quadrants, g5-solve-problems-with-coordinates, g5-reflections,
  g5-the-first-quadrant, g5-form-ordered-pairs, g5-line-graphs, g3-describe-position-using-coordinates,
  g3-describe-translation-on-a-grid, g3-draw-2-d-shapes-on-a-grid, g3-plot-coordinates, g3-translate-on-a-grid,
  g2-hours-and-minutes-use-start-and-end-times; G4 grids in the G4 re-render. Red or blue marks on blue/red-axis
  grids: 0 after.

## Part 2: G4 picture fixes (NEXT_JOBS job 4)
- Source taken from origin/picture-fixes-g4 (3-way, no generated file): new `defs/_g4_pics.py`, `_g5_w09`, `_yb08`,
  `_yb48` (conflict with main's G3 fill fix: kept the G4 even grid drawn over the fill), `_yb51`, `_yb53`, `_yb57`,
  `_yb77` and 12 G4 lesson defs.
- All 150 G4 lessons re-rendered, 150 group views, parts.json; guide3 realigned for 130 G4 lessons (main's lines kept
  by matching each new slide to its old one; multi-problem answers rebuilt from the slide). 35 slides got a neutral
  SAY / ASK ("Let's work this one out together, step by step." / "What is your answer, and how do you know?").
- Wrong rows (11): fixed in lessons: area of compound shapes (grid hidden by fill), angles on a straight line (135
  and a swapped), perimeter of polygons (ticks), add decimals perimeter box (2 digits before the point), round to
  1,000 extra box (10,000), flat fractions on the 2 equivalent fractions slides (stacked now), numbers to 1,000,000
  extra 1 ("A 6-digit number has at least 1 [6-digit box]" is now "The smallest 6-digit number is [100,000]"). Not done: the rung
  addition-subtraction label (assessment, items stay the same), strand-measurement (not touched by rule),
  area of compound shapes extra 1 and 5 (check).
- Misleading rows (117): many are fixed by main's renderer on re-render (stacked fractions, answers on answer slides,
  joined boxes); the old branch's fixes (protractor labels, Venn, time lines, counters, Tiny's working) are in.
  Not checked row by row; the assessment rows (63) are left (items stay the same until a new school year).

## Screenshots (Chromium, deviceScaleFactor 2), handoff/drawing-rules-g4/
- 1-assessment-7700-div-100-before/after.png (rung M&D G4 post, item 1)
- 2-lesson-shift-chart-before/after.png (g4-divide-by-10-100-and-1000 sheet)
- 3-decimal-box-before/after.png (g4-round-to-the-nearest-whole-number, 12.3 rounds to 12)
- 4-four-quadrant-grid-before/after.png (g5-reflections We Do 1 slide)
- 5 to 9: G4 fixes before/after: compound shape grid, angles on a straight line, perimeter ticks, protractor labels,
  common multiples Venn.

## Tests (after merging origin/main, server on 8809)
- menus: 110 passed, 0 failed (38 s)
- lessonlist: lessonlist_test: 3057 passed, 0 failed
- paper_player: paper_player_test: 134 passed, 0 failed
- papers_land: papers_land_test: 8156 passed, 0 failed
- home: home_test: 167 passed, 0 failed (102 s)
- guide_tabs: guide_tabs: 660 passed, 0 failed
- probsteps: probsteps: 206 passed, 0 failed
- fullscreen_link: fullscreen_link: 77 passed, 0 failed
- station_timer: station_timer: 87 passed, 0 failed
- regen_buttons: regen_buttons: 110 passed, 0 failed
- check_guide3: 935 lessons, 21345 slides checked: 0 failures
- escape_scan: escape_scan_test: 4229 pages, 0 failed
- publish: github pages: 0.876 of 1.000 GB: OK

## Left / notes
- Shared helpers changed in part 2 (`_yb48`, `_yb57`, `_g5_w09`, `_yb08`, `_yb51`, `_yb53`, `_yb77`) also draw some G3/G5
  lessons; those pick the fixes up at their next re-render. G3/G5 lessons using `_yb21.pvd(shift)` were re-rendered.
- 2 G4 lessons (add-whole-numbers-with-more-than-four-digits, cubic-centimetres): the renderer no longer builds an
  extra sheet; main's extra.html/pdf kept so index.json links still work. g4-subtract-fractions now has an extra
  sheet that index.json does not list yet (index.json not committed).
- Assessment drawings were redrawn in place (no re-render), as Tim asked; their img/ (Form pictures, not deployed)
  still show the old arrows.
- The re-renders change slide counts (one You Do problem per slide on main's renderer): guide3 files realigned.
- Not edited: probsteps.js, player.js, aplus.js, nav.js, lessons/regen, warm-up scheduler and fit code, assessment wording.

## Questions for Tim
1. Assessment shift charts were redrawn inside the old picture box, so the chart is smaller than before (screenshot 1).
   OK, or re-flow those pages so the chart keeps its old size?
2. Grids: the blue and red (x, y) answer boxes and the blue "across" / red "up" guides stay in the axis colours (they
   match the axes). OK?
3. Reflections: shapes that were light blue are now grey; yellow shapes stay yellow. OK, or all shapes grey?
4. 35 G4 guide slides have a neutral SAY / ASK after the realign; write lesson-specific lines for them?
