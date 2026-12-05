# leftovers-1: status (5 Dec)

Branch `leftovers-1`, from origin/main, with origin/main merged again before the tests (merge f62d1ed36). Job 5 of handoff/NEXT_JOBS.md. One commit per item. The head is the commit that adds this file.

## Items

**(a) parts.json after exit.json: done** (64c50a27e). `render_site.py` imports `land_papers` and calls `land_papers.write_parts(slug)` right after it writes `exit.json`.

**(b) G4 Multiplication and Division post-assessment item 3 (area model 31 x 12): done** (82c908bec).
- This is the **rung** (level) assessment `lessons/tests/rung-multiplication-division-operations-g4/rung-post`. The joined answer `31 × 12 = [300] + [10] + [60] + [2] = [372]` ran past the card and the page.
- Cause: in `render_sheet2._answers`, a number sentence with 2 or more digit boxes is kept on one line, even at the smallest shrink (80%). On a card that is already the full page width, that line can never fit.
- Fix: when even a full-width card at 80% cannot hold it, the line wraps, **only between boxes**, never inside a number (SPED_ELL_DECISIONS, long number sentences). It is now `31 × 12 = [300] + [10]`, then `+ [60] + [2] = [372]`. All boxes stay at the grade size.
- Rebuilt that rung assessment (pre and post, keys, PDFs) and its paper cut-outs. The layout check gives 0 FAIL.
- The unit assessment `g4-multiplication-and-division-b` has the same item. It already wrapped there, so I did not rebuild it. Its first two boxes are a little smaller than the others; this is not changed.

**(c) PD guides, 8 strands: done** (4a01db3de).
- `build_pd.py` now says "one of 8 strands, such as Counting and Place Value, Measurement or Operations and Algebra". `build_pd.py` was rebuilt; only `streams.html` changed, and main's full-screen link is kept.
- `build_quick_guides.py`, guide b: "Intervention pathway: 8 strands".
- Guide c (strand assessment): "One for each strand (7 of the 8 strands so far: Operations and Algebra has none yet)". There are 7 strand assessments: Operations and Algebra has no strand assessment folder.
- Rebuilt quick guides b and c and the booklet `pd-quick-guides-all.pdf`. Every guide is still one page.

**(d) "Unit test", "Pre-test", "Post-test": done, with 3 parts left** (ff8faf809).
- The generators already used Tim's wording (`render_unit_test.py` FORMS and kind_title, `render_rung_test.py`, `render_strand_test.py`; from us-titles-wording). Only the built papers were stale, so no generator change was needed.
- Re-rendered every stale folder:
  - **40 unit assessments**, PK to G2. G3 to G5 were already current, so no G3 output was touched.
  - **17 rung assessments**, PK to G2.
  - **3 strand assessments**: counting-place-value, geometry and statistics-data.
  - Also the review pages (`unit-tests.html`, `rung-tests.html`, `tests/index.json`, `ALIGNMENT.md`) and `paper_cutouts.py` on the 60 folders: 1,864 items, 0 problems. I looked at a cut-out: it shows its own question number.
- Gates and layout: 0 FAIL. Units: 240 printed, 0 FAIL. Rungs: 17, 0 FAIL. Strands: 6 printed, 0 FAIL.
- **The re-render also picked up the current lessons: 311 of 1,866 items changed**, mostly in PK. The full list is in `handoff/leftovers-1/d-items-changed.txt`.
- New drawn-only `img/` folders were not committed, as in the folders that never had them.
- **Left:**
  - `strand-multiplication-division-operations` still says "Strand test". Its item gate now fails (44 FAIL: PK.CC.8, K.OA.3, G1.OA.2 and others "is not a Strand Map unit for Multiplication, Division, Operations"), because those units moved to the new Operations and Algebra strand. The renderer skips it.
  - `strand-measurement`: not touched (rule).
  - The old place value pilot (`lessons/tests/pilot.html` and `pre/post(-key).html` in g1-place-value, g2-place-value, k-place-value-within-50 and k-place-value-within-100, from `render_test.py`). It is not linked from the site. A test re-render into a scratch folder changed much more than the wording (new layout, new numbers), so I left it.

