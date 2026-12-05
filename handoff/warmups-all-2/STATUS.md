# warmups-all-2: warm-ups and homework merged with main, then onto one page (5 Dec)

Branch `warmups-all-2`, from origin/warmups-all (warmups-all itself not pushed to). Nothing pushed to main.

## Phase B: homework and warm-ups on one page (5 Dec)

Measured in Chromium with handoff/warmups-all/pagecount.html (the paper player's own print view). Lists:
phaseB/over-one-page-<grade>.txt (sorted by mm over), every paper in phaseB/pagecount-<grade>-all.txt.

### What changed (at the source)
- **fit.py models main's two new player layouts:** a long sum in a grade that has learned the column method
  (G2 to G5, "4,527 + 1,386 =" with both numbers 3 digits or more, not in Facts) prints as a column problem
  ("Add." with place value heads, the answer row under a line, at the grade's digit size), and a chart or grid prints
  beside the question on the full row (`is_chart`, a port of paper.js chartSvg). Before, the generator measured these
  as a one-line fact and a small drawing, so its swaps stopped too early.
- **paper.js (one CSS rule):** a chart or grid beside the question (`.pp-side`) is drawn at the height the print
  layout gives it (`--fh`: at least 55 mm, then as tall as the room allows), so a tall chart no longer holds its card at
  the column's full width (a pictogram was 94 mm tall at minimum and pushed papers onto page 2). The chart still grows
  to fill the card when there is room (see G2-homework-after.png).
- **fitloop.py, print_pages.js, fit_overrides.json** (from warmups-fitloop-2's idea, ported to the current scheduler:
  its scheduler.py diff was written against a 95-commit-older scheduler and does not apply): fitloop opens each paper
  in the paper player, and for a paper over one page adds the mm it is over (+3) to that paper's entry in
  fit_overrides.json; the scheduler (`extra_mm`, `_Fit.measure`) then keeps swapping until the paper has that much more
  room; re-render, land, measure again (3 rounds). Only the swaps the scheduler already had are used (other review
  cards, other draws of the same lesson question, the Check's other questions, the facts' order, shorter mental facts):
  no question removed, no drawing smaller, nothing assessed changed. 39 papers have an entry; papers with no entry are
  exactly what the scheduler gave before. Run: `python3 -m http.server 8806` (repo root), then
  `cd lessons/_kit && WARMUP_OUT=<scratch> python3 -m warmup.fitloop <list of papers> --port 8806 --rounds 3`.
- Not merged: warmups-fitloop-2 itself (only its loop idea and probe, rewritten here). Its fit_overrides.json was G3
  lean levels for the old scheduler; G3 now has 0 papers over without them.

### Over one page, before and after
warmups-all (its STATUS, homework only) had 77 homework papers over. On the merge with main (Phase A) the count rose
(main's column problems and full-row charts). After Phase B:

| Grade | Phase A (warm-ups + homework) | After Phase B | Homework Core | Homework Support | Warm-up | Homework on warmups-all |
|---|---|---|---|---|---|---|
| PK4 | 4 of 440 | 4 | 4 | 0 | 0 | 12 |
| K | 5 of 476 | 5 | 3 | 1 | 1 (k-part-whole-model Core) | 9 |
| G1 | 19 of 512 | 6 | 4 | 2 | 0 | 11 |
| G2 | 55 of 596 | 7 | 6 | 1 | 0 | 14 |
| G3 | 31 of 576 | 0 | 0 | 0 | 0 | 4 |
| G4 | 90 of 600 | 5 | 2 | 3 | 0 | 8 |
| G5 | 56 of 540 | 5 | 0 | 5 | 0 | 19 |
| All | 260 of 3,740 | 32 | 19 | 12 | 1 | 77 |

Warm-ups: 1,869 of 1,870 print on one page (k-part-whole-model warm-up Core, 13 mm over). Content past its card or
past the page body, every warm-up and homework paper in the print view: see the check line below.

### Still over (32), by cause
- **PK4 and K picture facts and tall lesson pictures (9):** pk-create-own-maps-from-familiar-places 23 mm,
  pk-give-instructions-to-build 20, pk-copy-and-continue-simple-patterns 9, pk-explore-height 6 (homework Core);
  k-part-whole-model homework Core 19, Support 14, warm-up Core 13; k-count-objects and
  k-count-objects-from-a-larger-group homework Core 7. Same as on warmups-all: 9 questions at the young print size.
- **G2 column problems and near misses (5):** g2-add-and-subtract-100s 25 mm, g2-subtract-two-numbers-across-a-100 24,
  g2-add-two-numbers-across-a-100 20, homework Core (today's and the recent lesson are both column problems at the
  G2 1.5 cm digit size, about 69 mm each); g2-measure-in-centimetres-and-millimetres homework Core (the text step
  leaves it 2 mm short); g2-collect-and-represent-data Support 4.
- **Charts and grids that are the lesson's own question (11):** g2-show-measurement-data-on-a-line-plot 21,
  g2-record-the-measurement-data-in-a-table 14, g1-make-tally-charts 12, g1-block-diagrams 12,
  g1-interpret-pictograms-2-5-and-10 11, g1-temperature 10 (homework Core); g1-interpret-pictograms-1-1 6,
  g1-quarter-past-and-quarter-to 7 (clock choices), homework Support; g4-measure-angles-up-to-180 Core 16 and Support 15,
  g4-draw-lines-and-angles-accurately Support 18 (protractors).
- **G4 decimals and long sums (2):** g4-add-tenths-and-hundredths-rename-tenths-as-hundredths Support 29,
  g4-add-whole-numbers-with-more-than-four-digits Core 16.
- **G5 Support with double ten frames on facts (5), kept as they are:** g5-negative-numbers 37 mm,
  g5-read-and-write-numbers-to-10000000 21, g5-reflections 14, g5-common-multiples 7,
  g5-solve-problems-with-multiplication 6 (homework Support; 1 or 2 of their 6 facts are bridging facts like
  7 + 5 with a double ten frame).

### Questions for Tim
1. G5 Support homework: 5 papers spill only because of the double ten frames on their bridging facts (7 + 5, 9 + 3).
   Keep them (2 pages), or drop the ten frame on G5 Support facts? Recommendation: drop it at G5 (the facts stay).
2. G2 homework where today's and the recent lesson are both column sums (3 papers, about 69 mm each at 1.5 cm digits):
   allow 2 pages, or the column digits at 1.2 cm on G2 paper? Recommendation: 1.2 cm columns on G2 paper only.
3. Charts that are the lesson's question on G1 and G2 homework Core (about 10 papers, 10 to 21 mm over): allow a
   second page, or 2 Before cards instead of 3 on those lessons? Recommendation: 2 Before cards on chart lessons.

### Tests at the head (after merging origin/main a073f307d)
Merged origin/main a073f307d (regen-practice-3, leftovers-1) at 3a6504b8f: no conflicts, parts.json unchanged by
--parts-only, `land_papers.py --landed` 935 lessons, 3,740 papers, 0 problems.

| Test | Result |
|---|---|
| verify (all 7 grades) | FAILURES 0 |
| menus / lessonlist / paper_player / papers_land | 110/0, 3057/0, 134/0, 7880/0 |
| home / guide_tabs / probsteps | 167/0, 660/0, 206/0 |
| fullscreen_link / station_timer / regen_buttons | 77/0, 87/0, 110/0 |
| check_guide3.py | 935 lessons, 20,867 slides: 0 failures |
| escape_scan_test.py | 4,228 pages, 0 failed |
| publish.py --check | OK (0.873 of 1 GB) |
| Content past its card or the page body (print view, every warm-up and homework, 3,740 papers) | 1 found, fixed: a long lesson title wrapped the footer after the layout (g5-write-and-interpret-numerical-expressions-...); paper.js now keeps the footer on one line (ellipsis); paper_player 134/0 and papers_land 7880/0 re-run after it |

The full browser list ran before the footer rule; the footer rule changes only papers whose footer would wrap.

Screenshots after Phase B: `<GRADE>-warmup-slide-after.png`, `<GRADE>-homework-after.png` (same lessons as Phase A;
every one of those homework papers now prints on 1 page, G2 and G5 were 2).
Not touched: lessons/player/probsteps.js, lessons/_kit/defs/g3_*.py, G3 lesson output, lessons/pd/*,
lessons/_kit/grid_slides.py.

## Phase A: the merge (merged to main as 0cdc98a13)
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
