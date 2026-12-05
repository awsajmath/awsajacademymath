# grids: status (5 Dec)

Branch `grids`, from origin/main, with origin/main merged again before the tests. Tim approved this job on 5 Dec.

## 1. Grid layout on lesson slides

- `lessons/_kit/render_html.py`: the hook is in. A new `gside(prompt_div, body)` calls `grid_slides.side()` and is used on the I Do / We Do problem slides, the You Do slides (one per problem) and the Extra Practice slides. Slides with no coordinate grid are built as before.
- `lessons/_kit/grid_slides.py` (small additions):
  - `grid_xy` now also finds answer boxes that are already drawn (jbox / sbox spans on a published deck), so those boxes get blue "x across" and red "y up" too.
  - New `apply_page()` and a command line (`python3 lessons/_kit/grid_slides.py [--dry] lessons/<slug>/index.html ...`). It applies the same layout to a published deck in place. A full `render_site.py` render would change other content (teacher notes, tool data), so I did not run one.
  - `re.sub` count is now passed as a keyword, to stop the deprecation warnings.
- **The grid lessons: 11, not 12.** Running `render_html.build` on every G1 to G5 lesson finds the same 11 that the published decks do. 110 slides changed:
  - g3-describe-position-using-coordinates (12), g3-describe-translation-on-a-grid (14), g3-draw-2-d-shapes-on-a-grid (11), g3-plot-coordinates (11), g3-translate-on-a-grid (15)
  - g4-problem-solving-with-coordinates (4), g4-read-and-plot-coordinates (10), g4-reflection-in-horizontal-and-vertical-lines (11), g4-translation-with-coordinates (3)
  - g5-form-ordered-pairs-from-corresponding-terms (5), g5-the-first-quadrant (14)
- **Not covered:**
  - g5-read-and-plot-points-in-four-quadrants, g5-solve-problems-with-coordinates and g5-reflections. Their grid lines are #b9c6d3, a colour the grid finder does not look for, and four-quadrant grids have their axes in the middle. The current axis and label rules expect the axes at the bottom left, so these grids need their own handling first.
  - g4-translation and g5-translations. Their pictures have no axes, or are not in a `.pvis` block.
  - The exit slides and the You Do pop-ups are not hooked, the same as in the module's plan.

## 2. Even calc grids on lesson sheets

- Most of this was already on main from lesson-errors-4: `render_sheet2.py` uses `background-repeat: round` (whole squares, the line on each square's right and bottom edge, no line on the .cmulti divider), and 1,027 pages were re-printed then.
- One page had gone back to the old grid when it was re-rendered later: `lessons/k-add-or-subtract-1-or-2/extra.html`. I fixed it with `lessons/_kit/grid_fix.py` and re-printed it (pages 2 to 2). `calc_grid_test`: 1027 pages, 0 failed. With `--pdf 6`, the PDF check also passed (0 problems).
- WeasyPrint was not installed in this container (`pip install weasyprint` gave 70.0). grid_fix needs it to re-print pages.
- Seen but not changed: on that Extra Practice page, card 2 (the 4 calc columns) runs past the right page margin. It did this before the fix as well (see sheet-before.png).

## Screenshots (this folder)

- `slide-before.png`, `slide-after.png`: g5-the-first-quadrant, slide 7 (I Do 1).
- `sheet-before.png`, `sheet-after.png`: k-add-or-subtract-1-or-2 extra.pdf, page 1 (110 dpi).

## Tests (after merging origin/main; repo served with python3 -m http.server)

| test | result |
|---|---|
| menus | 110 passed, 0 failed |
| lessonlist | 3057 passed, 0 failed |
| paper_player | 134 passed, 0 failed |
| papers_land | 3939 passed, 0 failed |
| home | 144 passed, 0 failed |
| guide_tabs | 660 passed, 0 failed |
| probsteps | 172 passed, 0 failed |
| check_guide3 | 935 lessons, 20089 slides, 0 failures |
| escape_scan | 4230 pages, 0 failed |
| publish --check | OK (13402 files, 814.3 MB) |
| calc_grid_test | 1027 pages, 0 failed |

`land_papers.py --parts-only` was run (612 lessons). lessons/index.json was not committed.