**(e) Grid slides for the 3 four-quadrant G5 lessons: done** (b6e2f6e74). The work is in `lessons/_kit/grid_slides.py`:
- `#b9c6d3` grid lines now count. A grid in that colour needs light lines both ways and no word labels; otherwise bar charts (G2, G3) and the G5 line graphs, which use the same colour, would be caught. I checked this by building every lesson with the old and the new module: only the 3 target lessons gain grid slides.
- The axes are the longest dark lines.
- Four-quadrant mode (axes in the middle):
  - The axis numbers are found by the row (x) and the column (y) they sit on, and "−" numbers count.
  - All the numbers are one size, capped so that x "−1", y "−1" and the 0 never touch.
  - The y numbers are centered on their grid lines, left of the y axis. The 0 sits in the corner.
- Each "( x , y )" pair is one unbreakable group. A frame with 2 or more pairs (Reflections: 3 new vertices) wraps between the pairs at 44 px, so it no longer runs into the grid. Because of this extra span, the 11 grid lessons done before would get slightly different markup on a re-render, but they look the same.
- Applied in place with `grid_slides.py` (apply_page) to the 3 published decks: 9 + 8 + 7 = 24 slides. The `render_html.py` hook already calls `GS.side`, so a future render keeps the change.

**(f) k-add-or-subtract-1-or-2 Extra Practice page 1, card 2: done** (40a22cb7f).
- Cause: `calc_cell` sizes the type in each calculation column for 6 mm of padding, but the CSS gave each column's band 22 mm (8 + 14, room for a question number and tag that a column does not have).
- Fix in `render_sheet2.py`: `.csub > .cband` now has 1.5 mm of padding a side, and `.csub` has `min-width: 0`.
- Re-printed only that Extra Practice page (`render_sheet_weasy.build_pdf`). The problems and words are the same, fonts are linked, the sheet is not changed, and nothing is past the margin now.
- Other Extra Practice pages with 4 calculation columns get the fix on their next print.

## Tests (after merging origin/main; repo served with python3 -m http.server 8805)

| test | result |
|---|---|
| menus | 110 passed, 0 failed |
| lessonlist | 3057 passed, 0 failed |
| paper_player | 134 passed, 0 failed |
| papers_land | 4455 passed, 0 failed |
| home | 167 passed, 0 failed |
| guide_tabs | 660 passed, 0 failed |
| probsteps | 208 passed, 0 failed |
| fullscreen_link | 77 passed, 0 failed |
| station_timer | 87 passed, 0 failed |
| check_guide3 | 935 lessons, 20867 slides, 0 failures |
| escape_scan | 4228 pages, 0 failed |
| publish --check | OK (0.837 of 1.000 GB) |

`land_papers.py --parts-only` was run after the merge (612 lessons, no change). lessons/index.json was not committed. lessons/player/probsteps.js, lessons/_kit/defs/g3_*.py and G3 output were not touched.

## Screenshots (this folder)

- (b) `b-before.png`, `b-after.png`: the rung post-assessment, page 1.
- (e) `e-read-and-plot-before.png` / `-after.png`, `e-solve-problems-before.png` / `-after.png`, `e-reflections-before.png` / `-after.png`: I Do 2 (slide 8) of each lesson.
- (f) `f-before.png`, `f-after.png`: extra.pdf page 1.

## Questions for Tim

1. **Assessment item changes (d).** The re-render changed 311 items (`d-items-changed.txt`), mostly in PK, because the lessons changed since the last render. If a class already took a pre-assessment, its post-assessment may no longer be the parallel form. Keep the re-render, or only change the wording on the old papers (`answer_boxes.py --digits` does wording only)? The Google Forms also need the new items.json if they are kept.
2. **Multiplication, Division, Operations strand assessment.** Its items still name units that moved to Operations and Algebra, so it cannot be rebuilt. Should Operations and Algebra get its own strand assessment, and the MDO one be rebuilt without those units?
3. **Colours on four-quadrant grids (e).** The x axis is now blue and the y axis red. But these lessons draw their own marks in the same colours: red crosses for points, a red mirror line in Reflections (sometimes on the x axis), and a blue horizontal and red vertical line in Solve problems with coordinates. Should those marks change colour (for example green or purple), so that red and blue mean only the axes?
4. The old place value pilot papers (not linked) still say "Pre-test". Delete them, or leave them?
