# M13 missing slot: status and the full re-render (11 Dec 2026, branch m13-build)

## Done in this pass (source, CSS and generators only; no mass output committed, no PDF printed)
- Slides: lessons/player/player.js seqGlue (box kept in the sequence on one line; no space before a comma after a box).
- Papers: lessons/paper/paper.js (seqSplit, seqFact, seqWrapDom, work-line join) and .pp-seq in PRINT_CSS and paper.css.
- K quick facts: lessons/_kit/warmup/render.py (form seq: display "seq", answer_line "a, b, c, ___").
- Fit model: lessons/_kit/warmup/fit.py (the sequence run is one unbreakable piece, so the scheduler sees the wider card).
- Slide source: lessons/_kit/render_html.py plain() (no space between a box and the comma after it).
- 4 defs: the box moved into the sequence's own line (k_make_equal_groups_grouping, k_understand_20,
  g2_subtract_2digit_from_3digit, g3_measure_estimate_mass_liquid_volume).
- Scan tools: lessons/_kit/handoff/team/tests/missing_slot_scan.py, missing_slot_browser.js. List: LIST.md, items.tsv.
- Verified on a scratch re-render (not committed; kept at /tmp/m13-scratch on the build machine): all 119 K lessons' warm-up and homework papers, fluency/K.json,
  g1-10-more-10-less and g3-multiply-three-numbers papers.

## IMPORTANT before or with the merge
paper.js draws the OLD K data the new way at once. With the old landed K data, 70 K papers (53 warm-ups, 17 homework)
need 2 pages (text shrunk to 85%) because the sequence facts now take 2 of the 3 fact columns. paper_player_test fails 3
checks for this reason (k-part-whole-model homework-core, its extra page); it passes with that paper re-rendered. So land
the K re-render (step 1 below, K at least) in the same merge, or right after it. Re-rendered, 1 of 238 K warm-ups is still 2
pages: k-part-whole-model warmup-support (fit.py says 23 mm over; the scheduler found no swap). Check it after the render.

## Commands for the full re-render (run from the repo root in a worktree on main after the merge)
Start a server for checks: `python3 -m http.server PORT` (a free port).

1. Warm-up and homework papers (JSON; the paper player makes slides, keys and prints from them). The scheduler re-plans every
   paper, so expect many other changes too (the landed papers predate later builds, e.g. Support fact pictures):
   ```bash
   cd lessons/_kit
   for G in K G1 G2 G3; do python3 -m warmup.render --out /tmp/m13render --grade $G; done   # K about 5 min; PK, G4, G5 have no sequence items
   cd ../.. && python3 lessons/_kit/land_papers.py --dir /tmp/m13render --check && python3 lessons/_kit/land_papers.py --dir /tmp/m13render
   python3 lessons/_kit/land_papers.py --parts-only
   ```
2. Fluency ladders (the Easier / Harder facts): `cd lessons/_kit && python3 -m warmup.ladder K` (or no grade: every grade).
3. Slides and sheets of the 4 changed defs (render_site.py also writes sheet.pdf and updates lessons/index.json: do not
   commit index.json): `cd lessons/_kit && python3 render_site.py K_Make_equal_groups_grouping K_Understand_20 G2_Subtract_2digit_from_3digit G3_Measure_and_estimate_mass_and_liquid_volume`.
   This re-prints those 4 lessons' sheet.pdf (and extra.pdf).
4. Slides with "[box] ," (131 places, LIST.md items.tsv kind "stray space before comma"): the player already drops the space;
   the HTML is clean after the next render_site.py of those lessons (optional).
5. Re-print any PDFs the S10 pipeline prints for these papers after step 1 (paper PDFs are not in the repo).
6. Check:
   ```bash
   python3 lessons/_kit/handoff/team/tests/missing_slot_scan.py . --md            # "seq fact, old data" should be 0
   ls lessons/papers/k-*/warmup-*.json lessons/papers/k-*/homework-*.json > /tmp/k.txt
   node lessons/_kit/handoff/team/tests/missing_slot_browser.js PORT --slides=K --papers=@/tmp/k.txt --jobs=8   # offLine 0, overflow 0, paper pages
   ```
   then the merge test list (paper_player, papers_land, slide_fit3, sequence_timeline, probsteps, menus ...).

