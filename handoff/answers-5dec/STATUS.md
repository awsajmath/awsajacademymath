# answers-5dec: Tim's 5 Dec evening answers (assessment wording, homework fit, G3 "check")

Branch `answers-5dec`, from origin/main a073f307d, finished against main a7f8cb28f (drawing-rules-g4, slide-fit-2).
Not pushed to main. The head is the commit that adds this update.

## Round 2 (against main a7f8cb28f; Tim, 5 Dec night)
- **Merge** (106a65c99): the 242 conflicted assessment files (lessons/tests html, pdf, items.json) and the
  g3-draw-2-d-shapes-on-a-grid sheet/extra PDFs: main's version taken (hops redrawn, no decimal circles).
- **Wording again, now a script** (1260e7bdf): `lessons/_kit/assessment_wording.py` (the acdee8e99 logic: wording, then
  re-print the PDFs it changed; `--no-pdf`, `--pdf files`). Re-run over every assessment. Checks against origin/main:
  items.json 43 identical, 122 differ only in name/about/msg, 0 other; 768 changed HTML pages equal main's page with
  the wording applied; the other 28 are the hop pages below. Page counts unchanged.
- **Hop charts at their old full size** (29c7810a5): `lessons/_kit/hops_reflow.py` (needs the pages before the swap:
  `git archive 088277a56^ lessons/tests`). Each chart fitted into its old box by hops_swap_straight --fit is drawn at
  the old chart's scale; its block gets the extra height; the other growing blocks on the page give it up in equal
  shares and their pictures lose the same height. 28 pages, 28 charts (g4-place-value, g5-place-value,
  rung-counting-place-value-g5, rung-multiplication-division-operations-g4, strand-counting-place-value). PDFs
  re-printed (page counts unchanged), paper cut-outs re-cut (158, 47 changed). Items unchanged.
  Left fitted: g4-multiplication-and-division-a (12 pages, 24 charts): its 2 charts are the only growing blocks on
  page 1, so there is no room to take; full size there needs item 2 moved to another page (a re-pagination).
  Screenshots: `hop-chart-before.png` (main, fitted), `hop-chart-after.png` (rung M&D G4 post, page 1).
- **G1 chart homework, 1 Before card** (c917ac60c): scheduler ONE_BEFORE for g1-make-tally-charts, g1-block-diagrams,
  g1-interpret-pictograms-2-5-and-10 (Core) and g1-interpret-pictograms-1-1 (Support). All 4 now print on one page.
  Over one page: 23 -> **19 of 3,740** (G1 now 2: g1-temperature Core, g1-quarter-past-and-quarter-to Support).
  Screenshot: `G1-tally-homework-1-before.png`.
- **Tests on the merge (head 29c7810a5, served on 8810):** menus 110/0, lessonlist 3057/0, paper_player 134/0,
  papers_land 8156/0, home 167/0, guide_tabs 660/0, probsteps 228/0, fullscreen_link 77/0, station_timer 87/0,
  regen_buttons 110/0; check_guide3 0 failures (935 lessons, 21,345 slides); escape_scan 0 failed (4,229 pages);
  publish --check OK (0.876 GB).

**Base note:** the homework rules build on `warmups-all-2` Phase B (fitloop.py, print_pages.js, fit_overrides.json,
the 32 papers), which was not on main yet, so origin/warmups-all-2 (e61d321d8) is merged into this branch (b2d36da2b).
Merging answers-5dec also merges warmups-all-2.

## Commits (one per item, at the source)

1. **Assessment wording only** (acdee8e99). Every item unchanged.
   - A wording-only pass on the built papers (no re-render): text between tags and `<title>` in the unit, rung and
     strand assessments, the CPV quizzes and the review pages. Replaced: Pre-test, Post-test, Unit test, Rung test,
     Strand test (and the lowercase forms), "the 8-minute test", "is on the test", "The test samples", "a test item",
     "Lesson-focused tests", "Units/Rungs with no test". The same words the generators already write.
   - items.json: only the `name` ("Pre-assessment", "Post-assessment"), `about` and gate `msg` strings. A check
     compared every other field (all items, keys, bands) before and after: identical. Google Forms not touched.
   - Counts: 782 HTML, 122 items.json, 780 PDFs re-printed from the saved HTML (answer pages with the sheet builder's
     WeasyPrint set-up, as `answer_boxes.py --pdf`; the key's teacher notes re-printed with `render_test.render_notes`
     so their wording changes too). No PDF of those 780 still says "test". Student page counts unchanged.
   - Key notes page counts: g4-multiplication-and-division-b priority-post key 6 -> 5 pages (its last table row no
     longer sits alone on a page). 3 keys (g3-time priority pre and post, pk-match-sort-compare essential post) would
     have gained a page for 1 row; their notes table rows were printed with 0.8 mm padding instead of 1.2 mm, so they
     keep 4 pages.
   - Included: the G4 Multiplication and Division unit and rung assessments (wording only; drawings not touched) and
     strand-multiplication-division-operations (wording only; still the old units, see leftovers-1).
   - Not touched: lessons/tests/strand-measurement, the old place value pilot (tests/pilot.html and the
     pre/post(-key) pages), lessons/tests/index.json and the .md notes. "Test 4 for 4, 6 and 8" is a G5 item
     (divisibility), so it stays.
   - Header before/after: `assessment-header-before.png`, `assessment-header-after.png` (g1-fractions standard
     pre-assessment). Long unit names wrap the header onto 2 lines (checked on a PK paper); page counts unchanged.
