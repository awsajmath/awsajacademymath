# warmups-all-2: warm-ups and homework merged with main (5 Dec)

Branch `warmups-all-2`, from origin/warmups-all (warmups-all itself not pushed to). Nothing pushed to main.

## Phase A: the merge (ready to merge)
- `git merge origin/main` (652 commits). Conflicts: lessons/paper/paper.js (source, merged by hand, both sides kept) and
  193 parts.json (generated: ours taken, then rebuilt with `land_papers.py --parts-only`).
- paper.js keeps main's chart or grid beside the question (`.pp-side`), column addition and subtraction (`.pp-column`),
  the text step before a second page and the fluency Easier/Same/Harder bar, AND the branch's fraction boxes, fact
  pictures (`.pp-fpic`, 2-column facts), drawing beside its answer line (`.pbside`, never on a `.pp-side` card) and the
  one-page layout report (`__one`, `__lay1`).
- `warmup/catalog.py`: main split the strand "Multiplication, Division, Operations" into "Multiplication and Division"
  and "Operations and Algebra"; both map to the muldiv bank (every one of the 935 lessons keeps its bank and week,
  checked against the old prereq.json).
- All 935 lessons re-rendered (`python3 -m warmup.render --out <dir> --grade <G>`, all 7 grades), landed
  (`land_papers.py --dir <dir>`: 935 lessons, 3,740 papers, 0 problems) and `land_papers.py --parts-only`. Papers change
  where main changed the lessons' own Checks (G2 to G5 most).
- Test fixtures moved to the re-landed papers (the papers are right; the old fixture papers changed):
  paper_player_test (text step now on g1-describe-movement homework Core, which needs the step; the answer strip of
  g2-tell-the-time-to-the-minute now reads 1: 36), probsteps_test (G1 paper-steps case g1-numbers-to-20 to
  g1-add-two-2-digit-numbers-across-a-10: the new g1-numbers-to-20 papers share no prompt with its slides).

Tests on the merge (served on 8806):

| Test | Result |
|---|---|
| verify (all 7 grades) | FAILURES 0 (PK4 440, K 476, G1 512, G2 596, G3 576, G4 600, G5 540 papers) |
| land_papers --dir | 935 lessons, 3,740 papers, 0 problems |
| menus_test | 110 passed, 0 failed |
| lessonlist_test | 3057 passed, 0 failed |
| paper_player_test | 134 passed, 0 failed (after the fixture move; 132/2 before) |
| papers_land_test | 7634 passed, 0 failed |
| home_test | 167 passed, 0 failed |
| guide_tabs_test | 660 passed, 0 failed |
| probsteps_test | 170 passed, 0 failed (after the fixture move; 170/2 before) |
| fullscreen_link_test | 77 passed, 0 failed |
| station_timer_test | 87 passed, 0 failed |
| check_guide3.py | 935 lessons, 20,485 slides: 0 failures |
| escape_scan_test.py | 4,230 pages, 0 failed |
| publish.py --check | OK (GitHub Pages 0.871 of 1 GB) |

## Phase A, second merge (main with picture-fixes-g3-2 and slide-fit-steps)
`git merge origin/main` again (e78b5b9b1): no conflicts; parts.json rebuilt with --parts-only; all 935 lessons
re-rendered and landed (25 papers changed: 23 G3, 2 G4, from the fixed G3 Checks; e7d38deeb). verify G3 and G4
FAILURES 0. Tests at e7d38deeb: menus 110/0, lessonlist 3057/0, paper_player 134/0, papers_land 7880/0, home 167/0,
guide_tabs 660/0, probsteps 206/0 (main has 208 with g1-numbers-to-20 as its G1 case; here the G1 case is
g1-add-two-2-digit-numbers-across-a-10, whose slides have fewer problems, see above), fullscreen_link 77/0,
station_timer 87/0, check_guide3 0 failures (935 lessons, 20,867 slides), escape_scan 0 failed (4,228 pages),
publish --check OK (0.874 GB).

One page, measured in a real browser (handoff/warmups-all/pagecount.html, the paper player's print view, Chromium) on
the merge. Lists in phaseA/over-one-page-<grade>.txt, every paper in phaseA/pagecount-<grade>-all.txt.

| Grade | Over one page | Homework Core | Homework Support | Warm-up Core | Warm-up Support | Worst |
|---|---|---|---|---|---|---|
| PK4 | 4 of 440 | 4 | 0 | 0 | 0 | pk-create-own-maps-from-familiar-places homework Core, 23 mm |
| K | 5 of 476 | 3 | 1 | 1 | 0 | k-part-whole-model homework Core, 19 mm |
| G1 | 19 of 512 | 5 | 6 | 3 | 5 | g1-interpret-pictograms-2-5-and-10 homework Core, 48 mm |
| G2 | 55 of 596 | 17 | 10 | 15 | 13 | g2-add-two-numbers-across-a-100 homework Core, 66 mm |
| G3 | 31 of 576 | 15 | 13 | 3 | 0 | g3-number-lines-with-mixed-numbers homework Support, 48 mm |
| G4 | 90 of 600 | 44 | 14 | 11 | 21 | g4-multiply-a-2-digit-number-by-a-2-digit-number homework Support, 105 mm |
| G5 | 56 of 540 | 36 | 8 | 5 | 7 | g5-read-and-plot-points-in-four-quadrants homework Core, 55 mm |

PK4 and K are better than on warmups-all (main's text step). G2 to G5 are worse: main's player now prints long sums as
column problems and charts beside the question at the full row, which the generator's page model (fit.py) did not know,
and a chart beside the question could not shrink below its column's full width. Phase B fixes these at the source.

Screenshots (deviceScaleFactor 2): `<GRADE>-warmup-slide.png` (warm-up Core, slide 2, 1366 x 768) and
`<GRADE>-homework.png` (homework Core, page 1 of the print view) for PK, K, G1 to G5 (pk-create-sorting-rules,
k-describe-position-forwards-and-backwards, g1-describe-movement, g2-draw-bar-charts, g3-divide-a-2-digit-number-by-10,
g4-customary-capacity-cups-pints-quarts-and-gallons, g5-draw-pie-charts). G2 and G5 homework there print on 2 pages
(column problem, chart).

Not run in Phase A: warmup/check_pages.js (the generator's own HTML pages; running).
Not touched: lessons/player/probsteps.js, lessons/_kit/defs/g3_*.py, lessons/pd/*, lessons/_kit/grid_slides.py.