## Re-render landed on m13-build (11 Dec 2026, second pass; not pushed)
Commits after 2b889c1008: f446f71308 papers, 63804a20f9 K ladder, 0c9c9874f4 the 4 lessons, 2ec4559694 exit prompts,
8bd34ab29d Guide3, c932a0190f Regenerate matches.
- Step 1: warmup.render K, G1, G2, G3 -> land_papers.py --dir (540 lessons, 2160 papers, 0 problems), --parts-only
  (no parts.json change), --landed 0 problems. 652 papers change (K 422, G1 59, G2 5, G3 166).
- Step 2: warmup.ladder K only (fluency/K.json). G1 to G5 and PK left as on main: their re-build only adds the later
  Support fact pictures, nothing of M13.
- Step 3: render_site.py for the 4 defs. K_Understand_20 needed a fix: "16, 17, 18, [box]" on one line takes a whole
  row of the K sheet's Check; as the middle check that made 3 rows and page 1 overflowed (4 pages, check 7 cut off).
  The check moves last (move prereq 1 -> 2 at the end of the def; checks= in the same order): 5 pages, no overflow.
  Sheet / extra page counts as on main for all 4 (5 + 2). cards.pdf re-prints were pixel-identical: kept as on main.
  The re-render moves problems between You Do and Extra Practice (the planner, current defs), so lessons/guide3 of
  4 lessons was re-mapped (check_guide3 0 failures) and paper_matches / regen_matches re-built (see the commits).
- Page numbers: the renderer puts them at the top right itself; pagenum_test 272 passed, and a run on the 12 re-printed
  sheet / extra pages files plus 2 exits and 2 papers: 60 passed, 0 failed. right_margin_scan on the 15 re-printed PDFs: 0.
- Exit prompts with "___" in the words (step "Not done" before): the same case in all 3 (the picture holds the slots),
  re-worded; k-the-number-line-to-50 and pk-continue-patterns-beyond-10-10-13 re-rendered (pages unchanged; the PK
  sheet's "overflow on page 1" report is the same on main).

### Papers on 2 pages (paper player print view)
K (476 papers): main 0, branch 11: k-part-whole-model warmup-support (fit.py 23 mm over: three facts that each need
2 of the 3 columns, so 3 fact rows whatever the order; no swap found, not fixed) and 10 homework-core papers whose
sequence fact now needs 2 columns (fit.py agrees, 19 to 23 mm over): k-compare-groups-by-matching,
k-count-backwards-within-10, k-count-on-from-any-number, k-describe-position-forwards-and-backwards,
k-estimate-on-a-number-line-to-50, k-full-and-empty, k-introduce-parts-and-wholes, k-order-objects-and-numbers,
k-patterns-with-2d-and-3d-shapes, k-use-a-number-line-to-20. Next step if Tim wants them on 1 page: let the scheduler
swap a seq fact (fluency skip fact) like _swap_mental does for mental facts, or a narrower seq card in paper.js.
G1 to G3 (230 changed papers): 1 page on both.

### Scans after
missing_slot_scan: "seq fact, old data" 0 (papers 504 and fluency 345 now "new data"), "blank in the question words" 0,
"stray space before comma" 131 (slides, optional step 4, not done). missing_slot_browser (K slides + 476 K papers):
slides 248 boxes, papers 626, all on the line, overflow 0, space before comma 0.

### Tests (branch, port of its own, one at a time)
All pass: menus, lessonlist, paper_player, papers_land, home, guide_tabs, simplify_guide, probsteps, probsteps2, probsteps3,
fullscreen_link, station_timer, regen_buttons, intervention_look, draw_tools, sequence_timeline, bigview, textsize,
partdots, fb2_feedback, tools_replace, no_tool_tips, pagenum, check_guide3 (0), escape_scan_test, publish.py --check.
slide_fit3: 3 failed, the same 3 on origin/main (g1-four-operations-with-mass slide 9 x2, a warm-up full row).

## Not done
- warmup/render.py fact_html (the old pilot check page) still prints "20, 30, 40," without a box; it is not a student page.