2. **Homework fit** (8824021ce).
   - G5 Support facts: no double ten frame (`fluency.py` make10; G5 Support homework and warm-ups). The facts stay.
   - G2 paper column sums: digits 12 mm (`paper.js` COL_DW for G2, `fit.py` COL_MM so the scheduler models it).
   - G1/G2 chart lessons: Core homework has 2 Before cards instead of 3 (`scheduler.homework`), when the lesson is a
     data lesson (bank stats) or the lesson's own card is drawn as a chart: 13 lessons (g1-block-diagrams,
     g1-draw-pictograms-1-1, g1-interpret-pictograms-1-1, g1-interpret-pictograms-2-5-and-10, g1-make-tally-charts,
     g1-tables, g2-collect-and-represent-data, g2-draw-bar-charts, g2-draw-pictograms, g2-interpret-bar-charts,
     g2-interpret-pictograms, g2-show-measurement-data-on-a-line-plot, g2-two-way-tables).
   - G1, G2 and G5 re-rendered and landed (`land_papers.py --dir`, 412 lessons, 0 problems), `--parts-only`.
     Papers changed: G5 107 (Support), G2 19, G1 12.
3. **G3 "check", not "test"** (ccd8f18b6). The Introduce text "In this problem we test ..." -> "we check ...": the 7
   defs whose guide3 already says "check" (comparison sum and difference, count squares, draw 2-D shapes on a grid,
   multiply by 1 and 0, polygons, the 3 6 and 9 times tables, years months weeks and days) plus 5 more with the same
   intro (11 and 12 times tables, find the rule in an input output table, partition shapes into equal areas, use
   factor pairs). The slide text changed, so the 12 lessons were re-rendered (render_site, render_group), exit.json
   updated (2 introduce lines), check_guide3 0. lessons/index.json not committed.

## Over one page (paper player print view, Chromium, print_pages.js, all 3,740 papers)

32 before (warmups-all-2) -> **23** now. G5 0 (was 5), G2 3 (was 7), G1 6, G3 0, G4 5, K 5 (one warm-up), PK4 4.
fitloop.py ran 3 more rounds on the 23: no paper moved (the scheduler has no swap left), so its override bumps were
not kept.

Still over (mm over):
- PK4 and K, young print size (9): pk-create-own-maps-from-familiar-places 23, pk-give-instructions-to-build 20,
  pk-copy-and-continue-simple-patterns 9, pk-explore-height 6, k-part-whole-model homework Core 19, Support 14,
  warm-up Core 13, k-count-objects 7, k-count-objects-from-a-larger-group 7.
- G1 charts, still over with 2 Before cards (the chart card is tall and a ten frame Before card takes a row):
  g1-make-tally-charts 11, g1-block-diagrams 11, g1-interpret-pictograms-2-5-and-10 10 (Core);
  g1-interpret-pictograms-1-1 Support 6.
- G1/G2 not charts by the rule: g1-temperature Core 10 (thermometer), g1-quarter-past-and-quarter-to Support 7
  (clock choices), g2-record-the-measurement-data-in-a-table Core 14 (a table, bank measure),
  g2-collect-and-represent-data Support 4 (Support already has 2 Before), g2-measure-in-centimetres-and-millimetres
  Core (2 pages from the text step, 2 mm under the room).
- G4 (5): g4-add-tenths-and-hundredths-rename-tenths-as-hundredths Support 29, g4-draw-lines-and-angles-accurately
  Support 18, g4-measure-angles-up-to-180 Core 16 and Support 15, g4-add-whole-numbers-with-more-than-four-digits
  Core 16.

Screenshots (deviceScaleFactor 2, page 1 of the print view, each prints on 1 page): `G5-support-homework.png`
(g5-negative-numbers, was 37 mm over), `G2-column-homework.png` (g2-add-two-numbers-across-a-100, was 20 mm over),
`G1-chart-homework.png` (g1-tables, 2 Before cards), `G2-chart-homework.png` (g2-draw-bar-charts).

## Tests (round 1, after merging origin/main 09f30af80; repo served with python3 -m http.server 8810)

| Test | Result |
|---|---|
| menus / lessonlist / paper_player / papers_land | 110/0, 3057/0, 134/0, 7880/0 |
| home / guide_tabs / probsteps | 167/0, 660/0, 206/0 |
| fullscreen_link / station_timer / regen_buttons | 77/0, 87/0, 110/0 |
| check_guide3.py | 935 lessons, 20,867 slides: 0 failures |
| escape_scan_test.py | 4,228 pages, 0 failed |
| publish.py --check | OK (0.873 of 1 GB) |

## Notes for other sessions
- The G4 Multiplication and Division unit and rung assessment PDFs and HTML were re-printed here for the wording
  only. The session swapping their arrows for hops will touch the same files: take its drawings, then re-run the
  wording pass (scratch script logic is in commit acdee8e99's message: text between tags, the listed phrases).
- paper.js (lessons/paper/) got one line (COL_DW); no player.js, probsteps.js, aplus.js, nav.js, regen or G4 def change.

## Questions for Tim
1. (Answered 5 Dec night: 1 Before card. Done.)
4. Hop pages: the other pictures on a re-flowed page get smaller to give the chart its room (on the rung M&D G4 post,
   the item 2 column grid and item 3 area model; see hop-chart-after.png). OK, or move an item to another page instead?
5. g4-multiplication-and-division-a keeps its fitted charts (no room on page 1). Re-paginate it (items unchanged)?
2. g2-record-the-measurement-data-in-a-table (a table) and g1-temperature (a thermometer): treat them like charts
   (2 Before cards)? Recommendation: yes for the table lesson.
3. items.json form names now say "Pre-assessment" / "Post-assessment" (the Forms themselves were not changed). OK?
