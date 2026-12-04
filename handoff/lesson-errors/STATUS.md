# lesson-errors: status (4 Dec, end of day)

Branch **lesson-errors-4** (session_013pHDnLrgmr4XPgYEuqJJep). origin/main merged in (G1 picture fixes included), no
conflicts left. Ready for the next coordinator to merge. lesson-errors, -2 and -3 are already on main.

## Tests on the merged branch (main's merge rule)
| test | result |
|---|---|
| check_guide3 | 935 lessons, 0 failures |
| escape_scan_test (new) | 4230 pages, 0 failed |
| calc_grid_test (new) | 1027 pages with calc grids, 0 failed |
| menus_test | 106 passed, 0 failed |
| lessonlist_test | 3057 passed, 0 failed |
| paper_player_test | 134 passed, 0 failed |
| papers_land_test | 3398 passed, 0 failed (after `land_papers.py --parts-only`) |
| home_test | 144 passed, 0 failed |
| guide_tabs_test | 660 passed, 0 failed |
| publish.py --check | 0.801 of 1 GB, 13023 of 19000 files: OK |

## On this branch (not on main yet)
- **Brackets kept** (Tim): the parentheses change was made and then reverted (797bebb0b); defs, pages and guide3 wording match main.
- **G5 read fixes**: g5-negative-numbers box shows −2 (a negative answer keeps a plain box); g5-multiply-fractions-by-integers I Do names the problem; 1/1,000 stacks whole (renderer and helpers); g5-proportion-problems number line spaced for its labels; "200 mL" goes under the bar (g5-calculate-with-metric-measures). **G2**: g2-add-two-numbers-across-a-100 exit "11 tens".
- **Renderer bugs fixed**: whole-number answer boxes drew decimal-point circles (a sentence "135." touching the next number read as a decimal; 68 slides in 34 lessons); double-escaped signs ("&amp;lt;", 30 stale pages re-rendered) plus "&nbsp;" in tool data and a lost "<" in group views; calc grids now whole equal squares (render_sheet2.py, background-repeat: round; 1,027 published pages re-printed from their saved HTML by lessons/_kit/grid_fix.py, no content drift, PDFs +0.3%).
- **New tests**: lessons/_kit/handoff/team/tests/escape_scan_test.py, lessons/_kit/handoff/team/tests/calc_grid_test.py (`--pdf N` measures grid lines in N PDFs).
- Lessons re-rendered with main's renderer get one You Do problem per slide, so slide counts change; their guide3 files were realigned (main's lines kept where the slide is the same problem; new one-problem slides got lines from that problem's guide; hand fixes where the checker asked). About 140 drafted lines use a generic ASK ("What is your answer?"): worth a read.

## Not done / for the next session
- g5-numbers-to-10000000 slide 23 (CPV lesson, not touched): the prompt says 5,020,000 "needs 2 zeros between the 5 and the 2"; it should read 5,002,000, or "1 zero".
- g3-round-to-the-nearest-10 has decimal circles on whole-number boxes (CPV lesson, not touched; re-render it).
- CPV lessons still saying "altogether": pk-verbal-counting-beyond-20, k-estimate-on-a-number-line-to-20, k-estimate-on-a-number-line-to-50, k-groups-of-tens-and-ones, k-the-number-line-to-20. k-measure-length-in-centimetres: "altogether" only in its warm-up (warm-up audit).
- Other pages still show "{n} {d}ths" from per-lesson code ("15 16ths", "6 0ths"): `grep -ohE "[0-9]+ [0-9]+ths" lessons/*/index.html`.
- Report items still open (handoff/lesson-errors/REPORT.md): money slugs, 3-digit addition slugs, non-Qatar names.

Scratch tools used here (not committed): a guide3 realigner (match old and new slides by section, bar and prompt) and a
batch renderer that loads the defs once; ask this session if they are wanted in the kit.
